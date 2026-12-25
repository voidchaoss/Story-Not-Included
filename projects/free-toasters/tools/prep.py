"""Working copies of the pictures: crops of the scans (borders and archive numbers removed) for assets/set, and the toaster in layers.
Run: python -I tools/prep.py [names]. Each result is noted in assets/pictures.json by tools/origins.py."""
import cv2, numpy as np, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R, S, C = P + "/assets/raw/", P + "/assets/set/", P + "/assets/cut/"
SETS = {  # name: (file, left, top, right, bottom, width in px)
 "hear72": ("loc_2020631033.tif", .02, .025, .975, .965, 3000), "senate": ("loc_2025164447.tif", .02, .025, .975, .965, 2800), "senate2": ("loc_2025164446.tif", .02, .025, .975, .965, 2800),
 "teller": ("loc_ca1295_11.tif", .045, .04, .97, .98, 2200), "marble": ("loc_ca1295_11.tif", .26, .535, .76, .70, 1900), "teller95": ("loc_2016811485.tif", .08, .03, .94, .9, 2600),
 "crowd33": ("loc_2002709319.tif", .05, .05, .945, .93, 3000), "vault": ("loc_ca1295_18.tif", .04, .045, .975, .985, 2000), "fedvault": ("loc_mt0187_8.tif", .02, .02, .97, .955, 2400),
 "dome": ("loc_ca1295_13.tif", .02, .03, .98, .955, 2800), "hall": ("loc_ca1295_10.tif", .1, .045, .96, .965, 2800), "chicago": ("loc_2017702562.tif", .03, .04, .9, .965, 2800),
 "aisle76": ("loc_2024630174.tif", .035, .045, .965, .955, 3000), "check80": ("loc_2026162830.tif", .03, .04, .965, .95, 2800), "byob74": ("loc_2018654079.tif", .02, .05, .97, .95, 2800),
 "super57": ("loc_2017657528.tif", .03, .03, .96, .97, 2000), "tv81": ("loc_2026160324.tif", .03, .05, .965, .945, 2800), "seniors": ("loc_2026162962.tif", .04, .035, .955, .965, 2200),
 "kitchen": ("loc_2020741789.tif", 0, 0, 1, 1, 2800), "phone": ("loc_2020741847.tif", 0, 0, 1, .975, 2600), "peoples": ("loc_91480754.tif", .06, .055, .945, .945, 2600), "tellers2": ("loc_ca0847_9.tif", .02, .035, .96, .95, 2800),
 "boston5": ("flickr_15705195044.jpg", 0, 0, 1, 1, 1024), "fedland": ("flickr_27180474167.jpg", 0, 0, 1, 1, 1024), "stereo27": ("loc_2017659379.tif", .015, .04, .985, .93, 2400), "wall27": ("loc_2017659379.tif", .1, .115, .47, .82, 2100),
 "springfield": ("loc_2018733232.tif", .02, .02, .98, .98, 537), "seamen": ("loc_2018728088.tif", .02, .02, .98, .98, 531), "outlet": ("flickr_7061968891.jpg", 0, 0, 1, 1, 1024), "pennies": ("flickr_60952153.jpg", 0, 0, 1, 1, 1024),
}
def sets(names):
    for n, (f, l, t, r, b, w) in SETS.items():
        if names and n not in names or os.path.exists(S + n + ".jpg") and not names: continue
        im = cv2.imread(R + f, 1); H, W = im.shape[:2]; im = im[int(t * H):int(b * H), int(l * W):int(r * W)]; k = min(1, w / im.shape[1]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); cv2.imwrite(S + n + ".jpg", im, [1, 93]); print(n, im.shape[1], im.shape[0], flush=True)
def toaster():
    """The 1970s toaster twice as large, plus two copies that hide a slice behind the edges of the slots."""
    a = cv2.imread(C + "toA0.webp", -1).astype("f4"); a = cv2.resize(a, None, fx=2, fy=2, interpolation=cv2.INTER_LANCZOS4).clip(0, 255); c = a[..., :3]; c = c + .55 * (c - cv2.GaussianBlur(c, (0, 0), 1.6)); a[..., :3] = c.clip(0, 255)
    h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype("f4") / 2; cv2.imwrite(C + "toA.webp", a.astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 94])
    for n, x0, y0, k in (("toA_mid", 215, 31.5, .352), ("toA_front", 142, 41.5, .374)):
        m = np.clip((y - (y0 + (x - x0) * k)) * 1.6 + .5, 0, 1); b = a.copy(); b[..., 3] *= m; cv2.imwrite(C + n + ".webp", b.astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 94])
    print("toaster layers", w, h)
