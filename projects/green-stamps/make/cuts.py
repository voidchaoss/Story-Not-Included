"""Everything that is cropped, flattened or laid together by hand from the downloaded photographs and scans (assets/raw).
Whole objects are cut with the skill's cutout.py. Every file made here gets its origin written into assets/pictures.json."""
import cv2, os, sys, numpy as np
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW, CUT = H + "/assets/raw/", H + "/assets/cut/"
sys.path.insert(0, H + "/../../.claude/skills/video-production-workflow/scripts"); import rights
ONLY = sys.argv[1:]
def want(*n): return not ONLY or any(o in n for o in ONLY)
def rd(f): i = cv2.imread(RAW + f, cv2.IMREAD_COLOR); assert i is not None, f; return i.astype("f4")/255
def save(n, a, src, q=92, kind="photo"):
    cv2.imwrite(f"{CUT}{n}.webp", np.clip(a*255, 0, 255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, q]); src = [src] if isinstance(src, str) else src
    rights.record(H, f"cut/{n}.webp", kind=kind, **{"from": src}); print(n, a.shape[1], "x", a.shape[0])
def rs(a, w=None, h=None, k=None): k = k or (w/a.shape[1] if w else h/a.shape[0]); return cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
lum = lambda a: a[..., :3] @ np.array([.114, .587, .299], "f4")
hexb = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (5, 3, 1)], "f4")
def duo(l, dark, light, lo=0., hi=1., g=1.): u = np.clip((l - lo)/(hi - lo), 0, 1)[..., None]**g; return hexb(dark)*(1 - u) + hexb(light)*u
def smooth(m, s): return cv2.GaussianBlur(m, (0, 0), s)
def flat(a, s=90): l = lum(a); return l/np.maximum(smooth(l, s), .02)                                     # takes the uneven light out, keeps the texture
def biggest(m): n, L, S, _ = cv2.connectedComponentsWithStats(m.astype("u1")); return L == 1 + S[1:, 4].argmax()
def fill(m): c, _ = cv2.findContours(m.astype("u1"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = np.zeros(m.shape, "u1"); cv2.drawContours(q, c, -1, 1, -1); return q
def rgba(c, m): ys, xs = np.where(m > .02); return np.dstack([c, m])[ys.min():ys.max()+1, xs.min():xs.max()+1]
def quad(a, P, w, h): return cv2.warpPerspective(a, cv2.getPerspectiveTransform(np.float32(P), np.float32([(0, 0), (w, 0), (w, h), (0, h)])), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def torn(a, r, seed=1, amp=5, rim=9, light="#f6efe0"):                                                       # a piece torn from a page: rough edge with a lighter rim
    a = cv2.copyMakeBorder(a, r, r, r, r, cv2.BORDER_CONSTANT, value=[float(v) for v in np.percentile(a.reshape(-1, 3), 80, 0)]) if r else a
    h, w = a.shape[:2]; g = np.random.default_rng(seed); yy, xx = np.mgrid[:h, :w].astype("f4"); d = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy))
    n = sum(cv2.resize(g.standard_normal((max(2, h//s), max(2, w//s))).astype("f4"), (w, h), interpolation=cv2.INTER_CUBIC)*k for s, k in ((60, 1.), (18, .55), (6, .35))); m = np.clip(d - 6 - amp*(1 + n*.6), 0, 1.2)/1.2
    e = np.clip((d - 6 - amp*(1 + n*.6) - rim*(1 + .5*n))/3, 0, 1)[..., None]; return np.dstack([a*e + hexb(light)*(1 - e), m])

# ---------- the stamps: one photograph of real S&H Green Stamps ----------
STP = "commons_42354679.jpg"
def cutstamp(P, k=1.5, teeth=(5, 5)):                                                # P: corners of one stamp in the photograph; top and bottom follow the perforation
    P = np.float32(P); w, h = int(np.linalg.norm(P[1] - P[0])), int(np.linalg.norm(P[3] - P[0])); a = (np.clip(rd(STP), 0, 1)*255).astype("u1"); a = cv2.fastNlMeansDenoisingColored(a, None, 5, 9, 5, 15).astype("f4")/255 if not hasattr(cutstamp, "a") else cutstamp.a; cutstamp.a = a
    W, H_ = int(w*k), int(h*k); q = quad(a, P, W, H_); m = np.ones((H_, W), "f4"); yy, xx = np.mgrid[:H_, :W].astype("f4"); g = np.random.default_rng(W)
    for n, y in ((teeth[0], 0), (teeth[1], H_)):
        for i in range(n + 1): m = np.minimum(m, np.clip(np.hypot(xx - W*i/n - g.normal(0, 1), yy - y) - W/n*.24, 0, 1))
    m = np.minimum(m, np.clip(np.minimum(xx, W - 1 - xx)/1.5, 0, 1)); q = np.clip((q*np.array([1.0, 1.05, .98], "f4") - .5)*1.05 + .54, 0, 1); return np.dstack([q, m])
if want("stamps"):
    for n, b, th in (("st_green", [(939, 886), (1151, 886), (1151, 1208), (939, 1208)], (4, 4)), ("st_green2", [(1229, 906), (1436, 912), (1432, 1232), (1222, 1232)], (4, 4)), ("st_ten", [(430, 536), (858, 536), (852, 860), (424, 860)], (6, 6)), ("st_fifty", [(914, 476), (1452, 468), (1462, 804), (916, 816)], (7, 7)), ("st_tens", [(436, 212), (862, 212), (850, 1180), (428, 1180)], (6, 6))): save(n, cutstamp(b, 1.5, th), STP)

# ---------- the stamp book: pages of a real book of 1959, filled with the photographed S&H stamps ----------
PG = "commons_194777784.jpg"
if want("book"):
    a = rd(PG); a = a[36:2975, 26:1890]; a = np.clip(a*np.array([1.16, 1.10, 1.05], "f4"), 0, 1); h, w = a.shape[:2]; print("page", w, h); m = np.ones((h, w), "f4"); save("bk_blank", np.dstack([a, m]), PG); f = a.copy(); g = np.random.default_rng(4); S = [cv2.imread(f"{CUT}{n}.webp", -1).astype("f4")/255 for n in ("st_green", "st_green2")]
    for pg, (X0, Y0, X1, Y1) in enumerate(((118, 128, 1812, 1408), (118, 1572, 1812, 2838))):
        cw, ch = (X1 - X0)/10, (Y1 - Y0)/5
        for r in range(5):
            for c in range(10):
                s = rs(S[int(g.integers(2))], h=ch*1.015); an = g.normal(0, 1.1); hh, ww = s.shape[:2]; M = cv2.getRotationMatrix2D((ww/2, hh/2), an, 1); s = cv2.warpAffine(s, M, (ww, hh)); x, y = int(X0 + (c + .5)*cw - ww/2 + g.normal(0, 2)), int(Y0 + (r + .5)*ch - hh/2 + g.normal(0, 2))
                A = s[..., 3:]; sh = smooth(np.pad(s[..., 3], 12), 5)[..., None]*.35; y0, x0 = y - 9, x - 14; H_, W_ = sh.shape[:2]; f[y0:y0+H_, x0:x0+W_] *= 1 - sh[:f[y0:y0+H_].shape[0], :f[:, x0:x0+W_].shape[1]]
                b = (g.normal(.93, .035)); f[y:y+hh, x:x+ww] = f[y:y+hh, x:x+ww]*(1 - A) + s[..., :3]*b*A
    save("bk_full", np.dstack([f, m]), [PG, STP]); o = a.copy(); s = rs(S[0], h=(1408 - 128)/5*1.015); hh, ww = s.shape[:2]; o[128:128+hh, 122:122+ww] = o[128:128+hh, 122:122+ww]*(1 - s[..., 3:]) + s[..., :3]*.93*s[..., 3:]; save("bk_one", np.dstack([o, m]), [PG, STP])
if want("tv"):                                                                          # a real Top Value page with its red stamps, and the cover
    a = rd("commons_194777764.jpg"); save("tv_page", np.dstack([a[36:2950, 26:1890], np.ones((2914, 1864), "f4")]), "commons_194777764.jpg"); a = rd("commons_194777667.jpg"); q = np.ones(a.shape[:2], "f4"); save("tv_cover", np.dstack([a[30:2372, 40:1880], q[30:2372, 40:1880]]), "commons_194777667.jpg")

# ---------- money ----------
if want("money"):
    a = rd("commons_136346101.jpg"); save("pp_dollar", np.dstack([a, np.ones(a.shape[:2], "f4")])[4:-4, 4:-4], "commons_136346101.jpg")
    a = rd("flickr_31448889748.jpg"); x, y, r = 0, 0, 0; g = (np.clip(smooth(lum(a), 2), 0, 1)*255).astype("u1"); c = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, 1.2, 300, param1=120, param2=40, minRadius=110, maxRadius=200); x, y, r = c[0, 0]; print("penny", x, y, r); R = int(r) - 2; q = a[int(y)-R:int(y)+R, int(x)-R:int(x)+R]; yy, xx = np.mgrid[-1:1:1j*2*R, -1:1:1j*2*R]; m = np.clip((1 - np.hypot(xx, yy))*R, 0, 1).astype("f4"); save("p_coin1", rs(np.dstack([q, m]), w=520), "flickr_31448889748.jpg")

# ---------- surfaces: photographs of old paper, wood and asphalt, evened out ----------
PAP, BRN, ASP, WOD, SKY = "smithsonian_ld1-1643399887910-1643399894037-1.jpg", "flickr_16843216509.jpg", "flickr_20335486129.jpg", "flickr_33284042395.jpg", "flickr_27583008076.jpg"
if want("surfaces"):
    a = rd(PAP); q = np.rot90(a[900:3300, 900:4600]).copy(); q = rs(q, w=1600)[:2400]; f = flat(q, 160); f = np.clip(f, .8, 1.12)
    def light(h, w, cx=.4, cy=.28, k=.30): yy, xx = np.mgrid[0:1:1j*h, 0:1:1j*w]; return (1 - k*np.clip(np.hypot((xx - cx)*.8, yy - cy), 0, 1.2)).astype("f4")
    G = light(*f.shape)
    for n, c, k in (("ex_cream", "#efe6d2", 1.), ("ex_ledger", "#efe7d6", .7), ("ex_cool", "#d9d8d0", 1.), ("ex_kraft", "#c9a877", 1.)): b = f if n != "ex_kraft" else f*np.clip(flat(rs(rd(BRN), w=1600)[:f.shape[0]] if rs(rd(BRN), w=1600).shape[0] >= f.shape[0] else cv2.resize(rd(BRN), (f.shape[1], f.shape[0])), 60), .8, 1.2); save(n, hexb(c)*(b*(1 - (1 - G)*k))[..., None], [PAP, BRN] if n == "ex_kraft" else PAP, 90)
    a = rd(ASP); f = np.clip(flat(a, 60), .4, 1.9); t = np.vstack([np.hstack([f, np.roll(f, 380, 0)]), np.hstack([np.roll(f, 610, 1), np.roll(f, 200, 0)])]); t = t[:2048, 200:1848]
    for n, c, k in (("ex_night", "#12151c", .30), ("ex_dim", "#262a32", .30), ("ex_desk", "#1c1f27", .42), ("ex_road", "#4a4c50", .75), ("ex_ground", "#8c877c", .6)): save(n, hexb(c)*(1 + (t - 1)*k)[..., None], ASP, 90)
    b = rd(WOD)[24:384, 0:680]; f = np.clip(b/np.maximum(smooth(b, 90), .05), .5, 1.5); f = np.vstack([f, f[:, ::-1], np.roll(f, 240, 1)[:, ::-1]*.97, f*1.02]); f = rs(f, w=1600)
    for n, c in (("ex_wood", "#6b4c35"), ("ex_plank", "#7c5a40"), ("ex_counter", "#a88b68")): save(n, hexb(c)*np.clip(f[:2200], 0, 2), WOD, 90)
    a = rd(SKY); h, w = a.shape[:2]; q = rs(a[:, 40:-60], h=1500); save("ex_sky", np.clip(q*np.array([.92, .98, 1.10], "f4") + np.array([.0, .02, .05], "f4"), 0, 1), SKY, 90); l = lum(q); save("ex_dusk", duo(l, "#1d2130", "#c48a63", .35, 1.0, 1.4), SKY, 90)
    p = rd(PAP); st = [p[int(y):int(y) + 9, 700:1600] for y in np.linspace(700, 3000, 20)]; g = np.random.default_rng(2); e = np.vstack([s*(.62 + .38*g.random()) for s in st for _ in (0,)]); e = rs(e, w=900)[:176]; e[:7] *= .55; e[-7:] *= .45; save("ex_bookedge", np.dstack([e, np.ones(e.shape[:2], "f4")]), PAP)

# ---------- pieces of the newspaper pages ----------
A55, B55, C63 = "news_sidney_herald_1955-05-12.jpg", "news_sidney_herald_1955-05-19.jpg", "news_chronicle_star_1963-12-04.jpg"
def ink(a, lo, hi, dark="#1b1916", light="#e9e0cc"): return duo(lum(a), dark, light, lo, hi, .9)
if want("news"):
    a = cv2.imread(RAW + A55); k = a.shape[1]/1500; a = a.astype("f4")/255; B = lambda x0, y0, x1, y1: a[int(y0*k):int(y1*k), int(x0*k):int(x1*k)]
    for i, (n, b) in enumerate((("babyfood", (1156, 392, 1384, 504)), ("jell", (1158, 512, 1384, 652)), ("sugar", (1158, 658, 1386, 776)), ("catsup", (1160, 782, 1388, 902)), ("milk", (1162, 908, 1390, 1046)), ("oats", (1164, 1054, 1390, 1174)), ("juice", (1166, 1178, 1392, 1322)), ("salad", (1168, 1326, 1392, 1454)), ("tomato", (1168, 1458, 1394, 1590)), ("sugar2", (1170, 1596, 1394, 1732)), ("flour", (1172, 1740, 1398, 1906)))): save("cl_" + n, torn(rs(ink(B(*b), .30, .80), w=640), 26, i + 3), A55, kind="scan")
    save("ad_head", torn(rs(ink(B(140, 470, 1150, 752), .30, .80), w=1700), 26, 21, 8, 12), A55, kind="scan"); save("ad_who", torn(rs(ink(B(184, 930, 1118, 1152), .30, .80), w=1700), 26, 22, 8, 12), A55, kind="scan"); save("ad_dont", torn(rs(ink(B(180, 764, 1118, 862), .30, .80), w=1700), 26, 23, 8, 12), A55, kind="scan")
    q = B(76, 70, 1432, 1950); save("ad_page", torn(rs(ink(q, .30, .82), w=1500), 0, 24, 4, 5), A55, kind="scan")
    save("ad_always1", torn(rs(ink(B(178, 1172, 968, 1226), .30, .80), w=1700), 26, 25, 7, 10), A55, kind="scan"); save("ad_always2", torn(rs(ink(B(508, 1226, 1118, 1276), .30, .80), w=1320), 26, 26, 7, 10), A55, kind="scan")
    c = cv2.imread(RAW + C63).astype("f4")/255; k = c.shape[1]/1500; D = lambda x0, y0, x1, y1: c[int(y0*k):int(y1*k), int(x0*k):int(x1*k)]
    save("nat_page", torn(rs(ink(D(20, 96, 1480, 2180), .25, .82), w=1500), 26, 31, 4, 5), C63, kind="scan"); save("nat_head", torn(rs(ink(D(652, 134, 1424, 330), .25, .82), w=1500), 26, 32, 8, 12), C63, kind="scan")
    for i, (n, b) in enumerate((("chops", (104, 500, 650, 750)), ("orange", (100, 826, 668, 1006)), ("coffee", (100, 1320, 292, 1446)), ("coupon1", (1098, 336, 1418, 442)), ("coupon2", (1098, 1456, 1412, 1562)), ("catsup2", (80, 1876, 416, 1972)), ("coupon3", (416, 1980, 732, 2126)), ("shield", (664, 140, 760, 250)))): save("cl_" + n, torn(rs(ink(D(*b), .25, .82), w=300 if n == "shield" else 760), 26, i + 41), C63, kind="scan")

# ---------- the electronic shelf label, the fires, the court, full-frame film stills ----------
if want("eshelf"): a = rd("flickr_56702909.jpg"); save("esl_photo", a, "flickr_56702909.jpg")
if want("fires"):
    for n, f, b in (("fr1", "flickr_35378472712.jpg", None), ("fr2", "flickr_8737405536.jpg", None), ("fr3", "flickr_37173138780.jpg", None), ("fr4", "flickr_18627185924.jpg", None), ("fr5", "flickr_35346211383.jpg", None)): a = rd(f); save(n, a, f)
if want("stills"):
    for n, f in (("ph_bags", "486"), ("ph_line", "600"), ("ph_carts", "603"), ("ph_till", "652"), ("ph_produce", "813"), ("ph_home", "473")): save(n, rd(f"film_suburbs_1957_{f}.png"), f"film_suburbs_1957_{f}.png")
    a = rd("loc_2017657574.tif"); h, w = a.shape[:2]; save("ph_register", rs(a[int(.03*h):int(.97*h), int(.05*w):int(.94*w)], w=1700), "loc_2017657574.tif")

# ---------- things traced by hand in the archive photographs ----------
RED65, CHK42, CHK65, STO46, SHE57 = "loc_2016647325.tif", "loc_2017825621.tif", "loc_2016647326.tif", "commons_17047064.jpg", "loc_2017657529.tif"
def trace(f, P, w=None, rnd=2.5, soft=1.1, gam=1., lo=0., hi=1., erode=1):                 # P: outline in the pixels of the photograph
    a = rd(f); P = np.float32(P); x0, y0 = np.floor(P.min(0)).astype(int) - 6; x1, y1 = np.ceil(P.max(0)).astype(int) + 6; x0, y0 = max(x0, 0), max(y0, 0); q = a[y0:y1, x0:x1]; k = 4; m = np.zeros((q.shape[0]*k, q.shape[1]*k), "u1"); cv2.fillPoly(m, [np.int32((P - (x0, y0))*k)], 255)
    m = smooth(m.astype("f4")/255, rnd*k); m = np.clip((m - .5)*6 + .5, 0, 1); m = cv2.resize(m, (q.shape[1], q.shape[0]), interpolation=cv2.INTER_AREA); m = smooth(cv2.erode(m, np.ones((1 + 2*erode,)*2)), soft); q = np.clip((q - lo)/(hi - lo), 0, 1)**gam; r = rgba(q, m); return rs(r, w=w) if w else r
def can(x0, x1, y0, y1, e=18, s=0):                                                  # outline of a can: straight sides, rounded rims (e: height of the rim's curve, s: how much the right side stands higher)
    t = np.linspace(0, np.pi, 17); cx, rx = (x0 + x1)/2, (x1 - x0)/2; return [(cx - rx*np.cos(u), y0 - e*np.sin(u) - s*(1 - np.cos(u))/2) for u in t] + [(cx + rx*np.cos(u), y1 + e*np.sin(u) - s*(1 + np.cos(u))/2) for u in t]
if want("pot"):
    V = [(280, 467), (320, 466), (340, 478), (352, 460), (392, 438), (444, 428), (443, 408), (470, 395), (520, 390), (572, 395), (592, 406), (594, 440), (640, 446), (678, 470), (696, 512), (698, 560), (690, 574), (706, 584), (708, 594), (694, 604), (688, 660), (682, 725), (666, 790), (664, 900), (660, 965), (636, 1003), (590, 1028), (512, 1038), (430, 1030), (372, 1003), (338, 965), (334, 900), (336, 760), (340, 640), (343, 572), (334, 548), (331, 534), (300, 536), (280, 538)]
    save("p_pot", trace(RED65, [(x + 1350, y + 2300) for x, y in V], 760, 5.0, 1.2, .92, .06, .97), RED65)
if want("goods"):
    G_ = dict(lo=.10, hi=.93, gam=1.25)
    for n, o in (("g_juice", can(1853, 2264, 3303, 4000, 14, 6)), ("g_orange", can(3456, 3794, 3312, 3868, 14, 0)), ("g_two", can(2408, 2720, 3500, 3992, 12, 2)), ("g_nut", can(2886, 3154, 3534, 3936, 12, 2)), ("g_tom", can(3156, 3474, 3502, 3910, 12, 4)), ("g_catsup", [(2752, 3092), (2850, 3092), (2854, 3180), (2853, 3300), (2872, 3400), (2884, 3482), (2876, 3520), (2858, 3945), (2790, 3955), (2726, 3948), (2726, 3496), (2708, 3486), (2722, 3400), (2744, 3300), (2746, 3180)])): save(n, trace(CHK42, o, 520, 2, 1.0, **G_), CHK42)
    a = rd(SHE57); q = quad(a, [(1678, 2524), (2058, 2436), (2048, 3236), (1668, 3352)], 560, 830); save("g_box", np.dstack([np.clip((q - .08)/.86, 0, 1), np.ones(q.shape[:2], "f4")]), SHE57); q = quad(a, [(584, 2652), (1172, 2560), (1164, 3560), (572, 3588)], 640, 940); save("g_box2", np.dstack([np.clip((q - .08)/.86, 0, 1), np.ones(q.shape[:2], "f4")]), SHE57)
    save("g_deal", trace(CHK65, [(2860, 4680), (2960, 4620), (3110, 4610), (3180, 4690), (3230, 4820), (3262, 4900), (3240, 5030), (3215, 5290), (2850, 5290), (2845, 5000), (2800, 4990), (2700, 4830), (2760, 4720)], 620, 4, 1.4, .95, .05, .92), CHK65)
    a = rd("loc_2017825612.tif"); save("p_crate", trace("loc_2017825612.tif", [(306, 4072), (560, 4052), (578, 3782), (680, 3692), (860, 3680), (1010, 3692), (1040, 3660), (1180, 3672), (1360, 3646), (1386, 3700), (1392, 4822), (306, 4822)], 1000, 2.5, 1.2, 1.1, .08, .85), "loc_2017825612.tif")
if want("wall"):                                                                      # the shelf wall of 1946, straightened: three bays with five rails each
    a = rd(STO46); q = quad(a, [(58, 262), (936, 468), (936, 934), (58, 1196)], 2150, 1500); q = np.clip((q - .05)/.88, 0, 1)**1.12; save("wall46", np.dstack([q, np.ones(q.shape[:2], "f4")]), STO46)
if want("receipt"):
    a = rd("commons_15209837.jpg"); q = a[27:1000, 22:470]; h, w = q.shape[:2]; l = lum(q); q = duo(np.clip(l/np.percentile(l, 80), 0, 1.02), "#20222a", "#f3ecdd", .42, .98, 1.15); m = np.ones((h, w), "f4"); m[:6] = np.clip((np.arange(w) % 9)[None]/5. - (5 - np.arange(6))[:, None]*.22 + .3, 0, 1); q = rs(np.dstack([q, m]), w=900); save("pp_receipt", q, "commons_15209837.jpg")
if want("till"):                                                                    # a modern smiley sticker and an office label on the museum's till are retouched away
    a = cv2.imread(CUT + "r_till.webp", -1); c = a[..., :3].astype("f4")/255; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; m = smooth((np.hypot(xx - 875, yy - 968) < 134).astype("f4"), 3)[..., None]
    L_, R_ = c[820:1100, 640:730].mean(1, keepdims=True), c[820:1100, 1020:1110].mean(1, keepdims=True); w = np.clip((np.arange(740, 1010) - 740)/270, 0, 1)[None, :, None]; p = L_*(1 - w) + R_*w; g = np.random.default_rng(3); p = p + smooth(g.normal(0, 1, p.shape[:2]).astype("f4"), 1.2)[..., None]*.02 + smooth(g.normal(0, 1, p.shape[:2]).astype("f4"), 14)[..., None]*.25; f = c.copy(); f[820:1100, 740:1010] = p; c = c*(1 - m) + f*m
    m = np.zeros(a.shape[:2], "f4"); m[1355:1480, 1265:1435] = 1; m = smooth(m, 3)[..., None]; c = c*(1 - m) + np.roll(c, 240, 1)*m; l = lum(c)[..., None]; c = l + (c - l)*.30; save("p_till", rs(np.dstack([c, a[..., 3].astype("f4")/255]), w=1200), "smithsonian_ld1-1670319785995-1670319792233-0.jpg")

def bw(c, k=.12, warm=(.965, 1., 1.03)): l = lum(c)[..., None]; return np.clip((l + (c[..., :3] - l)*k)*np.array(warm, "f4"), 0, 1)
def cutf(n): return cv2.imread(CUT + n + ".webp", cv2.IMREAD_UNCHANGED).astype("f4")/255
def less(a, *P):                                                                      # takes pieces out of a cutout, P in 0 to 1
    h, w = a.shape[:2]; m = np.zeros((h, w), "u1"); [cv2.fillPoly(m, [np.int32([(x*w, y*h) for x, y in p])], 1) for p in P]; a[..., 3] *= 1 - smooth(m.astype("f4"), 2); a[..., 3] *= biggest(a[..., 3] > .4) | (a[..., 3] < .4); return a
if want("people"):                                                                    # shoppers of 1942 and 1957, seen from behind or from the side
    a = less(cutf("h_floral"), [(0, .12), (.185, .12), (.235, .155), (.215, .20), (.165, .25), (.13, .30), (.115, .42), (.15, .50), (0, .56)]); save("w_floral", bw(a) if 0 else np.dstack([bw(a), a[..., 3]]), "loc_2017832076.tif")
    a = less(cutf("h_man2"), [(.80, .17), (1, .17), (1, .90), (.72, .87), (.70, .60), (.69, .52), (.645, .515), (.66, .40), (.76, .355), (.73, .30)]); save("w_man", np.dstack([bw(a), a[..., 3]]), "loc_2017832074.tif")
    a = cutf("h_queue"); save("w_queue", np.dstack([bw(a), a[..., 3]]), "loc_2017832074.tif"); a = cutf("h_back"); save("w_back", np.dstack([bw(a)*.94, a[..., 3]]), "loc_2017825615.tif"); a = cutf("ph_coat"); save("w_coat", np.dstack([np.clip(bw(a)*1.25, 0, 1), a[..., 3]]), "loc_2017657526.tif"); a = cutf("h_cartw"); save("w_cart", np.dstack([bw(a), a[..., 3]]), "loc_2017657570.tif")
def roof():                                                                           # the last crumbs of a wire along the market's roof line
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "cut", "s_a.webp"); a = cv2.imread(p, -1); X = np.arange(a.shape[1]); e = np.interp(X, (0, 150, 190, 240, 268, 290), (0, 17.5, 20.5, 21, 23, 16)) * ((X > 140) & (X < 290))
    a[..., 3] = (a[..., 3] * np.clip((np.arange(a.shape[0])[:, None] - e[None] + .5) / 1.5, 0, 1)).astype("u1"); cv2.imwrite(p, a, [cv2.IMWRITE_WEBP_QUALITY, 95])
if want("stores"):                                                                    # two supermarket buildings and one shop front, photographed by John Margolies; the names are retouched away
    a = cutf("r_store_palm"); c = a[..., :3].copy(); h, w = c.shape[:2]; m = np.zeros((h, w), "u1")
    for x0, x1, y0, y1 in ((400, 498, 540, 678), (516, 608, 554, 688), (622, 710, 566, 696), (722, 806, 580, 704)): cv2.fillPoly(m, [np.int32([(x0, y0), (x1, y0 + 12), (x1, y1), (x0, y1 - 12)])], 1)
    q = cv2.inpaint((c*255).astype("u1"), m, 7, cv2.INPAINT_TELEA).astype("f4")/255; g = smooth(np.random.default_rng(5).normal(0, 1, (h, w)).astype("f4"), 1.0)*.022; q = q + (g*m)[..., None]; A = a[..., 3].copy(); A[:, :136] = 0; A[:470] = 0; A[1098:, :494] = 0; dk = np.zeros((h, w), "f4"); dk[470:530, 130:400] = (a[470:530, 130:400, :3].mean(-1) < .27); dk = cv2.GaussianBlur(cv2.dilate(dk, np.ones((5, 5), "u1")), (0, 0), 1.2); A = A*(1 - np.clip(dk*1.4, 0, 1)); q = np.clip((bw(q, .10) - .10)/.62, 0, 1); save("s_a", rgba(q, A), "loc_2017706767.tif"); roof()
    a = cutf("r_store_publix"); q = np.clip((bw(a, .06) - .03)/.80, 0, 1); A = a[..., 3].copy(); A[1000:, :170] *= 0; q = np.clip(q, 0, 1)**np.where(np.clip(q, 0, 1) < .5, .74, .9).astype("f4"); save("s_b", rgba(q, A)[:, 176:], "loc_2017706748.tif")
    a = cutf("r_store_clark"); h, w = a.shape[:2]; q = np.clip((bw(a, .10) - .04)/.80, 0, 1); A = np.ones((h, w), "f4"); A[:int(.075*h)] = a[:int(.075*h), :, 3]; q[int(.88*h):, int(.33*w):int(.60*w)] = q[int(.80*h):int(.80*h) + h - int(.88*h), int(.30*w):int(.30*w) + 1]*.5; x0, x1 = int(.342*w), int(.578*w); save("s_shop", np.dstack([q, A])[:int(.845*h), x0:x1], "loc_2017706741.tif"); a = cutf("r_store_em"); save("s_roof", np.dstack([bw(a, 1.0), a[..., 3]]), "loc_2017702821.tif")
if want("scale"):                                                                     # the museum's balance, taken apart so that it can tip
    a = cutf("r_scale"); c = a[..., :3]; l = lum(c)[..., None]; a[..., :3] = np.clip((l + (c - l)*.55)*1.06, 0, 1); h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; hook = (yy > 425) & ((xx < 420) | (xx > 1585)); S_ = "met_629597.jpg"
    def part(n, m, rec=[]): q = a.copy(); q[..., 3] *= m; ys, xs = np.where(q[..., 3] > .02); save(n, q[ys.min():ys.max()+1, xs.min():xs.max()+1], S_); print("   at", xs.min(), ys.min())
    part("p_scale_beam", (yy < 487) & ~hook & ((yy < 440) | ((xx > 965) & (xx < 1035)))); part("p_scale_post", ((yy >= 485) & (xx > 880) & (xx < 1110)) | ((yy > 1648) & (xx > 742) & (xx < 1240)) | ((yy > 1705) & (xx > 700) & (xx < 1290))); part("p_scale_pan", (yy > 425) & (xx < 765) & ~((yy < 520) & (xx > 450)) & ~((yy > 1640) & (xx > 731)) & ~((yy > 1700) & (xx > 706)))
if want("fire"):                                                                      # one photograph of a fire, its flames bent by rising air: 36 pictures in a loop
    a = rd("flickr_8737405536.jpg"); h, w = a.shape[:2]; q = a[int(.05*h):int(.93*h), int(.22*w):int(.88*w)]; q = rs(q, w=420); q = np.clip((q - .035)*1.12, 0, 1); h, w = q.shape[:2]; yy, xx = np.mgrid[:h, :w].astype("f4"); g = np.random.default_rng(8); e = np.minimum(np.minimum(xx, w - 1 - xx)/40, np.minimum(yy, h - 1 - yy)/30).clip(0, 1)[..., None]
    N = [cv2.GaussianBlur(np.tile(g.standard_normal((h, w)).astype("f4"), (3, 1)), (0, 0), s)[h:2*h] for s in (52, 24, 40)]; N = [n/np.abs(n).max() for n in N]; up = np.clip(1.05 - yy/h, 0, 1)**.8
    for k in range(36):
        r = int(h*k/36); r2 = int(h*(2*k % 36)/36); dx = (np.roll(N[0], -r, 0)*34 + np.roll(N[1], -r2, 0)*13)*up; dy = np.roll(N[2], -r, 0)*26*up; f = cv2.remap(q, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)*(.94 + .10*np.sin(2*np.pi*k/36*3))*e; f = np.clip(f, 0, 1); cv2.imwrite(f"{CUT}fire{k:02d}.webp", (f*255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 88]); rights.record(H, f"cut/fire{k:02d}.webp", kind="photo", **{"from": ["flickr_8737405536.jpg"]})
    print("fire", w, h); a = rd("flickr_18627185924.jpg"); save("p_sparks", np.clip((a - .03)*1.1, 0, 1), "flickr_18627185924.jpg")
if want("misc"):
    a = rd("film_suburbs_1957_1074.png")[492:985, 24:1356]; save("ph_aerial", np.clip((bw(a, .0) - .12)/.62, 0, 1), "film_suburbs_1957_1074.png")
    a = less(cutf("r_jar"), [(-.1, .5), (.075, .5), (.075, .68), (-.1, .72)]); save("p_olives", rs(np.dstack([bw(a, .55, (1, 1, 1)), a[..., 3]]), w=560), "flickr_40063857685.jpg"); a = cutf("r_glass"); save("p_glass", np.dstack([bw(a, .1), a[..., 3]]), "met_9058.jpg")
    a = cutf("r_bags"); h, w = a.shape[:2]; q = np.dstack([np.clip((bw(a, .0) - .06)/.60, 0, 1), a[..., 3]]); save("p_bags", q, "film_suburbs_1957_486.png"); b = less(q.copy(), [(.335, -.1), (.345, .30), (.30, .62), (.29, 1.1), (1.1, 1.1), (1.1, -.1)]); ys, xs = np.where(b[..., 3] > .02); save("p_bag", rs(b[ys.min():ys.max()+1, xs.min():xs.max()+1], w=700), "film_suburbs_1957_486.png")
    a = cutf("r_book2"); h, w = a.shape[:2]; m = np.zeros((h, w), "u1"); m[int(.32*h):int(.60*h), int(.36*w):int(.76*w)] = 1; b = a[..., :3].copy(); src = b[int(.63*h):int(.63*h) + int(.60*h) - int(.32*h), int(.36*w):int(.76*w)]; f = b.copy(); f[int(.32*h):int(.60*h), int(.36*w):int(.76*w)] = src[::-1]; M = smooth(m.astype("f4"), 12)[..., None]; b = b*(1 - M) + f*M; b = np.clip(b*1.12, 0, 1); q = np.rot90(np.dstack([b, a[..., 3]]), 3); save("bk_cover0", q[4:-4, 4:-4], "smithsonian_ld1-1643398738600-1643398747521-0.jpg")
    for n in ("full", "blank", "one"): a = cutf("bk_" + n)[..., :3]; save(f"bk_{n}_a", a[:1462], ["commons_194777784.jpg", "commons_42354679.jpg"]); save(f"bk_{n}_b", a[1462:2850], ["commons_194777784.jpg", "commons_42354679.jpg"])
if want("coins"):                                                                     # American pocket change a Swedish traveller brought home in 1955
    def coins(f, thr=26):
        a = rd(f); bg = np.median(np.concatenate([a[:12].reshape(-1, 3), a[-12:].reshape(-1, 3), a[:, :12].reshape(-1, 3)]), 0); m = (np.abs(a - bg).max(-1)*255 > thr).astype("u1"); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))), cv2.MORPH_OPEN, np.ones((15, 15))); n, L, s, c = cv2.connectedComponentsWithStats(m); out = []
        for i in range(1, n):
            if s[i, 4] < 3000: continue
            C = max(cv2.findContours((L == i).astype("u1"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len); out.append(cv2.fitEllipse(C))
        return a, sorted(out, key=lambda e: (round(e[0][1]/60), e[0][0]))
    def coin_(n, f, k, thr=26, inset=.965):
        a, E = coins(f, thr); (cx, cy), (d1, d2), _ = E[k]; r = min(d1, d2)/2*inset; Z = 420; s = 2*r/Z; M = np.float32([[s, 0, cx - r], [0, s, cy - r]]); q = cv2.warpAffine(a, M, (Z, Z), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); q = np.clip(q + (q - cv2.GaussianBlur(q, (0, 0), 3.0))*.62, 0, 1); l = lum(q)[..., None]; lo, hi = np.percentile(l, (2, 98)); q = np.clip((q - lo*.62)/(hi - lo*.62)*.96, 0, 1)**.82; l = lum(q)[..., None]; q = l + (q - l)*(.75 if "coin1" == n[2:] else .35)
        yy, xx = np.mgrid[:Z, :Z]; save(n, np.dstack([q, np.clip(Z/2 - 1 - np.hypot(xx - Z/2 + .5, yy - Z/2 + .5), 0, 1)]), f); print("   coins found", len(E), "diameter", round(2*r))
    coin_("p_coin50", "europeana_SLM_item_320210.jpg", 0); coin_("p_coin50b", "europeana_SLM_item_320218.jpg", 0); coin_("p_coin10", "europeana_SLM_item_320217.jpg", 0); coin_("p_coin5", "europeana_SLM_item_320212.jpg", 0); coin_("p_coin5b", "europeana_SLM_item_320215.jpg", -1); coin_("p_coin10b", "europeana_SLM_item_320216.jpg", 0); coin_("p_coin1", "europeana_SLM_item_320213.jpg", -1, 60, .93); coin_("p_coin1b", "europeana_SLM_item_320213.jpg", -2, 60, .93)
if want("sheet"):                                                                     # a sheet laid from photographs of real stamps, as it came to the store
    A, B = cutf("st_green"), cutf("st_green2"); w, h = 220, 334; g = np.random.default_rng(4); S_ = np.zeros((6*h, 6*w, 3), "f4")
    for r in range(6):
        for c in range(6): a = (A, B)[int(g.integers(0, 2))]; hh, ww = a.shape[:2]; a = a[int(.035*hh):int(.965*hh), int(.05*ww):int(.95*ww), :3]; S_[r*h:(r+1)*h, c*w:(c+1)*w] = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA)*(1 + g.uniform(-.03, .03))
    m = np.ones(S_.shape[:2], "f4"); yy, xx = np.mgrid[:6*h, :6*w].astype("f4")
    for r in range(7): d = np.hypot((xx % 22) - 11, yy - r*h); m = np.minimum(m, np.clip((d - 5.5)/1.4, 0, 1))
    for c in range(7): d = np.hypot((yy % 22.27) - 11, xx - c*w); m = np.minimum(m, np.clip((d - 5.5)/1.4, 0, 1))
    save("st_sheet", np.dstack([S_, m]), "commons_42354679.jpg")
if want("house"):                                                                     # one house from the 1957 film, with its station wagon
    a = cv2.imread(CUT + "ph_home.webp").astype("f4")/255; V = [(138, 20), (172, 20), (176, 100), (806, 36), (826, 178), (806, 200), (806, 428), (990, 488), (1072, 566), (1078, 716), (910, 762), (784, 780), (554, 776), (420, 660), (83, 625), (78, 414), (74, 228)]; m = np.zeros(a.shape[:2], "u1"); cv2.fillPoly(m, [np.int32(V)], 1); m = smooth(m.astype("f4"), 2.2); q = np.clip((bw(a, 0) - .05)/.72, 0, 1)**.85; save("p_house", np.dstack([q, m])[14:790, 66:1086], "film_suburbs_1957_473.png")
if want("lamp"):
    a = cutf("r_lamp"); q = np.dstack([np.clip(bw(a, .16)*1.05, 0, 1), a[..., 3]]); q = cv2.resize(q, None, fx=2.2, fy=2.2, interpolation=cv2.INTER_LANCZOS4); q = np.clip(q + (q - cv2.GaussianBlur(q, (0, 0), 2.6))*np.array([.9, .9, .9, 0], "f4"), 0, 1); save("p_lamp", q, "europeana_S_KPS_object_M20238.jpg")
    h, w = q.shape[:2]; k = np.clip((.60*h - np.arange(h))/(.05*h), 0, 1)[:, None, None]; b = q.copy(); warm = np.array([.62, .88, 1.08], "f4"); xx = np.abs(np.linspace(-1, 1, w))[None, :, None]; b[..., :3] = np.clip(q[..., :3]*(1 - k) + (q[..., :3]*.75 + .42)*warm*(1.12 - .28*xx)*k + (1 - k)*q[..., :3]*.18, 0, 1); save("p_lamp_on", b, "europeana_S_KPS_object_M20238.jpg")
    a = cutf("r_beaker"); save("p_beaker", rs(np.dstack([bw(a, .1), a[..., 3]]), w=900), "met_426.jpg"); a = cutf("r_plate"); save("p_plate", np.dstack([bw(a, .25, (1, 1, 1)), a[..., 3]]), "flickr_26155594585.jpg")
if want("cup"):                                                                       # the cup and saucer from the counter of the 1965 redemption center
    a = rd("loc_2016647325.tif")[2060:2280, 1380:1710]; h, w = a.shape[:2]; V = [(90, 50), (100, 38), (150, 29), (205, 31), (250, 45), (258, 62), (256, 86), (275, 90), (290, 102), (306, 128), (313, 142), (311, 158), (290, 176), (250, 187), (195, 192), (145, 188), (92, 175), (50, 152), (31, 130), (30, 112), (48, 100), (96, 88), (92, 66)]; m = np.zeros((h*4, w*4), "u1"); P_ = np.array(V + V[:1], "f4")
    k = 4; b = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); b = cv2.bilateralFilter(np.ascontiguousarray(b), 0, .10, 7); u = np.arange(len(V)); cv2.fillPoly(m, [np.int32(P_*k)], 1); mm = smooth(m.astype("f4"), 26); mm = np.clip((mm - .46)*9 + .5, 0, 1); q = np.clip((lum(b) - .42)/.50, 0, 1)[..., None]*np.array([.965, 1., 1.02], "f4"); save("p_cup", np.dstack([q, mm])[24*k:200*k, 24*k:320*k], "loc_2016647325.tif")
