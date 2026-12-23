"""Turn a film project into pictures and video. A project is a folder with film.py, assets/, fonts/ and mix.wav.

  python render.py sheet   PROJECT --a 0 --b 8 --n 12 --out sheet.jpg     quick look: small frames in a grid, seconds to make
  python render.py still   PROJECT --at 3.2 --out frame.png               one frame at full quality
  python render.py preview PROJECT --out preview.mp4                      whole film, small, with sound and a running timecode
  python render.py final   PROJECT --out film.mp4                         whole film, full quality, with sound
  python render.py final   PROJECT --out film.mp4 --redo 12.5-18,40-44    only these seconds changed: the rest is reused from the last render
  python render.py verify  film.mp4 [--like PROJECT]                      check a finished file

preview and final render in short pieces on several workers and can be stopped and started again: finished pieces are kept.
Before both, audit.py checks the type and the pictures. A final is not rendered while it fails.
They work on a frozen copy of the code, so film.py may be edited while a render runs. A final takes long: run it in the background."""
import argparse, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "engine"))
PIECE = 2.0

def film(root, short, code=None):
    """Load film.py. It must define ORIENT ('9:16' or '16:9'), DUR, build() and scene(S, t); FPS defaults to 30."""
    import kit
    p = os.path.join(code or root, "film.py"); sys.path.insert(0, os.path.dirname(os.path.abspath(p))); spec = importlib.util.spec_from_file_location("film", p); m = importlib.util.module_from_spec(spec)
    o = re.search(r"""^ORIENT\s*=\s*["'](9:16|16:9)["']""", open(p).read(), re.M); long_ = round(short * 16 / 9 / 2) * 2
    if not o: raise SystemExit('film.py needs a line ORIENT = "9:16" or ORIENT = "16:9"')
    tall = o[1] == "9:16"
    kit.setup(root, *((short, long_) if tall else (long_, short))); spec.loader.exec_module(m); m.FPS = getattr(m, "FPS", 30); m.build(); return m, kit
def painter(root, short, sub, code=None):
    import stage
    m, kit = film(root, short, code); S = stage.Stage(kit.W, kit.H); fin = stage.Finish(kit.W, kit.H)
    def frame(f): im, fx, n = stage.render_frame(S, m.scene, f, m.FPS, max_sub=sub, step_px=2.6 if short >= 1000 else 5); return fin(im, f, **fx)
    return m, kit, frame
def encoder(out, w, h, fps, *codec): return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", *codec, "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-f", "mp4", out], stdin=subprocess.PIPE)

def piece(o):
    import cv2
    m, kit, frame = painter(o.project, o.short, o.sub, o.code); ff = encoder(o.out + ".part", kit.W, kit.H, m.FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", str(o.crf))
    for f in range(o.f0, o.f1):
        im = frame(f)
        if o.clock: im = im.copy(); s = f"{f / m.FPS:06.2f}"; q = o.short / 540; cv2.putText(im, s, (int(12 * q), int(26 * q)), 0, .62 * q, (0, 0, 0), int(4 * q), cv2.LINE_AA); cv2.putText(im, s, (int(12 * q), int(26 * q)), 0, .62 * q, (255, 255, 255), max(1, int(1.4 * q)), cv2.LINE_AA)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); assert ff.wait() == 0; os.replace(o.out + ".part", o.out)