def docs():
    """The original printed pages: same ink, on warm paper. Crops leave out the note of the scanning library."""
    for n, f, box, col, w in (("doc_act", "doc_act33.png", (.03, .175, .97, .93), (238, 226, 200), 1600), ("doc_frb", "doc_frb33.png", (.045, .035, .985, .895), (236, 224, 198), 2000), ("doc_memo", "doc_memo70.png", (.02, .05, .985, .985), (240, 233, 214), 1900)):
        g = cv2.imread(R + f, 0).astype("f4") / 255; H, W = g.shape; l, t, r, b = box; g = g[int(t * H):int(b * H), int(l * W):int(r * W)]; k = w / g.shape[1]; g = cv2.GaussianBlur(cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), (0, 0), .7).clip(0, 1); h = g.shape[0]
        q = np.random.default_rng(3); z = lambda s: (lambda v: v / v.std())(cv2.GaussianBlur(q.standard_normal((h // 2, w // 2)).astype("f4"), (0, 0), s)); p = cv2.resize(z(.8) * .010 + z(18) * .014 + z(90) * .02, (w, h)); y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; p = 1 + p - .10 * np.maximum(abs(x), abs(y)) ** 6
        c = np.array(col[::-1], "f4") * p[..., None] * g[..., None] + np.array((38, 30, 26), "f4") * (1 - g[..., None]); cv2.imwrite(S + n + ".jpg", c.clip(0, 255).astype("u1"), [1, 93]); print(n, w, h)
def bank():
    """Farmers National Bank without the sign of the present tenant."""
    a = cv2.imread(C + "bankB.webp", -1); h, w = a.shape[:2]; f = lambda x, y: (int((x - .04) / .895 * w), int((y - .134) / .773 * h)); (x0, y0), (x1, y1) = f(.385, .515), f(.545, .645); m = np.zeros((h, w), "f4"); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]; d = int(.283 * w); q = np.roll(a[..., :3], (int(.012 * h), -d), (0, 1)).astype("f4") * .72; c = a[..., :3] * (1 - m) + q * m; a[..., :3] = c; cv2.imwrite(C + "bankB2.webp", a, [cv2.IMWRITE_WEBP_QUALITY, 92]); print("bankB2", w, h)
def slices():
    """Slices that stand in the slot: seen from the same side as the toaster, so squeezed and slanted like its long edge (.36)."""
    def slab(src, out, w, h, slope=.36, turn=0, shade=1.):
        a = cv2.imread(C + src + ".webp", -1); a = np.rot90(a, turn) if turn else a; a = cv2.copyMakeBorder(a, 6, 6, 6, 6, cv2.BORDER_CONSTANT); H, W = a.shape[:2]; a = a.astype("f4"); a[..., :3] *= a[..., 3:] / 255; d = int(w * slope); M = cv2.getAffineTransform(np.float32([[0, 0], [W, 0], [0, H]]), np.float32([[4, 4], [w - 4, d + 4], [4, h]])); b = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), max(.1, .35 * W / w)), M, (w, h + d + 8), flags=cv2.INTER_AREA); b[..., :3] = np.where(b[..., 3:] > 4, b[..., :3] * 255 / np.maximum(b[..., 3:], 1), 0) * shade; cv2.imwrite(C + out + ".webp", b.clip(0, 255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 94]); print(out, b.shape)
    slab("toast0", "toastS", 490, 380, turn=1); slab("bill", "billS", 470, 300)
def plug(): a = cv2.imread(C + "plug.webp", -1); a = cv2.resize(a, None, fx=3, fy=3, interpolation=cv2.INTER_LANCZOS4); a[..., 3] = np.clip((cv2.GaussianBlur(a[..., 3], (0, 0), 3).astype("f4") - 90) * 1.9, 0, 255); cv2.imwrite(C + "plug3.webp", a, [cv2.IMWRITE_WEBP_QUALITY, 94]); print("plug3", a.shape)
if __name__ == "__main__":
    a = sys.argv[1:]; globals()[a[0]]() if a and a[0] in ("toaster", "docs", "bank", "slices", "plug") else sets(a)
