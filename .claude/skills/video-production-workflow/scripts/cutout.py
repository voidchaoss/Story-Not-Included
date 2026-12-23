"""Cut subjects out of photos, ready for parallax.

  python cutout.py photo.jpg --out assets/cut/lander                      automatic cutout (BiRefNet)
  python cutout.py photo.jpg --out assets/cut/lander --box .1,0,.8,.9     only this part of the photo (left, top, right, bottom, 0 to 1)
  python cutout.py print.jpg --out assets/cut/weaver --poly ".2,.1 .7,.15 .8,.9 .1,.95" [--soft 4]   hand-drawn outline, for engravings and busy pictures. Corners come out round: write a point twice to keep it sharp
  options: --max 2600 (longest side), --edge 10 (paper edge in px), --edge-color "#f6ecd9", --keep-largest (drop stray bits)

Always look at OUT_check.jpg: the cutout on blue and on white, with a warning if it touches the picture's border.
Which downloaded picture it came from is written into the project's assets/pictures.json, for audit.py and the credits."""
import argparse, os, sys
import cv2, numpy as np
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("src"); p.add_argument("--out", required=True); p.add_argument("--box"); p.add_argument("--poly"); p.add_argument("--max", type=int, default=2600); p.add_argument("--soft", type=float, default=2.5); p.add_argument("--edge", type=int, default=0); p.add_argument("--edge-color", default="#f6ecd9"); p.add_argument("--keep-largest", action="store_true"); o = p.parse_args()
im = cv2.imread(o.src, cv2.IMREAD_COLOR); im is None and sys.exit(f"Cannot read {o.src}")
if o.box: h, w = im.shape[:2]; a, b, c, d = map(float, o.box.split(",")); im = im[int(b * h):int(d * h), int(a * w):int(c * w)]
k = min(1, o.max / max(im.shape[:2])); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = im.shape[:2]
if o.poly:
    P = np.array([[float(v) for v in q.split(",")] for q in o.poly.split()]) * (w, h)
    for _ in range(3): Q = np.roll(P, -1, 0); P = np.stack([.75 * P + .25 * Q, .25 * P + .75 * Q], 1).reshape(-1, 2)               # rounds the corners
    a = np.zeros((h, w), "f4"); cv2.fillPoly(a, [np.round(P * 16).astype("i4")], 1., cv2.LINE_AA, 4); a = cv2.GaussianBlur(a, (0, 0), o.soft)
else:
    import onnxruntime as ort
    m = os.path.join(os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")), "models", "cutout.onnx"); os.path.exists(m) or sys.exit("The cutout model is missing. Run: bash scripts/setup.sh")
    s = ort.SessionOptions(); s.enable_cpu_mem_arena = False; s.enable_mem_pattern = False; s.intra_op_num_threads = 2; n = ort.InferenceSession(m, s, providers=["CPUExecutionProvider"])     # low memory on purpose: do not run next to a 3D render
    x = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2RGB), (1024, 1024), interpolation=cv2.INTER_AREA).astype("f4") / 255; x = ((x - np.array([.485, .456, .406], "f4")) / np.array([.229, .224, .225], "f4")).transpose(2, 0, 1)[None]
    a = cv2.resize(1 / (1 + np.exp(-n.run(None, {n.get_inputs()[0].name: x})[-1][0, 0])), (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
if o.keep_largest: q, L, S, _ = cv2.connectedComponentsWithStats((a > .5).astype("u1")); a = a * cv2.GaussianBlur((L == 1 + S[1:, 4].argmax()).astype("f4"), (0, 0), 3) if q > 1 else a
c = im.astype("f4"); core = (a > .97).astype("f4"); s = max(3, max(h, w) / 260); u = cv2.GaussianBlur(core, (0, 0), s)[..., None]; near = cv2.GaussianBlur(c * core[..., None], (0, 0), s) / np.maximum(u, 1e-3); f = np.clip((.98 - a) / .4, 0, 1)[..., None] * (u > .02); c = c * (1 - f) + near * f     # edge pixels take the subject's colour, so no halo of the old background
if o.edge: g = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * o.edge + 1,) * 2)); g = cv2.GaussianBlur(g, (0, 0), 1.2); e = np.array([int(o.edge_color.lstrip("#")[i:i + 2], 16) for i in (4, 2, 0)], "f4"); c = c * a[..., None] + e * (1 - a[..., None]); a = np.maximum(a, g)
ys, xs = np.where(a > .02); len(xs) or sys.exit("Nothing was found to cut out. Try --box or --poly."); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; B = [n for n, v in (("left", x0 == 0), ("top", y0 == 0), ("right", x1 == w), ("bottom", y1 == h)) if v]
o_ = np.dstack([c, a * 255])[y0:y1, x0:x1].clip(0, 255).astype("u1"); os.makedirs(os.path.dirname(o.out) or ".", exist_ok=True); cv2.imwrite(o.out + ".webp", o_, [cv2.IMWRITE_WEBP_QUALITY, 92]); al = o_[..., 3:] / 255.
v = np.hstack([o_[..., :3] * al + np.array(bg) * (1 - al) for bg in ((200, 90, 30), (255, 255, 255))]); r = min(1, 1600 / max(v.shape)); cv2.imwrite(o.out + "_check.jpg", cv2.resize(v, None, fx=r, fy=r, interpolation=cv2.INTER_AREA).clip(0, 255).astype("u1"))
print(f"{o.out}.webp {o_.shape[1]}x{o_.shape[0]}, solid {(al > .95).mean() * 100:.0f}%, half-clear {((al > .05) & (al < .95)).mean() * 100:.1f}%" + (f" | cut off at the {', '.join(B)}: hide that side behind something or off the frame" if B else ""))
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; import rights
root, src = rights.project_of(o.out), os.path.basename(o.src)
if root: C = rights.credits(root); print("origin recorded: " + rights.record(root, os.path.relpath(os.path.abspath(o.out) + ".webp", os.path.join(root, "assets")), kind=C.get(src, {}).get("kind", "photo"), **{"from": [src]}) if src in C else f"NOT recorded: {src} is not in credits.json. If it is a download, fetch it with images.py get. If you retouched or joined downloads, name them: images.py origin PROJECT {os.path.relpath(os.path.abspath(o.out), os.path.join(root, 'assets'))} --from RAW FILES")