def frames(f): return int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().rstrip(",") or 0)
def workers():
    ram = next((int(l.split()[1]) / 1e6 for l in open("/proc/meminfo") if l.startswith("MemAvailable")), 8) if os.path.exists("/proc/meminfo") else 8
    return max(1, min((os.cpu_count() or 2) * 3 // 4, int(ram // 3)))
def run(o, short, sub, crf, clock, final):
    ok = subprocess.run([sys.executable, os.path.join(HERE, "audit.py"), o.project]).returncode == 0
    if final and not ok: raise SystemExit("No final render: the film breaks the user's rules on type or pictures, see above.")
    m, kit = film(o.project, short); N = round(m.DUR * m.FPS); audio = o.audio or os.path.join(o.project, "mix.wav"); h = hashlib.sha256(f"{short} {sub} {clock}".encode())
    if o.silent and not final:
        import wave
        audio = os.path.join(o.project, ".render", "silent.wav"); os.makedirs(os.path.dirname(audio), exist_ok=True)
        with wave.open(audio, "wb") as q: q.setnchannels(2); q.setsampwidth(2); q.setframerate(48000); q.writeframes(bytes(4 * round(m.DUR * 48000)))
    if not os.path.exists(audio): raise SystemExit(f"No sound at {audio}. Make the mix first, or pass --audio. To see only the motion, pass --silent (never for the user's preview).")
    code = [f for f in sorted(os.listdir(o.project)) if f.endswith((".py", ".json"))]
    for f in code: h.update(open(os.path.join(o.project, f), "rb").read()) if f != "mix.py" else None
    for d, _, fs in sorted(os.walk(os.path.join(o.project, "assets"))):
        for f in sorted(fs): s = os.stat(os.path.join(d, f)); h.update(f"{d}{f}{s.st_size}{s.st_mtime_ns}".encode())
    for f in ("stage.py", "kit.py", "compositor.cpp"): h.update(open(os.path.join(HERE, "engine", f), "rb").read())
    work = os.path.join(o.project, ".render", h.hexdigest()[:12]); os.makedirs(work, exist_ok=True); [shutil.copy(os.path.join(o.project, f), work) for f in code]
    last = os.path.join(o.project, ".render", f"last-{short}-{sub}.txt"); step = round(PIECE * m.FPS); todo = [(a, min(a + step, N), os.path.join(work, f"{a:06d}.mp4")) for a in range(0, N, step)]
    if o.redo:
        old = open(last).read().strip() if os.path.exists(last) else sys.exit("--redo needs an earlier finished render at this quality"); R = [tuple(map(float, q.split("-"))) for q in o.redo.split(",")]
        for a, b, f in todo:
            g = os.path.join(old, os.path.basename(f))
            if not os.path.exists(f) and os.path.exists(g) and frames(g) == b - a and not any(a / m.FPS < e and b / m.FPS > s for s, e in R): os.link(g, f)
    left = [x for x in todo if not os.path.exists(x[2])]; n = o.workers or workers(); t0 = time.time(); done = []
    print(f"{N} frames at {kit.W}x{kit.H}, {len(left)} of {len(todo)} pieces to render on {n} workers", flush=True); env = {**os.environ, "OMP_NUM_THREADS": str(max(1, round(1.5 * (os.cpu_count() or 2) / n)))}
    def go(x):
        for k in (1, 2):
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "piece", o.project, "--code", work, "--short", str(short), "--sub", str(sub), "--crf", str(crf), "--f0", str(x[0]), "--f1", str(x[1]), "--out", x[2], *(["--clock"] if clock else [])], env=env, capture_output=True, text=True)
            if r.returncode == 0: break
        else: raise SystemExit(f"Piece at {x[0] / m.FPS:.1f} s failed:\n{r.stderr[-1500:]}")
        done.append(1); e = time.time() - t0; print(f"{x[0] / m.FPS:6.1f} s done, {len(done)}/{len(left)}, about {e / len(done) * (len(left) - len(done)) / 60:.1f} min left", flush=True)
    with ThreadPoolExecutor(n) as ex: list(ex.map(go, left))
    open(last, "w").write(work); lst = os.path.join(work, "list.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(x[2])}'\n" for x in todo))
    v = ["-c:v", "libx264", "-profile:v", "high", "-crf", "17", "-maxrate", f"{o.mbps}M", "-bufsize", f"{2 * o.mbps}M", "-preset", "slow", "-g", str(m.FPS // 2), "-bf", "2"] if final else ["-c:v", "copy"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio, "-map", "0:v", "-map", "1:a", *v, *(["-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"] if final else []), "-c:a", "aac", "-b:a", "384k" if final else "192k", "-ar", "48000", "-t", f"{N / m.FPS:.3f}", "-movflags", "+faststart", o.out], check=True)
    print(f"{o.out}: {time.time() - t0:.0f} s, {os.path.getsize(o.out) / 1e6:.1f} MB"); verify(o.out, m, kit)
def verify(path, m=None, kit=None):
    import numpy as np, pyloudnorm as pl
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_streams", "-show_format", "-of", "json", path], capture_output=True, text=True, check=True).stdout); V = next(s for s in j["streams"] if s["codec_type"] == "video"); A = next((s for s in j["streams"] if s["codec_type"] == "audio"), None); bad = []
    err = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "null", "-"], capture_output=True, text=True).stderr.strip(); dv, n = float(V["duration"]), int(V["nb_read_packets"])
    if err: bad.append("decoding errors: " + err[:200])
    if not A: bad.append("no sound")
    else:
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "2", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2).astype("f8"); L = pl.Meter(48000).integrated_loudness(x); pk = 20 * np.log10(np.abs(x).max() + 1e-9)
        if abs(float(A["duration"]) - dv) > .12: bad.append(f"sound is {float(A['duration']):.2f} s, picture {dv:.2f} s")
        if not -16 < L < -13: bad.append(f"loudness {L:.1f} LUFS, expected about -14.5")
        if pk > -.5: bad.append(f"peak {pk:.1f} dB, expected -1 or lower")
        print(f"sound: {A['codec_name']} {A['sample_rate']} Hz, {A['channels']} channels, {L:.1f} LUFS, peak {pk:.1f} dB")
    if m and (V["width"], V["height"]) != (kit.W, kit.H): bad.append(f"size {V['width']}x{V['height']}, expected {kit.W}x{kit.H}")
    if m and n != round(m.DUR * m.FPS): bad.append(f"{n} frames, expected {round(m.DUR * m.FPS)}")
    print(f"picture: {V['codec_name']} {V['width']}x{V['height']}, {n} frames, {dv:.2f} s | {float(j['format']['size']) / 1e6:.1f} MB"); print("PROBLEMS: " + "; ".join(bad) if bad else "File is fine."); return not bad

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("do", choices=["sheet", "still", "preview", "final", "verify", "piece"]); p.add_argument("project")
    for n, t, d in (("--a", float, 0), ("--b", float, None), ("--n", int, 12), ("--at", float, 0), ("--out", str, None), ("--audio", str, None), ("--like", str, None), ("--short", int, None), ("--sub", int, 24), ("--crf", int, 12), ("--f0", int, 0), ("--f1", int, 0), ("--code", str, None), ("--workers", int, None), ("--redo", str, None), ("--mbps", int, 14)): p.add_argument(n, type=t, default=d)
    p.add_argument("--clock", action="store_true"); p.add_argument("--silent", action="store_true"); o = p.parse_args()
    if o.do == "piece": piece(o)
    elif o.do == "verify": sys.exit(0 if verify(o.project, *(film(o.like, 1080) if o.like else ())) else 1)
    elif o.do == "preview": o.out = o.out or "preview.mp4"; run(o, o.short or 540, 6, 22, True, False)
    elif o.do == "final": o.out = o.out or "film.mp4"; run(o, 1080, 24, 14, False, True)
    else:
        import cv2, numpy as np
        t0 = time.time(); m, kit, frame = painter(o.project, 1080 if o.do == "still" else o.short or 324, 24 if o.do == "still" else 4)
        if o.do == "still": cv2.imwrite(o.out or "frame.png", cv2.cvtColor(frame(round(o.at * m.FPS)), cv2.COLOR_RGB2BGR))
        else:
            T = []
            for t in np.linspace(o.a, m.DUR - 1 / m.FPS if o.b is None else o.b, o.n): im = cv2.cvtColor(frame(round(t * m.FPS)), cv2.COLOR_RGB2BGR); cv2.putText(im, f"{t:.2f}", (6, 20), 0, .55, (0, 255, 255), 1, 16); T.append(im)
            c = min(o.n, 6 if kit.tall() else 4); T += [np.zeros_like(T[0])] * (-len(T) % c); cv2.imwrite(o.out or "sheet.jpg", np.vstack([np.hstack(T[i:i + c]) for i in range(0, len(T), c)]))
        print(o.out or "frame.png / sheet.jpg", f"in {time.time() - t0:.1f} s")
