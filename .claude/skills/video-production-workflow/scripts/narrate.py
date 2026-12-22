"""The built-in narrator: turns the approved script and its delivery instructions into voice.wav. Free, runs on this machine.

  python narrate.py voices P/voice.txt --out P/voices [--n 3]                          try different narrators on the opening lines
  python narrate.py make   P/voice.txt --as P/voices/2.wav --out P/voice.wav --seconds 60    the whole narration in that voice
  python narrate.py make   P/voice.txt --as P/voices/2.wav --out P/voice.wav --seconds 60 --redo 3,5    new takes of passages 3 and 5 only
  python narrate.py make   P/voice.txt --engine quick --out P/voice.wav                 small, fast voice without acting. For weak machines and drafts

voice.txt is the script with directions:

  voice: Male documentary narrator, 35 to 45, neutral American accent, warm and slightly dry, close to the microphone
  language: English
  say: 1202 = twelve oh two
  say: Sholes = Shoals

  # Quiet and certain, like sharing a secret. Slow.
  The software that landed us on the Moon was woven by hand. [0.7]

  # Tense and urgent, short hard stops.
  Then, minutes before touchdown: alarm 1202. [0.4] The computer choked. [0.3] Restarted. [0.5] And held. [0.8]

Whole numbers and years are read normally in English (1969: nineteen sixty nine). Everything else unusual needs a 'say' line.
'#' starts a new passage and says how to act it. [0.7] is a pause in seconds. 'say' changes only what is spoken, never the script.
Takes about 3 minutes per minute of narration and take, plus loading. Run it in the background."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, time, warnings
HERE = os.path.dirname(os.path.abspath(__file__)); HOME = os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")); PY = HOME + "/ai/bin/python"
if len(sys.argv) > 1 and not {"-h", "--help"} & set(sys.argv) and os.path.realpath(sys.prefix) != os.path.realpath(HOME + "/ai"):
    if not os.path.exists(PY): sys.exit("The narrator is not installed. Run: bash scripts/setup.sh --voice")
    os.execv(PY, [PY, *sys.argv])
warnings.filterwarnings("ignore"); os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error"); sys.path.insert(0, HERE); SR = 24000
LANG = "English Chinese Japanese Korean German French Russian Portuguese Spanish Italian".split()
QUICK = dict(English=("am_michael", "en-us"), Spanish=("em_alex", "es"), French=("ff_siwis", "fr-fr"), Italian=("im_nicola", "it"), Portuguese=("pm_alex", "pt-br"), Hindi=("hm_omega", "hi"))

def read(path):
    """voice.txt -> settings and passages. A passage is a direction and pieces of text, each with the pause after it."""
    cfg = dict(voice="", language="English", say=[]); P = []
    for l in open(path, encoding="utf-8"):
        l = l.strip(); m = re.match(r"(voice|language|say)\s*:\s*(.+)", l, re.I)
        if not l: continue
        if m and not P: k = m[1].lower(); cfg[k] = cfg["say"] + [[s.strip() for s in m[2].split("=", 1)]] if k == "say" else m[2].strip()
        elif l[0] == "#": P.append(dict(how=l.lstrip("# ").strip(), bits=[]))
        else:
            if not P: P.append(dict(how="", bits=[]))
            q = re.split(r"\[\s*([\d.]+)\s*s?\s*\]", l)
            for i in range(0, len(q), 2):
                if q[i].strip(): P[-1]["bits"].append([q[i].strip(), None])
                if i + 1 < len(q) and P[-1]["bits"]: P[-1]["bits"][-1][1] = float(q[i + 1])
    P = [p for p in P if p["bits"]]
    for p in P:
        p["text"] = " ".join(b[0] for b in p["bits"]); s = p["text"]
        for a, b in cfg["say"]: s = re.sub(r"(?<!\w)" + re.escape(a) + r"(?!\w)", b, s)
        if cfg["language"].lower() == "english": s = re.sub(r"(?<![\w$£€.,])\d[\d,]*(?![\w%.,]*\d|[%\w])", lambda m: " ".join(number(m[0])) + ("," if m[0].endswith(",") else ""), s)     # 1969 -> nineteen sixty nine. Left as digits, a year can come out as "one nine six nine"
        p["said"] = s; p["words"] = len(plain(s)); p["pace"] = pace(p["how"]) if " " in s.strip() else (0, 9999); left = re.findall(r"\S*\d\S*", s)
        if left: print(f"NOTE: write a 'say:' line for {', '.join(left)}, so that it is read the way you mean.")
    if not P: sys.exit("No text found in " + path)
    long_ = [i + 1 for i, p in enumerate(P) if p["words"] > 70]
    if long_: print(f"NOTE: passages {long_} are long. Under about 60 words the acting is better and mistakes are cheaper.")
    return cfg, P

def plain(x): import voice; return voice.plain(x)
def number(x): import voice; y = x.rstrip(","); return voice.say(int(y.replace(",", ""))) if "," in y else voice.plain(y)     # 1,969 is an amount, 1969 a year
def pace(how):
    """The words a minute a direction asks for while speaking, as (lowest, highest)."""
    h = how.lower(); slow, fast = re.search(r"\b(slow|slowly|unhurried|lingering)\b", h), re.search(r"\b(fast|faster|quick|quickly|rapid)\b", h)
    return (0, 9999) if bool(slow) == bool(fast) else (0, 190) if slow else (165, 9999)

class Actor:
    """One model does both jobs: it designs a voice from words, then keeps that voice while following a direction for each passage."""
    def __init__(s, cfg):
        import torch; keep = [os.dup(1), os.dup(2)]; null = os.open(os.devnull, os.O_WRONLY); os.dup2(null, 1); os.dup2(null, 2)     # the library prints pages of advice on import
        try: from qwen_tts import Qwen3TTSModel
        finally: os.dup2(keep[0], 1); os.dup2(keep[1], 2)
        import logging; logging.disable(logging.WARNING)
        torch.set_num_threads(os.cpu_count()); torch.set_grad_enabled(False); s.t = torch; s.cfg = cfg
        if cfg["language"].title() not in LANG: sys.exit(f"This narrator speaks {', '.join(LANG)}. For another language ask the user for a recording, or try --engine quick ({', '.join(QUICK)}).")
        s.m = Qwen3TTSModel.from_pretrained(HOME + "/models/voice", device_map="cpu", dtype=torch.bfloat16, attn_implementation="sdpa"); s.m.model.generate_speaker_prompt = lambda p: [None] * len(p["ref_code"]); s.tok = lambda x: s.m._tokenize_texts([x])[0]
    def speak(s, jobs, anchor=None, seed=1):
        """jobs: [(text, direction)]. anchor: (wav path, its text) fixes the voice. Returns audio, or None for a take that ran away."""
        n = len(jobs); size = lambda a: len(plain(a)) * 9; cap = max(size(a) for a, _ in jobs) + 40; k = {}; code = None
        if anchor: code = s.m.model.speech_tokenizer.encode([anchor[0]]).audio_codes[0]; k = dict(ref_ids=[s.tok(s.m._build_ref_text(anchor[1]))] * n, voice_clone_prompt=dict(ref_code=[code] * n, ref_spk_embedding=[None] * n, x_vector_only_mode=[False] * n, icl_mode=[True] * n))
        s.t.manual_seed(seed); how = lambda d: s.tok(s.m._build_instruct_text((s.cfg["voice"].rstrip(". ") + ". " + d).strip()))
        out, _ = s.m.model.generate(input_ids=[s.tok(s.m._build_assistant_text(a)) for a, _ in jobs], instruct_ids=[how(d) for _, d in jobs], languages=[s.cfg["language"].title()] * n, **k, **s.m._merge_generate_kwargs(max_new_tokens=cap)); R = []
        for c, (a, _) in zip(out, jobs):
            if len(c) >= size(a) + 38 or len(c) < 3: R.append(None); continue
            w, sr = s.m.model.speech_tokenizer.decode([{"audio_codes": s.t.cat([code, c]) if anchor else c}]); w = w[0]; R.append(w[int(len(code) / (len(code) + len(c)) * len(w)):] if anchor else w)
        return R

class Judge:
    """Measures a take: are the words right, is it the same person, does it sound natural? A stand-in for ears, so tell the user it is one."""
    def __init__(s):
        import onnxruntime as ort, torch; from faster_whisper import WhisperModel; import voice
        s.t = torch; s.plain = voice.plain; s.asr = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=os.cpu_count()); s.spk = ort.InferenceSession(HOME + "/models/speaker.onnx", providers=["CPUExecutionProvider"])
        torch.hub.set_dir(HOME + "/models/hub"); s.mos = torch.hub.load(HOME + "/models/naturalness", "utmos22_strong", source="local", trust_repo=True, verbose=False)
    def who(s, x):
        import numpy as np, torchaudio.compliance.kaldi as K; from scipy.signal import resample_poly
        y = resample_poly(x, 2, 3).astype("f4"); b = K.fbank(s.t.tensor(y)[None] * 32768, num_mel_bins=80, sample_frequency=16000, window_type="hamming"); e = s.spk.run(None, {s.spk.get_inputs()[0].name: (b - b.mean(0)).numpy()[None]})[0][0]; return e / np.linalg.norm(e)
    def __call__(s, x, said, lang, anchor=None):
        import difflib; from scipy.signal import resample_poly
        W = [w for g in s.asr.transcribe(resample_poly(x, 2, 3).astype("f4"), language=dict(zip(LANG, "en zh ja ko de fr ru pt es it".split())).get(lang.title(), "hi"), word_timestamps=True)[0] for w in g.words]; a, b = s.plain(said), s.plain(" ".join(w.word for w in W)); M = difflib.SequenceMatcher(None, a, b, autojunk=False)
        letters = difflib.SequenceMatcher(None, "".join(a), "".join(b), autojunk=False).ratio() if a else 0
        return dict(words=round(letters, 3), differs=[f"{' '.join(a[i:j])} -> {' '.join(b[k:l])}" for t, i, j, k, l in M.get_opcodes() if t != "equal"], same=round(float(s.who(x) @ anchor), 2) if anchor is not None else None, natural=round(float(s.mos(s.t.tensor(x.astype("f4"))[None], SR)), 2), heard=[[w.word.strip(), round(w.start, 3), round(w.end, 3)] for w in W])

def quiet(x):
    """Silent stretches of at least 40 ms, as sample ranges."""
    import numpy as np
    h = 240; F = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); q = np.r_[0, F < max(F.max() * 10 ** (-38 / 20), 1e-5), 0]; d = np.diff(q.astype(int)); return [(a * h, b * h) for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if b - a >= 4]
def trim(x):
    Q = quiet(x); a = Q[0][1] if Q and Q[0][0] == 0 else 0; b = Q[-1][0] if Q and Q[-1][1] >= len(x) - 480 else len(x); return max(0, a - 480), min(len(x), b + 1200)
def tempo_of(x, words):
    """Words a minute while speaking. Silences over a quarter of a second do not count, because the script sets those."""
    a, b = trim(x); return round(words / max(.3, (b - a - sum(min(v, b) - max(u, a) for u, v in quiet(x) if min(v, b) - max(u, a) > SR / 4)) / SR) * 60)
def shape(x, p, heard, plain, scale):
    """Set the pauses the script asks for inside a passage. They go where the narrator already breathes."""
    import numpy as np
    a0, b0 = trim(x); marks = []; H = [w for w in heard for _ in plain(w[0])]; n = 0; total = sum(len(plain(b[0])) for b in p["bits"]); Q = quiet(x)
    for b in p["bits"][:-1]:
        n += len(plain(b[0]))
        if b[1] is None or not H: continue
        i = min(len(H) - 1, max(1, round(n / total * len(H)))); t = (H[i - 1][2] + H[i][1]) / 2 * SR; near = [q for q in Q if q[0] > a0 and q[1] < b0 and abs((q[0] + q[1]) / 2 - t) < .7 * SR]
        if near: q = max(near, key=lambda q: (q[1] - q[0]) / SR - .5 * abs((q[0] + q[1]) / 2 - t) / SR); marks.append((q, b[1] * scale))
    out, at = [], a0
    for (u, v), sec in sorted(set(marks)):
        if u < at: continue
        k = int(sec * SR); keep = min(v - u, k); out += [x[at:u + keep // 2], np.zeros(k - keep), x[v - (keep - keep // 2):v]]; at = v
    y = np.concatenate(out + [x[at:b0]]).astype("f8"); f = 120; y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y

def finish(parts, P, out, seconds, plain):
    """Join the passages, even out the level, fit the length and write a clean 48 kHz file."""
    import numpy as np, pyloudnorm as pl, soundfile as sf; from scipy.signal import butter, sosfiltfilt
    lev = [20 * np.log10(np.sqrt((x[np.abs(x) > .02] ** 2).mean()) + 1e-9) for x, _ in parts]; mid = float(np.median(lev))
    def build(scale):
        o = [np.zeros(int(.15 * SR))]
        for i, ((x, heard), p, l) in enumerate(zip(parts, P, lev)):
            last = i == len(P) - 1; gap = p["bits"][-1][1] if p["bits"][-1][1] is not None else .45; o += [shape(x, p, heard, plain, scale) * 10 ** ((mid - l) / 2 / 20), np.zeros(int((.5 if last else gap * scale) * SR))]     # half of a passage's own loudness stays, so quiet lines stay quiet
        return np.concatenate(o)
    y = build(1.); note = ""
    if seconds:
        full = len(y) / SR; pause = (len(build(1.2)) - len(y)) / SR * 5; scale = float(np.clip(1 + (seconds - full) / max(pause, .1), .75, 1.35)); y = build(scale); tempo = float(np.clip(len(y) / SR / seconds, .95, 1.06)); note = f" | pauses x{scale:.2f}, speed x{tempo:.2f}"
    else: tempo = 1.
    y = sosfiltfilt(butter(2, 65, "high", fs=SR, output="sos"), y); tmp = out + ".tmp.wav"; sf.write(tmp, y / max(1, np.abs(y).max() / .95), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", "aresample=48000:resampler=soxr:precision=28" + (f",atempo={tempo:.4f}" if abs(tempo - 1) > .004 else ""), "-c:a", "pcm_f32le", tmp + "2.wav"], check=True, timeout=600, stdin=subprocess.DEVNULL)     # in this order: speed before resampling freezes ffmpeg 6
    y, sr = sf.read(tmp + "2.wav"); os.remove(tmp); os.remove(tmp + "2.wav"); y *= 10 ** ((-19 - pl.Meter(sr).integrated_loudness(y)) / 20); y = np.where(np.abs(y) > .6, np.sign(y) * (.6 + .19 * np.tanh((np.abs(y) - .6) / .19)), y); sf.write(out, y, sr, subtype="PCM_24"); return len(y) / sr, note

def voices(o):
    import soundfile as sf
    cfg, P = read(o.plan); T = []
    for x in re.split(r"(?<=[.!?])\s+", " ".join(p["said"] for p in P)):
        T.append(x)
        if len(" ".join(T).split()) >= 20: break
    text = " ".join(T); os.makedirs(o.out, exist_ok=True); J = Judge(); A = Actor(cfg); R = A.speak([(text, "Natural, calm and clear.")] * o.n, seed=o.seed); del A; print(f"Text: {text}")
    for i, x in enumerate(R, 1):
        if x is None: print(f"{i}: failed"); continue
        a, b = trim(x); x = x[a:b]; q = J(x, text, cfg["language"]); f = f"{o.out}/{i}.wav"; sf.write(f, x, SR); json.dump(dict(text=text, voice=cfg["voice"], **q), open(f[:-4] + ".json", "w"), ensure_ascii=False); print(f"{i}: {len(x) / SR:.1f} s, words {q['words']:.0%}, natural {q['natural']} of 5, pitch {pitch(x):.0f} Hz{'  DIFFERENT WORDS: ' + '; '.join(q['differs']) if q['words'] < .97 else ''}")
    print("Pick one that has every word right. A sample of the best one can go to the user with the script.")
def pitch(x):
    import librosa, numpy as np
    f, v, _ = librosa.pyin(x.astype("f4"), fmin=60, fmax=400, sr=SR); return float(np.nanmedian(f[v])) if v.any() else 0

def make(o):
    import numpy as np, soundfile as sf
    cfg, P = read(o.plan); work = os.path.join(os.path.dirname(os.path.abspath(o.out)), ".voice"); os.makedirs(work, exist_ok=True); log = work + "/takes.json"; t0 = time.time()
    old = json.load(open(log)) if os.path.exists(log) else {}; who = hashlib.md5(open(o.as_, "rb").read()).hexdigest()[:10] if o.as_ and os.path.exists(o.as_) else o.engine; key = lambda p: re.sub(r"\W+", "", p["said"].lower())[:80] + "|" + p["how"] + "|" + who + "|" + cfg["voice"]; redo = {int(x) for x in o.redo.split(",") if x}; T = {}; todo = []
    for i, p in enumerate(P, 1):
        T[i] = [t for t in old.get(key(p), []) if os.path.exists(work + "/" + t["file"])]
        if i in redo or not T[i]: todo.append(i)
    if o.engine == "quick":
        from kokoro_onnx import Kokoro; v, l = QUICK.get(cfg["language"].title(), QUICK["English"]); K = Kokoro(HOME + "/models/quick.onnx", HOME + "/models/quick-voices.bin"); made = {(i, 0): np.asarray(K.create(P[i - 1]["said"], voice=o.speaker or v, speed=o.speed, lang=l)[0]) for i in todo}; ref = None
    else:
        if not o.as_ or not os.path.exists(o.as_[:-4] + ".json"): sys.exit("Choose the narrator first: narrate.py voices, then --as P/voices/2.wav")
        ref = json.load(open(o.as_[:-4] + ".json"))["text"]; made = {}; seed = o.seed + sum(len(v) for v in T.values()); J = Judge() if todo else None     # first, so that a missing part shows before the long work
        if todo:
            A = Actor(cfg); jobs = sorted([(i, k) for i in todo for k in range(o.takes)], key=lambda j: P[j[0] - 1]["words"])
            for a in range(0, len(jobs), 6):
                B = jobs[a:a + 6]; R = A.speak([(P[i - 1]["said"], P[i - 1]["how"]) for i, _ in B], (o.as_, ref), seed + a); made.update({j: x for j, x in zip(B, R) if x is not None}); print(f"  recorded {min(a + 6, len(jobs))} of {len(jobs)} takes, {time.time() - t0:.0f} s", flush=True)
            del A
    J = Judge() if made and o.engine == "quick" else J if made else None; anchor = J.who(sf.read(o.as_)[0]) if J and ref else None
    for (i, k), x in sorted(made.items()): f = f"{i:03d}-{int(time.time() * 1000) % 10 ** 9}.wav"; sf.write(f"{work}/{f}", x, SR, subtype="FLOAT"); T[i].append(dict(file=f, new=True, pace=tempo_of(x, P[i - 1]["words"]), **J(x, P[i - 1]["said"], cfg["language"], anchor)))
    parts = []; print("\n #  take    words  same voice  natural  speed while speaking")
    for i, p in enumerate(P, 1):
        if not T[i]: sys.exit(f"Passage {i} failed every time. Shorten it, or write difficult words as they sound with 'say:'.")
        C = [t for t in T[i] if t.get("new")] if i in redo else T[i]; off = lambda t: max(0, t["pace"] - p["pace"][1], p["pace"][0] - t["pace"]); best = max(C or T[i], key=lambda t: (t["words"] >= .97, t["natural"] + 1.5 * min(t["same"] or 1, .8) + 4 * min(t["words"], .97) - off(t) / 60))
        T[i].remove(best); T[i].insert(0, best); [t.pop("new", None) for t in T[i]]; parts.append((sf.read(f"{work}/{best['file']}")[0], best["heard"])); warn = [f"heard: {'; '.join(best['differs'])}"] if best["differs"] else []; warn += ["voice drifted, redo"] * ((best["same"] or 1) < .65) + ["sounds unnatural, redo"] * (best["natural"] < 3.6) + [f"{'faster' if best['pace'] > p['pace'][1] else 'slower'} than directed"] * (off(best) > 0)
        print(f"{i:2}  1 of {len(T[i])}  {best['words']:5.0%}  {best['same'] if best['same'] is not None else '-':>8}  {best['natural']:8}  {best['pace']:7} words/min   {'  '.join(warn)}"); old[key(p)] = T[i]
    json.dump(old, open(log, "w"), ensure_ascii=False)
    import voice; d, note = finish(parts, P, o.out, o.seconds, voice.plain); print(f"\n{o.out}: {d:.1f} s{f', target {o.seconds:.0f} s' if o.seconds else ''}{note} | made in {time.time() - t0:.0f} s\nNow run voice.py check on it with script.txt, as for any voiceover. A difference in 'heard' is a wrong word or the recogniser's spelling: decide for each one.")
    if o.seconds and abs(d - o.seconds) > .05 * o.seconds: print(f"It is {d - o.seconds:+.1f} s off. Write 'slower' or 'faster' into the directions, or change the words, instead of stretching it more.")
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_subparsers(dest="do", required=True)
    a = q.add_parser("voices"); a.add_argument("plan"); a.add_argument("--out", required=True); a.add_argument("--n", type=int, default=3); a.add_argument("--seed", type=int, default=1)
    a = q.add_parser("make"); a.add_argument("plan"); a.add_argument("--as", dest="as_"); a.add_argument("--out", required=True); a.add_argument("--seconds", type=float); a.add_argument("--takes", type=int, default=2); a.add_argument("--redo", default=""); a.add_argument("--seed", type=int, default=11); a.add_argument("--engine", choices=["actor", "quick"], default="actor"); a.add_argument("--speaker"); a.add_argument("--speed", type=float, default=1.0)
    o = p.parse_args(); dict(voices=voices, make=make)[o.do](o)
