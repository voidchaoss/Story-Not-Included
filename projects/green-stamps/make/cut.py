"""Cuts several subjects in one go: the cutout model on a box of the photograph, held inside an optional hand-drawn outline.
JOBS: name -> (file, box left, top, right, bottom in 0..1, outline points in box fractions or None, options)"""
import sys, os, json, cv2, numpy as np, time
P = sys.argv[1]; ONLY = set(sys.argv[2:]); sys.path.insert(0, os.path.join(P, "make")); from cutlist import JOBS
SK = os.path.join(P, "../../.claude/skills/video-production-workflow/scripts"); sys.path.insert(0, SK); import rights
S_ = None
def model(im):
    global S_
    if S_ is None:
        import onnxruntime as ort; s = ort.SessionOptions(); s.enable_cpu_mem_arena = False; s.enable_mem_pattern = False; s.intra_op_num_threads = 4
        S_ = ort.InferenceSession(os.path.expanduser("~/.cache/video-studio/models/cutout.onnx"), s, providers=["CPUExecutionProvider"])
    h, w = im.shape[:2]; x = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2RGB), (1024, 1024), interpolation=cv2.INTER_AREA).astype("f4") / 255; x = ((x - np.array([.485, .456, .406], "f4")) / np.array([.229, .224, .225], "f4")).transpose(2, 0, 1)[None]
    return cv2.resize(1 / (1 + np.exp(-S_.run(None, {S_.get_inputs()[0].name: x})[-1][0, 0])), (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
def poly(pts, w, h, soft, rnd=3):
    Q = np.array(pts, "f8") * (w, h)
    for _ in range(rnd): R = np.roll(Q, -1, 0); Q = np.stack([.75 * Q + .25 * R, .25 * Q + .75 * R], 1).reshape(-1, 2)
    a = np.zeros((h, w), "f4"); cv2.fillPoly(a, [np.round(Q * 16).astype("i4")], 1., cv2.LINE_AA, 4); return cv2.GaussianBlur(a, (0, 0), soft) if soft else a
out = f"{P}/assets/cut"; os.makedirs(out, exist_ok=True); chk = sys.argv[1] + "/.check"; os.makedirs(chk, exist_ok=True)
for n, (f, box, pts, o) in JOBS.items():
    if ONLY and n not in ONLY: continue
    t = time.time(); im = cv2.imread(f"{P}/assets/raw/{f}", cv2.IMREAD_COLOR); H, W = im.shape[:2]; a, b, c, d = box; im = im[int(b * H):int(d * H), int(a * W):int(c * W)]
    k = o["up"] if o.get("up") else min(1, o.get("max", 2200) / max(im.shape[:2])); im = cv2.fastNlMeansDenoisingColored(im, None, o["clean"], 0, 5, 15) if o.get("clean") else im; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4 if k > 1 else cv2.INTER_AREA); h, w = im.shape[:2]; m = np.ones((h, w), "f4")
    lim = poly(pts, w, h, o.get("soft", 1.6)) if pts else m
    if o.get("add"): lim = np.maximum.reduce([lim] + [poly(q, w, h, o.get("soft", 1.6)) for q in o["add"]])
    if o.get("model", True): A = model(im); A = np.clip((A - .08) / .84, 0, 1); al = A * lim
    else: al = lim
    if o.get("keep"): al = np.maximum(al, np.maximum.reduce([poly(q, w, h, 1.6) for q in o["keep"]]))
    if o.get("drop"): al = al * (1 - np.maximum.reduce([poly(q, w, h, 1.6) for q in o["drop"]]))
    if o.get("largest", True): q, L, S, _ = cv2.connectedComponentsWithStats((al > .5).astype("u1")); al = al * cv2.GaussianBlur((L == 1 + S[1:, 4].argmax()).astype("f4"), (0, 0), 3) if q > 1 else al
    c_ = im.astype("f4"); core = (al > .97).astype("f4"); s = max(3, max(h, w) / 260); u = cv2.GaussianBlur(core, (0, 0), s)[..., None]; near = cv2.GaussianBlur(c_ * core[..., None], (0, 0), s) / np.maximum(u, 1e-3); g = np.clip((.98 - al) / .4, 0, 1)[..., None] * (u > .02); c_ = c_ * (1 - g) + near * g
    ys, xs = np.where(al > .02); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; o_ = np.dstack([c_, al * 255])[y0:y1, x0:x1].clip(0, 255).astype("u1"); cv2.imwrite(f"{out}/{n}.webp", o_, [cv2.IMWRITE_WEBP_QUALITY, 92])
    al = o_[..., 3:] / 255.; v = np.hstack([o_[..., :3] * al + np.array(bg) * (1 - al) for bg in ((60, 200, 40), (255, 255, 255))]); r = min(1, 900 / v.shape[0], 900 / v.shape[1]); cv2.imwrite(f"{chk}/{n}.jpg", cv2.resize(v, None, fx=r, fy=r, interpolation=cv2.INTER_AREA).clip(0, 255).astype("u1"))
    rights.record(P, f"cut/{n}.webp", kind=rights.credits(P)[f].get("kind", "photo"), **{"from": [f]}); print(n, o_.shape[1], "x", o_.shape[0], f"solid {(al > .95).mean():.0%}", f"{time.time() - t:.0f}s", flush=True)
