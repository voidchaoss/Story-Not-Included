"""Find and fetch free sound effects from the command line. No account, no key, public-domain (CC0) clips only.

  python sfx.py index                                   build the index once (about a minute, 35 MB)
  python sfx.py search "metal latch" --max 5            search titles, tags and descriptions
  python sfx.py get 383800 131599 --out sounds          download originals as <id>.flac
  python sfx.py rank "heavy lever clunk" --in sounds    order downloaded clips by how they actually sound (needs the CLAP model, see below)
  python sfx.py look sounds/383800.flac --out look.png  picture of a clip, with the times of its hits
  python sfx.py cut CLIPS.py --in sounds --out audio/sfx    cut the chosen moments out of the originals (add names after CLIPS.py to do only those)
  python sfx.py credits CLIPS.py --out CREDITS.md       credit list for a project's clip table

CLIPS.py holds one dict: CLIPS = dict(latch=(383800, .90, 1.60), room=(536529, .5, 12.5, 8)), that is name=(id, start, end[, noise reduction in dB]).

Source: huggingface.co/datasets/benjamin-paine/freesound-laion-640k, a mirror of Freesound with 505,618 indexed clips, 253,497 of them CC0.
The audio sits in very large files; this reads only the bytes of the clips asked for.
`rank` needs the model that `bash setup.sh --rank` downloads."""
import argparse, glob, io, os, runpy, struct, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
import numpy as np, pyarrow as pa, pyarrow.parquet as pq, requests
REPO = "benjamin-paine/freesound-laion-640k"; BASE = "https://huggingface.co/datasets/"; INDEX = os.environ.get("SFX_INDEX", os.path.join(os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")), "sfx-index.parquet"))
COLS = ["title", "description", "tags", "username", "freesound_id", "license"]; _tl = threading.local(); _files, _lock = {}, threading.Lock()

class Remote(io.RawIOBase):
    """A file on Hugging Face that reads like a local one, through HTTP range requests."""
    def __init__(s, path, tail=1 << 17): s.src, s.p = f"{BASE}{REPO}/resolve/main/{path}", 0; s._resolve(); r = s.span(f"bytes=-{tail}"); s.size = int(r.headers["Content-Range"].split("/")[1]); s.tail = r.content; s.t0 = s.size - len(s.tail); s.near = (0, 0, b"")
    def _ses(s):
        if not hasattr(_tl, "s"): _tl.s = requests.Session()
        return _tl.s
    def _resolve(s):
        for k in range(6):
            r = s._ses().get(s.src, allow_redirects=False, timeout=30)
            if r.status_code in (301, 302, 307): s.url = r.headers["location"]; return
            time.sleep(1.5 * (k + 1))
        raise IOError(f"{s.src}: HTTP {r.status_code}")
    def span(s, rng):
        for k in range(6):
            try:
                r = s._ses().get(s.url, headers={"Range": rng}, timeout=90)
                if r.status_code == 206: return r
                if r.status_code == 403: s._resolve()                      # signed link ran out
            except requests.RequestException: pass
            time.sleep(1 + k)
        raise IOError("range request failed")
    def readable(s): return True
    def seekable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p + o if w == 1 else s.size + o; return s.p
    def read(s, n=-1):
        n = min(s.size - s.p if n < 0 else n, s.size - s.p); a, b = s.p, s.p + max(n, 0); s.p = b
        if n > 0 and s.near[0] <= a and b <= s.near[1]: return s.near[2][a - s.near[0]:b - s.near[0]]
        return b"" if n <= 0 else s.tail[a - s.t0:b - s.t0] if a >= s.t0 else s.span(f"bytes={a}-{b - 1}").content
    def readinto(s, b): d = s.read(len(b)); b[:len(d)] = d; return len(d)

def build_index(workers=40):
    """Read only the text columns of every shard, and note where each clip's audio starts."""
    r = requests.get(f"https://huggingface.co/api/datasets/{REPO}", timeout=60); r.raise_for_status(); shards = sorted(x["rfilename"] for x in r.json()["siblings"] if x["rfilename"].endswith(".parquet"))
    def one(path):
        r = Remote(path); f = pq.ParquetFile(r); o = []; start = lambda c: c.dictionary_page_offset if c.has_dictionary_page else c.data_page_offset
        for g in range(f.metadata.num_row_groups):
            m = f.metadata.row_group(g); cs = [m.column(i) for i in range(1, m.num_columns)]; a = min(map(start, cs)); b = max(start(c) + c.total_compressed_size for c in cs); r.near = (a, b, r.span(f"bytes={a}-{b - 1}").content)       # one request for all text columns
            t = f.read_row_group(g, columns=COLS); n = t.num_rows; o.append(t.append_column("shard", pa.array([path] * n)).append_column("row", pa.array(range(n))).append_column("off", pa.array([start(m.column(0))] * n)))
        return pa.concat_tables(o)
    os.makedirs(os.path.dirname(INDEX) or ".", exist_ok=True)
    with ThreadPoolExecutor(workers) as ex: t = pa.concat_tables(list(ex.map(one, shards)))
    pq.write_table(t, INDEX, compression="zstd"); print(t.num_rows, "clips indexed in", INDEX)
def table(where, args=()):
    import duckdb
    if not os.path.exists(INDEX): sys.exit("No index yet. Run: python sfx.py index")
    c = duckdb.execute(f"select * from read_parquet('{INDEX}') where license = 0 and {where}", list(args)); k = [d[0] for d in c.description]; return [dict(zip(k, r)) for r in c.fetchall()]

class Thrift:
    """Just enough of the compact Thrift format to walk parquet page headers."""
    def __init__(s, b): s.b, s.p = b, 0
    def u(s):
        r = sh = 0
        while True:
            c = s.b[s.p]; s.p += 1; r |= (c & 127) << sh; sh += 7
            if c < 128: return r
    def z(s): v = s.u(); return (v >> 1) ^ -(v & 1)
    def val(s, t):
        if t in (1, 2): return t == 1
        if t == 3: s.p += 1; return s.b[s.p - 1]
        if t in (4, 5, 6): return s.z()
        if t == 7: s.p += 8; return 0
        if t == 8: n = s.u(); s.p += n; return s.b[s.p - n:s.p]
        if t in (9, 10): h = s.b[s.p]; s.p += 1; n = h >> 4; n = s.u() if n == 15 else n; return [s.val(h & 15) for _ in range(n)]
        if t == 12: return s.struct()
        raise ValueError(t)
    def struct(s):
        o, f = {}, 0
        while True:
            h = s.b[s.p]; s.p += 1
            if h == 0: return o
            d = h >> 4; f = f + d if d else s.z(); o[f] = s.val(h & 15)
def _rle(b, p, bw, n):
    o, t, by = [], Thrift(b), (bw + 7) // 8; t.p = p
    while len(o) < n:
        h = t.u()
        if h & 1: k, m = (h >> 1) * 8, (h >> 1) * bw; x = int.from_bytes(b[t.p:t.p + m], "little"); t.p += m; o += [(x >> (i * bw)) & ((1 << bw) - 1) for i in range(k)]
        else: v = int.from_bytes(b[t.p:t.p + by], "little"); t.p += by; o += [v] * (h >> 1)
    return o[:n]
def _plain(b, p, n):
    o = []
    for _ in range(n): k = struct.unpack_from("<I", b, p)[0]; o.append(b[p + 4:p + 4 + k]); p += 4 + k
    return o
def clip_bytes(shard, off, row):
    with _lock: r = _files.get(shard) or _files.setdefault(shard, Remote(shard, 16))
    get = lambda a, n: r.span(f"bytes={a}-{min(a + n, r.size) - 1}").content; dec = lambda d, n: pa.decompress(d, n, "snappy").to_pybytes(); p, seen, words = off, 0, None
    while True:
        h = get(p, 8192); t = Thrift(h); H = t.struct(); hl, cs, us = t.p, H[3], H[2]
        if H[1] == 2: words = (p + hl, cs, us, H[7][1])                    # dictionary page: remember it, fetch it only if needed
        elif H[1] == 0:
            n = H[5][1]
            if row < seen + n:
                b = dec(h[hl:hl + cs] if len(h) >= hl + cs else get(p + hl, cs), us); q = 4 + struct.unpack_from("<I", b, 0)[0]; k = row - seen
                if H[5][2] == 0: return _plain(b, q, n)[k]
                i = _rle(b, q + 1, b[q], n)[k]; a, c, u, m = words; return _plain(dec(get(a, c), u), 0, m)[i]
            seen += n
        p += hl + cs
def get(ids, out, workers=8):
    os.makedirs(out, exist_ok=True); rows = table(f"freesound_id in ({','.join(str(int(i)) for i in ids)})")
    def one(x):
        f = f"{out}/{x['freesound_id']}.flac"
        try:
            if not os.path.exists(f): open(f + ".part", "wb").write(clip_bytes(x["shard"], x["off"], x["row"])); os.replace(f + ".part", f)
            return f"{f}  {x['title']}"
        except Exception as e: return f"FAILED {x['freesound_id']}: {e!r}"
    with ThreadPoolExecutor(workers) as ex: print("\n".join(ex.map(one, rows)))
    miss = {int(i) for i in ids} - {x["freesound_id"] for x in rows}; miss and print("not found, or not CC0:", sorted(miss))

def rank(text, folder, top):
    import librosa, onnxruntime as ort, soundfile as sf; from tokenizers import Tokenizer
    d = os.environ.get("CLAP_DIR") or os.path.join(os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")), "models", "clap"); os.path.exists(d + "/tokenizer.json") or sys.exit("The ranking model is missing. Run: bash setup.sh --rank"); o = ort.SessionOptions(); o.intra_op_num_threads = 4; ses = lambda n: ort.InferenceSession(f"{d}/onnx/{n}_model.onnx", o, providers=["CPUExecutionProvider"]); unit = lambda e: e / np.linalg.norm(e)
    tk = Tokenizer.from_file(d + "/tokenizer.json"); tk.no_padding(); T = unit(ses("text").run(None, {"input_ids": np.array([tk.encode(text).ids], "i8")})[0][0]); A = ses("audio"); mel = librosa.filters.mel(sr=48000, n_fft=1024, n_mels=64, fmin=50, fmax=14000, htk=False, norm="slaney"); res = []
    for f in glob.glob(folder + "/*.flac"):
        x, _ = sf.read(f, dtype="f4", always_2d=True, frames=48000 * 60); x = x.mean(1); n = 480000
        if len(x) > n: e = np.convolve(x ** 2, np.ones(4800), "valid")[::4800]; w = np.convolve(e, np.ones(100), "valid"); i = int(w.argmax()) * 4800; x = x[i:i + n]
        x = np.tile(x, max(1, n // len(x))); x = np.pad(x, (0, n - len(x))); m = 10 * np.log10(np.maximum(mel @ np.abs(librosa.stft(x, n_fft=1024, hop_length=480, pad_mode="reflect")) ** 2, 1e-10)); res.append((float(unit(A.run(None, {"input_features": m.T[None, None].astype("f4")})[0][0]) @ T), f))
    for s, f in sorted(res, reverse=True)[:top]: print(f"{s:.2f}  {f}")
def look(path, out):
    import cv2, librosa, soundfile as sf
    x, sr = sf.read(path, dtype="f4", always_2d=True); x = x.mean(1); d = len(x) / sr; S = librosa.feature.melspectrogram(y=x, sr=sr, n_fft=2048, hop_length=max(64, len(x) // 2400), n_mels=128, fmin=30, fmax=16000); L = 10 * np.log10(S + 1e-10); L = np.clip((L - L.max() + 75) / 75, 0, 1); im = cv2.applyColorMap((cv2.resize(L[::-1], (1400, 320)) * 255).astype("u1"), cv2.COLORMAP_INFERNO)
    h = sr // 100; e = 20 * np.log10(np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), h)) / h) + 1e-7); hits = [k / 100 for k in range(4, len(e) - 2) if e[k:k + 3].max() - e[k - 4:k].min() > 12 and e[k:k + 3].max() > e.max() - 26]; hits = [t for i, t in enumerate(hits) if i == 0 or t - hits[i - 1] > .05]
    for t in hits: cv2.line(im, (int(t / d * 1400), 0), (int(t / d * 1400), 14), (255, 255, 255), 1)
    cv2.imwrite(out, im); print(f"{d:.2f} s, loudest {e.max():.0f} dB, quietest {np.percentile(e, 10):.0f} dB, hits at", " ".join(f"{t:.2f}" for t in hits[:40]))
def denoise(x, amount):
    """Spectral gate: learns the steady noise of a recording and lowers it by up to `amount` dB."""
    import librosa
    o = []
    for c in range(x.shape[1]):
        S = librosa.stft(x[:, c], n_fft=2048, hop_length=512); M = np.abs(S); N = np.percentile(M, 20, axis=1, keepdims=True) * 1.9; G = np.maximum(np.clip((M - N) / (M + 1e-9), 0, 1), 10 ** (-amount / 20)); G = np.apply_along_axis(lambda r: np.convolve(r, np.ones(3) / 3, "same"), 0, G); o.append(librosa.istft(S * G, hop_length=512, length=len(x)))
    return np.stack(o, 1)
def cut(path, raw, out, only=()):
    import math, soundfile as sf
    from scipy.signal import butter, resample_poly, sosfiltfilt
    R = 48000; os.makedirs(out, exist_ok=True); C = runpy.run_path(path)["CLIPS"]; done = 0
    for name, (i, a, b, *dn) in C.items():
        if only and name not in only: continue
        f = f"{raw}/{i}.flac"
        if not os.path.exists(f): print(f"missing {f}, get it with: python sfx.py get {i} --out {raw}"); continue
        x, sr = sf.read(f, dtype="f8", always_2d=True); p = max(0, a - 8); x = x[int(p * sr):int((b + 8) * sr)]; g = math.gcd(sr, R); x = resample_poly(x, R // g, sr // g) if sr != R else x
        x = x[:, :1] if x.shape[1] == 1 or np.abs(x[:, 0] - x[:, 1]).mean() < .02 * np.abs(x).mean() else x[:, :2]; x = denoise(x, dn[0]) if dn else x; x = x[int((a - p) * R):int((b - p) * R)]
        if not len(x) or not np.abs(x).max(): print(f"{name}: nothing at {a}-{b} s of {i}"); continue
        x = x - x.mean(0) if name.startswith("ir_") else sosfiltfilt(butter(2, 18, "hp", fs=R, output="sos"), x, axis=0); x *= .7 / np.abs(x).max(); k = min(len(x) // 4, 240); x[-k:] *= np.linspace(1, 0, k)[:, None]; sf.write(f"{out}/{name}.flac", x, R, subtype="PCM_16"); done += 1
    print(done, "clips in", out)
def credits(path, out):
    clips = runpy.run_path(path)["CLIPS"]; by = {}
    for n, c in clips.items(): by.setdefault(c[0], []).append(n)
    rows = {x["freesound_id"]: x for x in table(f"freesound_id in ({','.join(map(str, by))})")}; L = ["# Sound credits", "", f"{len(clips)} clips cut from {len(by)} recordings. All are CC0 (public domain) on Freesound, where credit is optional. Here it is anyway, with thanks.", "", "| Clip | Recording | By |", "|---|---|---|"]
    L += [f"| {', '.join(f'`{n}`' for n in ns)} | [{' '.join(rows[i]['title'].replace('|', '/').split())}](https://freesound.org/people/{quote(rows[i]['username'])}/sounds/{i}/) | {rows[i]['username']} |" for i, ns in by.items()]; open(out, "w").write("\n".join(L) + "\n"); print(len(by), "recordings credited in", out)

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("do", choices=["index", "search", "get", "rank", "look", "cut", "credits"]); a.add_argument("what", nargs="*"); a.add_argument("--out"); a.add_argument("--in", dest="src", default="sounds"); a.add_argument("--max", type=int, default=15); a = a.parse_args()
    if a.do == "index": build_index()
    elif a.do == "search":
        w = " ".join(a.what).lower().split(); T = "lower(title || ' ' || array_to_string(tags, ' ') || ' ' || coalesce(description, ''))"; r = table(" and ".join([f"{T} like ?"] * len(w)), [f"%{x}%" for x in w]); r.sort(key=lambda x: (-sum(q in x["title"].lower() for q in w), len(x["title"])))
        for x in r[:a.max]: print(f"{x['freesound_id']:>7}  {x['title'][:60]:60}  {x['username']}")
        print(len(r), "matches")
    elif a.do == "get": get(a.what, a.out or "sounds")
    elif a.do == "rank": rank(" ".join(a.what), a.src, a.max)
    elif a.do == "cut": cut(a.what[0], a.src, a.out or "audio/sfx", a.what[1:])
    elif a.do == "look": look(a.what[0], a.out or "look.png")
    else: credits(a.what[0], a.out or "CREDITS.md")