if want("top"): a = cutf("tv_page"); h, w = a.shape[:2]; q = a[int(.547*h):int(.634*h), int(.433*w):int(.609*w), :3]; save("st_top", torn(np.clip(q*1.15, 0, 1), 0, 7, 3, 6), "commons_194777764.jpg")
if want("gap"):                                                                          # the full page with one stamp missing
    f, b = cutf("bk_full_b"), cutf("bk_blank_b"); c, r = 23 % 10, 23 // 10; x0, y0 = int(118 + c*169.4), int(110 + r*253.2); f[y0:y0+253, x0:x0+169, :3] = b[y0:y0+253, x0:x0+169, :3]; save("bk_gap_b", f[..., :3] if f.shape[2] == 3 else f, [PG, STP])
if want("tillclean"):                                                                  # an old label over the figures of the till is taken off
    a = cutf("p_till"); k = a.shape[1]/700; g = np.random.default_rng(3); b = lambda x0, y0, x1, y1: (slice(int(y0*k), int(y1*k)), slice(int(x0*k), int(x1*k)))
    n = smooth(g.standard_normal(a.shape[:2]).astype("f4"), 1.0)[..., None]*.02; c = a[..., :3].copy()
    def fill(x0, y0, x1, y1): q = b(x0, y0, x1, y1); hh = c[q].shape[0]; u = np.linspace(0, 1, hh)[:, None, None]; top, bot = (c[b(x0, y, x1, y + 5)].mean((0, 1)) for y in (y0 - 7, y1 + 2)); c[q] = top*(1 - u) + bot*u + n[q]
    fill(172, 28, 226, 98); fill(226, 29, 366, 37); q = b(226, 37, 376, 97); hh = c[q].shape[0]; dk = np.median(c[b(384, 42, 466, 52)].reshape(-1, 3), 0); c[q] = dk*np.linspace(.75, 1.15, hh)[:, None, None] + n[q]*.6; c[b(226, 37, 229, 97)] *= .5; c[b(226, 37, 376, 40)] *= .5; a[..., :3] = np.clip(c, 0, 1); save("p_till", a, __import__("json").load(open("assets/pictures.json"))["cut/p_till.webp"]["from"])
if want("modern"):                                                                     # today: a card and its reader, a price tag, cash changing hands
    for n, f, (x0, y0, x1, y1), w in (("m_card", "flickr_50330027498.jpg", (0, 0, 800, 533), 1300), ("m_tag", "flickr_37137626626.jpg", (120, 0, 1024, 640), 1500), ("m_cash", "flickr_50587154376.jpg", (150, 60, 1024, 640), 1400), ("m_card2", "flickr_50330027498.jpg", (262, 0, 795, 533), 1000), ("m_cash2", "flickr_50587154376.jpg", (300, 130, 780, 610), 1000)):
        a = rs(rd(f)[y0:y1, x0:x1], w=w); a = np.clip(a + .45*(a - smooth(a, 1.6)), 0, 1); save(n, a, f)
