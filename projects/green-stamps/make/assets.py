"""Everything in assets/cut that is not a person or an object cut out by cut.py: the stamp, book pages, photo prints with a border, document pages, backgrounds.
All of it comes from the photographs and scans in assets/raw. The origin of each file is written into assets/pictures.json."""
import math, sys, os, subprocess, cv2, numpy as np
P = sys.argv[1]; ONLY = set(sys.argv[2:]); R, C = f"{P}/assets/raw/", f"{P}/assets/cut/"
sys.path.insert(0, os.path.join(P, "../../.claude/skills/video-production-workflow/scripts")); import rights
def want(n): return not ONLY or n in ONLY
def save(n, a, src, q=90): cv2.imwrite(f"{C}{n}.webp", a.clip(0, 255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, q]); rights.record(P, f"cut/{n}.webp", kind=rights.credits(P)[src[0]].get("kind", "photo"), **{"from": src}); print(n, a.shape[1], "x", a.shape[0], flush=True)
def crop(f, box, long=None): im = cv2.imread(R + f, 1); H, W = im.shape[:2]; a, b, c, d = box; im = im[int(b * H):int(d * H), int(a * W):int(c * W)]; k = (long or 9e9) / max(im.shape[:2]); return cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else im
def noise(h, w, s, seed): g = cv2.GaussianBlur(np.random.default_rng(seed).standard_normal((h, w)).astype("f4"), (0, 0), s); return g / g.std()
INK, PAPER = np.array([40, 72, 14], "f4"), np.array([206, 228, 238], "f4")                       # BGR: green ink, cream paper
SRC = ["loc_2016647326.tif"]

def stamp(w=720):
    t = "/tmp/_stamp.png"; os.path.exists(t) or subprocess.run([sys.executable, f"{P}/make/stamp.py", P, t], check=True); g = cv2.imread(t, 0).astype("f4") / 255; g = cv2.GaussianBlur(g, (0, 0), 1.2)[18:-18, 22:-22]; h = round(w * .66); g = cv2.resize(g, (w, h), interpolation=cv2.INTER_AREA)
    m = np.zeros((h, w), "f4"); m[24:-24, 26:-26] = 1; m = cv2.GaussianBlur(m, (0, 0), 5); g = np.clip(.5 + (g - .47) * 1.45, .02, 1); g = 1 - (1 - g) * m                                 # the white rim of a single stamp
    n = noise(h, w, 1.1, 3) * .012 + noise(h, w, 18, 4) * .012; c = INK * (1 - g[..., None]) + PAPER * g[..., None]; return c * (1 + n[..., None])
def perf(a, nx=15, ny=10, r=.33):
    h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype("f4"); d = np.full((h, w), 9e9, "f4"); px, py = w / nx, h / ny
    for e in (y, h - y): d = np.minimum(d, np.hypot(((x / px) % 1 - .5) * px, e) - r * px)
    for e in (x, w - x): d = np.minimum(d, np.hypot(e, ((y / py) % 1 - .5) * py) - r * py)
    return np.dstack([a, np.clip(d + .5, 0, 1) * 255])
if want("stamp") or want("page_full") or want("strip"):
    S = stamp(); save("stamp", perf(S), SRC)
    s = cv2.resize(S, (300, 198), interpolation=cv2.INTER_AREA); h, w = s.shape[:2]
    T = perf(s, 14, 9)[..., :3].copy(); al = perf(s, 14, 9)[..., 3:] / 255; T = T * al + np.array([150, 170, 178]) * (1 - al); T = np.rot90(T, -1); a = np.full(T.shape[:2], 255, "f4"); a[:, :0] = 0; save("strip", np.dstack([T, a]), SRC)          # one stamp of an endless strip, turned for ribbon()
    def page(n, seed=1, empty=False, only=None):
        nx, ny, sw, sh = 5, 10, 236, 156; mx, my = 60, 78; H, W = ny * sh + 2 * my, nx * sw + 2 * mx; pg = np.ones((H, W, 3), "f4") * PAPER * (1 + .012 * noise(H, W, 1, seed)[..., None] + .018 * noise(H, W, 40, seed + 1)[..., None]); r = np.random.default_rng(seed)
        for j in range(ny):
            for i in range(nx):
                x, y = mx + i * sw, my + j * sh; cv2.rectangle(pg, (x + 5, y + 5), (x + sw - 6, y + sh - 6), (150, 172, 168), 2, cv2.LINE_AA)
                if j * nx + i >= n: continue
                q = perf(cv2.resize(S, (sw - 4, sh - 3), interpolation=cv2.INTER_AREA) * r.uniform(.93, 1.04), 13, 9); M = cv2.getRotationMatrix2D((sw / 2, sh / 2), r.uniform(-1.6, 1.6), 1); M[:, 2] += (2 + r.uniform(-3, 3), 1.5 + r.uniform(-2, 2))
                q = cv2.warpAffine(q, M, (sw + 8, sh + 8), flags=cv2.INTER_AREA); yy, xx = slice(y - 2, y + sh + 6), slice(x - 2, x + sw + 6); a = q[..., 3:] / 255; sh_ = cv2.GaussianBlur(a[..., 0], (0, 0), 3)[..., None] * .28; pg[yy, xx] = pg[yy, xx] * (1 - sh_) * (1 - a) + q[..., :3] * a
        e = np.full((H, W), 255, "f4"); return np.dstack([pg, e])
    save("page_full", page(50), SRC); save("page_empty", page(0, 5), SRC); save("page_some", page(17, 9), SRC)
