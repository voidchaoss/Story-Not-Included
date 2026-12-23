"""The older photographs in one ink on cream, people cut out of their backgrounds: ph_* pictures from the Library of Congress originals.
python photos.py MATTES OUT (MATTES from mattes.py, OUT = assets/cut)"""
import sys, os
import cv2, numpy as np
MAT, OUT = sys.argv[1:3]; ONLY = sys.argv[3:]; HERE = os.path.dirname(os.path.abspath(__file__)); RAW = HERE + "/../assets/raw"; os.makedirs(OUT, exist_ok=True)
INK = "#13211b"
H = lambda h: np.array([int(h[i:i+2], 16) for i in (5, 3, 1)], "f4")/255                      # BGR
def save(n, a, q=93): a = np.asarray(a); a = a if a.dtype == np.uint8 else (a.clip(0, 1)*255 + .5).astype("u1"); cv2.imwrite(f"{OUT}/{n}.webp", a, [cv2.IMWRITE_WEBP_QUALITY, q]); print(n, a.shape, flush=True)
def nz(h, w, b, s): g = cv2.GaussianBlur(np.random.default_rng(s).standard_normal((h, w)).astype("f4"), (0, 0), b); return g/g.std()
def duo(g, a=INK, b="#f3ecdc", lo=None, hi=None, gam=1.): lo = np.percentile(g, 1) if lo is None else lo; hi = np.percentile(g, 99.2) if hi is None else hi; t = np.clip((g - lo)/(hi - lo), 0, 1)[..., None]**gam; return H(a)*(1 - t) + H(b)*t
def trim(a, p=2): ys, xs = np.where(a[..., 3] > .02); return a[max(0, ys.min()-p):ys.max()+p, max(0, xs.min()-p):xs.max()+p]
want = lambda n: not ONLY or any(n.startswith(o) for o in ONLY)
def resize(a, k): return cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
def cutmat(n, poly=None, gam=1., mx=1700):
    g = cv2.imread(f"{MAT}/{n}.png", 0).astype("f4")/255; m = cv2.imread(f"{MAT}/{n}_m.png", 0).astype("f4")/255; h, w = g.shape
    if poly is not None: q = np.zeros((h, w), "f4"); cv2.fillPoly(q, [np.array([(x*w, y*h) for x, y in poly], "i4")], 1.); m = m*cv2.GaussianBlur(q, (0, 0), 2.)
    c = duo(g, gam=gam); core = (m > .97).astype("f4"); u = cv2.GaussianBlur(core, (0, 0), 8)[..., None]; near = cv2.GaussianBlur(c*core[..., None], (0, 0), 8)/np.maximum(u, 1e-3); f = np.clip((.98 - m)/.4, 0, 1)[..., None]*(u > .02); a = np.dstack([c*(1-f) + near*f, m]); a = trim(a); k = min(1, mx/max(a.shape)); return resize(a, k)

# ---------- people and photos ----------
if want("ph"):
    save("ph_pair", cutmat("checkout", gam=.95)); save("ph_customer", cutmat("checkout", [(0, 0), (.47, 0), (.47, .36), (.36, .45), (.385, .58), (.388, .76), (.40, .825), (.475, .805), (.53, .775), (.545, .757), (.532, .755), (.532, .684), (.58, .668), (.77, .653), (.795, .685), (.805, .735), (.79, .748), (.725, .752), (.712, .775), (.69, .787), (.60, .792), (.53, .825), (.505, .87), (.42, .918), (.40, .925), (.42, 1), (0, 1)], .95))
    def behind(n, out, gam=.9):
        g = cv2.imread(f"{MAT}/{n}.png", 0).astype("f4")/255; m = cv2.imread(f"{MAT}/{n}_m.png", 0); c = duo(g, gam=gam); hole = cv2.dilate((m > 20).astype("u1"), np.ones((31, 31))); sm = resize(c, .25); hs = cv2.resize(hole, (sm.shape[1], sm.shape[0]), interpolation=0); fl = cv2.GaussianBlur(cv2.inpaint((sm*255).astype("u1"), hs, 9, cv2.INPAINT_TELEA).astype("f4")/255, (0, 0), 5); fl = cv2.resize(fl, (c.shape[1], c.shape[0])); mm = cv2.GaussianBlur(hole.astype("f4"), (0, 0), 9)[..., None]; save(out, c*(1-mm) + fl*mm, 88)
    behind("checkout", "ph_checkout_bg"); behind("counter", "ph_counter_bg", .85)
    save("ph_clerk", cutmat("counter", [(.40, 0), (1, 0), (1, .66), (.40, .66)], .9)); save("ph_head", cutmat("counter", [(0, 0), (.45, 0), (.45, 1), (0, 1)], .9))
    save("ph_cart", cutmat("cartwoman", gam=.95)); save("ph_coat", cutmat("coat", gam=.8))
    for n, s, box in (("ph_aisle", "2017657528", (.05, .04, .97, .97)), ("ph_shelf", "2017657526", (.36, .04, .97, .96)), ("ph_floor", "2023630508", (.02, .04, .98, .96)), ("ph_front", "2023630689", (.02, .04, .98, .96)), ("ph_wald", "2006686058", (.15, .045, .965, .275))):
        a = cv2.imread(f"{RAW}/loc_{s}.tif", 0).astype("f4")/255; h, w = a.shape; a = a[int(box[1]*h):int(box[3]*h), int(box[0]*w):int(box[2]*w)]; a = resize(a, min(1, 2200/max(a.shape))); save(n, duo(a, gam=.9), 88)
