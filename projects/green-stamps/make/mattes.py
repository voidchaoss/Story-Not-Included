"""Subject masks for the photographs (BiRefNet, MIT). python mattes.py RAWDIR OUTDIR name[:l,t,r,b] ...  Saves the straightened grey photo and its mask."""
import sys, os, cv2, numpy as np, onnxruntime as ort
R, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); s = ort.SessionOptions(); s.enable_cpu_mem_arena = False; s.enable_mem_pattern = False; s.intra_op_num_threads = 2
n = ort.InferenceSession(os.path.expanduser("~/.cache/video-studio/models/cutout.onnx"), s, providers=["CPUExecutionProvider"])
for a in sys.argv[3:]:
    a, _, b = a.partition(":"); name, _, tag = a.partition("="); im = cv2.imread(f"{R}/loc_{name}.tif", cv2.IMREAD_UNCHANGED); im = (im/257).astype("u1") if im.dtype == np.uint16 else im; im = im if im.ndim == 2 else cv2.cvtColor(im, 6); h, w = im.shape
    if b: l, t, r, q = map(float, b.split(",")); im = im[int(t*h):int(q*h), int(l*w):int(r*w)]
    k = min(1, 2400/max(im.shape)); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = im.shape
    x = cv2.resize(cv2.cvtColor(im, 8), (1024, 1024), interpolation=cv2.INTER_AREA).astype("f4")/255; x = ((x - np.array([.485, .456, .406], "f4"))/np.array([.229, .224, .225], "f4")).transpose(2, 0, 1)[None]
    m = 1/(1 + np.exp(-n.run(None, {n.get_inputs()[0].name: x})[-1][0, 0])); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1); tag = tag or name; cv2.imwrite(f"{O}/{tag}.png", im); cv2.imwrite(f"{O}/{tag}_m.png", (m*255).astype("u1")); print(tag, im.shape, f"{m.mean():.2f}", flush=True)