def pr(n, f, box, long=1500, b=.035, gray=True):
    if not want(n): return
    im = crop(f, box, long).astype("f4"); im = cv2.cvtColor(cv2.cvtColor(im.astype("u1"), cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR).astype("f4") if gray else im
    if max(im.shape[:2]) < 900: im = cv2.resize(im, None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC)
    m = int(b * max(im.shape[:2])); H, W = im.shape[0] + 2 * m, im.shape[1] + 2 * m; o = np.ones((H, W, 3), "f4") * np.array([214, 230, 238], "f4") * (1 + .01 * noise(H, W, 1.2, 7)[..., None]); o[m:-m, m:-m] = im; save(n, o, [f])
pr("pr_showroom", "loc_2018744320.tif", (.022, .032, .978, .968)); pr("pr_showroom2", "loc_2018744321.tif", (.03, .032, .975, .965)); pr("pr_shipping", "loc_2018744331.tif", (.022, .03, .965, .965)); pr("pr_office", "loc_2018744329.tif", (.022, .03, .972, .965))
pr("pr_fed", "flickr_8496308352.jpg", (.01, .01, .99, .99)); pr("pr_checkout", "loc_2018725055.tif", (.035, .03, .95, .965)); pr("pr_aisle52", "loc_2018725047.tif", (.03, .035, .965, .96))
pr("pr_store42", "loc_2017877914.tif", (.035, .055, .965, .955), gray=False); pr("pr_store39", "loc_2017877966.jpg", (.05, .10, .80, .60), gray=False); pr("pr_gas", "nara_548174.jpg", (.02, .015, .98, .985), 1800, gray=False)
def bg(n, f, box, long=2300, fill=None):
    if not want(n): return
    im = crop(f, box, long); im = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    if fill:
        h, w = im.shape[:2]; m = np.zeros((h, w), "u1")
        for q in fill: cv2.fillPoly(m, [(np.array(q) * (w, h)).astype("i4")], 255)
        k = 240 / max(h, w); s = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); ms = (cv2.resize(m, (s.shape[1], s.shape[0]), interpolation=cv2.INTER_AREA) > 8).astype("u1"); ms = cv2.dilate(ms, np.ones((5, 5), "u1")); s = cv2.inpaint(s, ms, 7, cv2.INPAINT_TELEA); s = cv2.GaussianBlur(cv2.resize(s, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 14)
        a = cv2.GaussianBlur(cv2.dilate(m, np.ones((25, 25), "u1")).astype("f4") / 255, (0, 0), 12)[..., None]; im = im * (1 - a) + s * a
    save(n, im, [f], 86)
bg("bg_soup", "loc_2017657528.tif", (.03, .022, .972, .982)); bg("bg_cans", "loc_2017657526.tif", (.27, .03, .985, .955)); bg("bg_cans_full", "loc_2017657526.tif", (.015, .025, .985, .955), 2600, [[(0, .16), (.1, .1), (.3, .1), (.33, .5), (.27, 1), (0, 1)]])
bg("bg_frozen", "loc_2017657527.tif", (.02, .03, .98, .965), 2600); bg("bg_busy", "loc_2023630508.tif", (.015, .02, .985, .97), 2700); bg("bg_blond", "loc_2017657570.tif", (.02, .045, .975, .95), 2600, [[(.42, .24), (.58, .2), (.66, .4), (.76, .55), (.74, 1), (.22, 1), (.24, .68), (.44, .55)]])
bg("bg_till", "loc_2016647326.tif", (.025, .025, .965, .97), 2300, [[(0, .2), (.12, .16), (.38, .16), (.5, .24), (.47, .4), (.6, .62), (.62, 1), (0, 1)], [(.54, .2), (.72, .18), (.82, .26), (.86, .42), (.9, .62), (.9, .85), (.5, .85), (.5, .5)]])
bg("bg_gifts", "loc_2016647325.tif", (.04, .03, .975, .975), 2300, [[(0, .42), (.12, .39), (.28, .42), (.4, .62), (.4, 1), (0, 1)], [(.62, .55), (.82, .38), (1, .33), (1, 1), (.6, 1)]])
bg("counter", "loc_2016647325.tif", (.04, .03, .975, .975), 2300); bg("pennies", "flickr_28186903580.jpg", (.02, .25, .8, .98)); bg("bg_checkout74", "loc_2018654079.tif", (.02, .04, .98, .96), 2600)
def doc(n, f, box, long=2400):
    if want(n): save(n, crop(f, box, long), [f], 90)
doc("doc_cover", "usda_295_cover.png", (0.0, 0.0, .985, .99)); doc("doc_p19", "usda_295_p19.png", (0, 0, 1, 1)); doc("doc_p20", "usda_295_p20.png", (0, 0, .98, 1)); doc("doc_p27", "usda_295_p27.png", (0, 0, 1, 1)); doc("doc_summary", "usda_295_summary.png", (0, 0, 1, 1)); doc("doc_mark", "loc_2024653631.tif", (.028, .012, .975, .988), 2600)
def post(n, polys):
    """Takes something out of a finished cutout: outline in fractions of the cutout."""
    if ONLY and n not in ONLY: return
    a = cv2.imread(f"{C}{n}.webp", cv2.IMREAD_UNCHANGED); h, w = a.shape[:2]; m = np.zeros((h, w), "f4")
    for q in polys: cv2.fillPoly(m, [(np.array(q) * (w, h)).astype("i4")], 1., cv2.LINE_AA)
    a[..., 3] = (a[..., 3] * (1 - cv2.GaussianBlur(m, (0, 0), 1.5))).astype("u1"); cv2.imwrite(f"{C}{n}.webp", a, [cv2.IMWRITE_WEBP_QUALITY, 92]); print(n, "trimmed")
post("clerk", [[(0, .672), (.19, .68), (.232, .75), (.222, .79), (.2, .82), (0, .82)]])                                   # the coffee pot in front of her arm
post("coat", [[(.565, .905), (.70, .885), (.735, .87), (.72, .78), (.88, .77), (.88, 1), (.555, 1)]])                    # the wheel of her cart
def fade(n, src, l=0, r=0, t=0, b=0):
    """The same photograph with soft edges (parts of its width or height), so that two walls can stand next to each other."""
    if ONLY and n not in ONLY: return
    a = cv2.imread(f"{C}{src}.webp", 1); h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype("f4"); m = np.ones((h, w), "f4")
    for d, k in ((x / w, l), (1 - x / w, r), (y / h, t), (1 - y / h, b)):
        if k: q = np.clip(d / k, 0, 1); m *= q * q * (3 - 2 * q)
    save(n, np.dstack([a, m * 255]), rights.ledger(P)[f"cut/{src}.webp"]["from"], 88)
fade("bg_soup_f", "bg_soup", l=.16); fade("counter_f", "counter", t=.12, l=.1, r=.1); fade("bg_busy_f", "bg_busy", l=.12, r=.12, t=.07, b=.07); fade("bg_frozen_f", "bg_frozen", l=.1, r=.1, t=.07, b=.07); fade("bg_blond_f", "bg_blond", l=.1, r=.1)
fade("bg_gifts_f", "bg_gifts", l=.14, r=.1)
def tile(n, src, box):
    if not ONLY or n in ONLY: a = cv2.imread(f"{C}{src}.webp", 1); h, w = a.shape[:2]; save(n, a[int(box[1] * h):int(box[3] * h), int(box[0] * w):int(box[2] * w)], rights.ledger(P)[f"cut/{src}.webp"]["from"], 88)
tile("pennies_col", "pennies", (.30, .28, .56, .93))
if not ONLY or "bg_aisle_f" in ONLY:
    a = cv2.imread(f"{C}pr_aisle52.webp", 1); h, w = a.shape[:2]; m = round(.05 * w); a = a[m:h - m, m:w - m]; h, w = a.shape[:2]; q = np.clip(np.arange(w) / (.14 * w), 0, 1); q = np.minimum(q, q[::-1]); save("bg_aisle_f", np.dstack([a, np.repeat((q * q * (3 - 2 * q) * 255)[None], h, 0)]), rights.ledger(P)["cut/pr_aisle52.webp"]["from"], 90)
pr("pr_sm1", "loc_2017657527.tif", (.38, .05, .86, .93), 900); pr("pr_sm2", "loc_2023630508.tif", (.50, .04, .97, .90), 900)
if not ONLY or "wallet_clean" in ONLY:
    # the wallet without the foreign banknote and the maker's name, which have nothing to do with the story (retouch of a real photograph)
    a = cv2.imread(f"{C}wallet.webp", cv2.IMREAD_UNCHANGED); h, w = a.shape[:2]; m = np.zeros((h, w), "u1")
    cv2.fillPoly(m, [np.int32([(.17 * w, .37 * h), (.46 * w, .10 * h), (.515 * w, .185 * h), (.470 * w, .262 * h), (.302 * w, .458 * h), (.282 * w, .50 * h)])], 255); al = a[..., 3].astype("f4") * (1 - cv2.GaussianBlur(m, (0, 0), 1.2) / 255.)
    t = np.zeros((h, w), "f4"); cv2.fillPoly(t, [np.int32([(.585 * w, .79 * h), (.77 * w, .625 * h), (.815 * w, .675 * h), (.64 * w, .83 * h)])], 1.); t = cv2.GaussianBlur(t, (0, 0), 3)[..., None]
    M = np.float32([[1, 0, .02 * w], [0, 1, .19 * h]]); src = cv2.warpAffine(a[..., :3], M, (w, h)).astype("f4"); src *= .86; b = a[..., :3].astype("f4") * (1 - t) + src * t; q = np.dstack([b, al]); n = int(math.hypot(w, h)) + 4; R_ = cv2.getRotationMatrix2D((w / 2, h / 2), 45, 1.6); R_[:, 2] += (n * .8 - w / 2, n * .8 - h / 2); q[..., :3] *= q[..., 3:] / 255; q = cv2.warpAffine(q, R_, (int(n * 1.6),) * 2, flags=cv2.INTER_CUBIC); q[..., :3] /= np.maximum(q[..., 3:], 1) / 255
    k = q.shape[0] / 821; X0, X1, Y0, Y1 = (round(v * k) for v in (309, 682, 160, 588)); f = np.zeros(q.shape[:2], "f4"); cv2.rectangle(f, (round(300 * k), round(249 * k)), (round(372 * k), round(345 * k)), 1., -1); f = cv2.GaussianBlur(f, (0, 0), 4 * k)[..., None]; q = q * (1 - f) + np.roll(q, -round(84 * k), 1) * f      # the corner that the banknote had covered, from the leather next to it
    q = q[Y0:Y1, X0:X1]; g = np.clip((np.arange(q.shape[1]) - 2) / 3, 0, 1); q[..., 3] *= g; save("wallet_clean", q, rights.ledger(P)["cut/wallet.webp"]["from"], 94)
fade("bg_checkout74_f", "bg_checkout74", l=.12, r=.12, t=.1, b=.1)
if not ONLY or "cashier_soft" in ONLY:
    # her arm ends where the photograph was cropped: a soft end instead of a straight cut
    a = cv2.imread(f"{C}cashier.webp", cv2.IMREAD_UNCHANGED); q = np.clip(np.arange(a.shape[1]) / (.13 * a.shape[1]), 0, 1); a[..., 3] = (a[..., 3] * (q * q * (3 - 2 * q))[None]).astype("u1"); save("cashier_soft", a, rights.ledger(P)["cut/cashier.webp"]["from"], 92)
def shape(n, src, left, right=0):
    """Where the photograph itself ended in a straight line, the outline follows the body instead: left border as (y, x) in parts of the cutout; right: soft end."""
    if ONLY and n not in ONLY: return
    a = cv2.imread(f"{C}{src}.webp", cv2.IMREAD_UNCHANGED); h, w = a.shape[:2]; Y, X = np.array(left).T; b = np.interp(np.arange(h) / h, Y, X) * w; k = int(h * .02) * 2 + 1; b = cv2.GaussianBlur(np.pad(b, k, mode="edge")[:, None].astype("f4"), (1, k), 0)[k:-k]
    m = np.clip((np.arange(w)[None] - b) / 2.5, 0, 1)
    if right: q = np.clip((w - np.arange(w)) / (right * w), 0, 1); m = m * (q * q * (3 - 2 * q))[None]
    a[..., 3] = (a[..., 3] * m).astype("u1"); save(n, a, rights.ledger(P)[f"cut/{src}.webp"]["from"], 92)
E_ = [(.2 - .2 * math.cos(q), .36 - .355 * math.sin(q)) for q in np.linspace(0, math.pi * .80, 14)]
shape("cust_left_s", "cust_left", E_ + [(.41, .12), (.47, .12), (.505, .09), (.54, .05), (.58, .02), (.64, .004), (.72, .0), (.82, .012), (.92, .035), (1, .05)])
shape("shopper_s", "shopper", [(0, 0), (.35, 0), (.40, .008), (.46, .002), (.54, .006), (.64, .022), (.74, .04), (.83, .05), (.90, .035), (1, .012)], right=.05)
