"""Everything flat: photos in one ink on cream, people as cutouts and as plain paper shapes, stamps, book, tags, receipts, documents, signs.
python pics.py MATTES RENDERS OUT (OUT = assets/cut)"""
import sys, os, glob, math, random
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MAT, R3D, OUT = sys.argv[1:4]; ONLY = sys.argv[4:]; HERE = os.path.dirname(os.path.abspath(__file__)); F = HERE + "/../fonts"; RAW = HERE + "/../assets/raw"; os.makedirs(OUT, exist_ok=True)
INK, PAPER, MANILA, GREEN, STEEL, DEEP = "#13211b", "#efe8d8", "#d9b982", "#0f9d58", "#aeb8b2", "#0b1410"
H = lambda h: np.array([int(h[i:i+2], 16) for i in (5, 3, 1)], "f4")/255                      # BGR
ft = lambda n, s: ImageFont.truetype(f"{F}/{n}.ttf", int(s)); U, Y, B, C = "Ultra-400", "Yellowtail-400", "BarlowCondensed-700", "CourierPrime-700"
def save(n, a, q=93): a = np.asarray(a); a = a if a.dtype == np.uint8 else (a.clip(0, 1)*255 + .5).astype("u1"); cv2.imwrite(f"{OUT}/{n}.webp", a, [cv2.IMWRITE_WEBP_QUALITY, q]); print(n, a.shape, flush=True)
def nz(h, w, b, s): g = cv2.GaussianBlur(np.random.default_rng(s).standard_normal((h, w)).astype("f4"), (0, 0), b); return g/g.std()
def duo(g, a=INK, b="#f3ecdc", lo=None, hi=None, gam=1.): lo = np.percentile(g, 1) if lo is None else lo; hi = np.percentile(g, 99.2) if hi is None else hi; t = np.clip((g - lo)/(hi - lo), 0, 1)[..., None]**gam; return H(a)*(1 - t) + H(b)*t
def trim(a, p=2): ys, xs = np.where(a[..., 3] > .02); return a[max(0, ys.min()-p):ys.max()+p, max(0, xs.min()-p):xs.max()+p]
def pil(im): a = np.asarray(im.convert("RGBA")).astype("f4")/255; return a[..., [2, 1, 0, 3]].copy()
def print_on(a, seed=1, amt=.022, wear=.0): h, w = a.shape[:2]; n = nz(h, w, 1.1, seed)*.6 + nz(h, w, 30, seed+1)*.35; a[..., :3] = np.clip(a[..., :3] + n[..., None]*amt, 0, 1); return a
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
    a = cv2.imread(f"{RAW}/loc_2011647252.tif"); h, w = a.shape[:2]; a = a[int(.03*h):int(.965*h), int(.035*w):int(.90*w)]; a = resize(a, 2500/a.shape[0]).astype("f4")/255; l = (a @ np.array([.11, .59, .30], "f4"))[..., None]; hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); grn = np.clip(1 - np.abs(hsv[..., 0] - 95)/45, 0, 1)*np.clip((hsv[..., 1] - .16)/.12, 0, 1); grn = cv2.GaussianBlur(grn, (0, 0), 2)[..., None]; save("ph_puck", np.clip(l + (a - l)*(.30 + .9*grn), 0, 1), 90)

# ---------- plain paper people (outlines of 1940s and 1950s shoppers, no faces: nobody in particular) ----------
if want("sil"):
    def sil(n, src, poly=None, mx=1100, close=0):
        m = cv2.imread(f"{MAT}/{src}_m.png", 0).astype("f4")/255; h, w = m.shape
        if poly: q = np.zeros((h, w), "f4"); cv2.fillPoly(q, [np.array([(x*w, y*h) for x, y in poly], "i4")], 1.); m = m*q
        m = (cv2.GaussianBlur(m, (0, 0), 4) > .5).astype("u1"); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close))) if close else m; q, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype("f4"); m = cv2.GaussianBlur(m, (0, 0), 1.6); a = trim(np.dstack([np.ones((h, w, 3), "f4"), m])); a = resize(a, min(1, mx/max(a.shape))); h, w = a.shape[:2]
        d = cv2.GaussianBlur(a[..., 3], (0, 0), 7); e = np.clip((a[..., 3] - np.roll(np.roll(d, 5, 0), 5, 1)), 0, 1); n2 = nz(h, w, 1.0, 3)*.012 + nz(h, w, 22, 4)*.02; a[..., :3] = np.clip(.93 + .10*e[..., None] + n2[..., None], 0, 1); save(n, a)
    sil("sil_a", "queue", [(.10, .1), (.315, .1), (.315, .5), (.30, 1), (.10, 1)]); sil("sil_b", "queue", [(.315, .1), (.475, .1), (.50, .40), (.47, .47), (.455, .55), (.455, 1), (.30, 1), (.315, .5)]); sil("sil_c", "queue", [(.527, .2), (.64, .2), (.64, 1), (.45, 1), (.455, .80), (.468, .62), (.474, .50), (.527, .46)])
    sil("sil_d", "two", [(0, 0), (.44, 0), (.46, 1), (0, 1)]); sil("sil_e", "two", [(.47, 0), (.69, 0), (.70, .3), (.85, .4), (.80, .52), (.70, .62), (.70, 1), (.47, 1)]); sil("sil_g", "coat", [(0, 0), (1, 0), (1, .87), (.0, .87)]); sil("sil_h", "cartwoman", close=9)

# ---------- stamps ----------
def stamp(ink=GREEN, word="GREEN", sub="STAMP", val="1", bg="#e4efe1", W=300, seed=1, icon=None):
    Hh = int(W*1.18); im = Image.new("RGBA", (W*2, Hh*2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w, h = W*2, Hh*2; d.rectangle((0, 0, w, h), fill=bg); d.rectangle((26, 26, w-27, h-27), fill=ink); d.rectangle((38, 38, w-39, h-39), outline=bg, width=5)
    for k in range(9): d.ellipse((w*.5 - 200 + k*8, h*.40 - 200 + k*8, w*.5 + 200 - k*8, h*.40 + 200 - k*8), outline=bg, width=2)                    # fine engraved rings
    d.ellipse((w*.5 - 134, h*.40 - 134, w*.5 + 134, h*.40 + 134), fill=bg)
    if icon is not None: q = icon.resize((230, int(230*icon.height/icon.width))); im.paste(Image.new("RGB", q.size, ink), (int(w/2 - 115), int(h*.40 - q.height/2)), q)
    else: d.text((w*.5, h*.40), val, font=ft(U, 210), fill=ink, anchor="mm")
    z = 92 if len(word) < 7 else 70 if len(word) < 10 else 56; d.text((w*.5, h*.775), word, font=ft(U, z), fill=bg, anchor="mm"); d.text((w*.5, h*.895), sub, font=ft(B, 56), fill=bg, anchor="mm"); a = pil(im); r = w/24
    yy, xx = np.mgrid[0:h, 0:w].astype("f4")                                                        # perforation: half holes along the edges
    hole = np.minimum.reduce([np.hypot((xx % (2*r)) - r, np.minimum(yy, h - 1 - yy)), np.hypot((yy % (2*r)) - r, np.minimum(xx, w - 1 - xx))]); a[..., 3] *= np.clip((hole - r*.56)/2, 0, 1); a = print_on(a, seed, .03); return cv2.resize(a, (W, Hh), interpolation=cv2.INTER_AREA)
if want("st"):
    G = stamp(); save("st_green", G)
    save("st_blank", (lambda a: (a.__setitem__((..., slice(0, 3)), print_on(np.ones_like(a)*np.append(H("#e9e4d3"), 1), 5, .03)[..., :3]), a)[1])(stamp().copy()))
    def tm(n, box, out, ink, word):
        a = cv2.imread(f"{RAW}/loc_{n}.tif", 0); h, w = a.shape; a = a[int(box[1]*h):int(box[3]*h), int(box[0]*w):int(box[2]*w)].astype("f4")/255; m = np.clip((.62 - a)/.35, 0, 1); im = Image.fromarray((m*255).astype("u1")); save(out, stamp(ink, word, "TRADING STAMP", icon=im, bg="#ece4d0"))
    tm("2026687451", (.455, .398, .550, .456), "st_eagle", "#4b5a52", "EAGLE"); tm("2024653439", (.43, .455, .57, .54), "st_lion", "#7c6a45", "LION"); tm("2024652679", (.34, .34, .68, .515), "st_crown", "#2f3f37", "CROWN")
    for n, i, w, s, b in (("st_gold", "#a88436", "GOLD BELL", "GIFT STAMP", "#f2e9d0"), ("st_top", "#8c5a4a", "TOP VALUE", "STAMP", "#f0e6da"), ("st_blue", "#3f6580", "BLUE CHIP", "STAMP", "#e4e9ea")): save(n, stamp(i, w, s, bg=b))
    a = stamp("#4a4f4c", "PLAID", "STAMP", bg="#eae6da"); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; p = (.80 + .20*((xx//18) % 2))*(.80 + .20*((yy//18) % 2)); a[..., :3] *= np.where((yy < h*.66) | (yy > h*.95), p, 1)[..., None]; save("st_plaid", a)
    # sheets: 10 x 10, and one page of the saver book
    def sheet(nx, ny, w, bg=None, m=0, gap=0, blank=(), seed=2):
        q = cv2.resize(G, (w, int(w*1.18)), interpolation=cv2.INTER_AREA); hh = q.shape[0]; A = np.zeros((ny*(hh+gap) + 2*m, nx*(w+gap) + 2*m, 4), "f4"); rnd = random.Random(seed)
        if bg: A[..., :3] = H(bg); A[..., 3] = 1; print_on(A, seed, .02)
        for j in range(ny):
            for i in range(nx):
                y, x = m + j*(hh+gap), m + i*(w+gap)
                if (i, j) in blank: cv2.rectangle(A, (x+6, y+6), (x+w-6, y+hh-6), (*(H(bg)*.80).tolist(), 1.), 2, cv2.LINE_AA); continue
                r = q; k = r[..., 3:]; A[y:y+hh, x:x+w, :3] = A[y:y+hh, x:x+w, :3]*(1-k) + r[..., :3]*k*(1 + rnd.uniform(-.04, .04)); A[y:y+hh, x:x+w, 3:] = np.maximum(A[y:y+hh, x:x+w, 3:], k)
        return A
    save("st_sheet", sheet(10, 10, 170)); allb = {(i, j) for i in range(5) for j in range(6)}
    save("bk_full", sheet(5, 6, 230, "#f1ead9", 60, 10)); save("bk_blank", sheet(5, 6, 230, "#f1ead9", 60, 10, allb)); save("bk_one", sheet(5, 6, 230, "#f1ead9", 60, 10, {(3, 4)}))

# ---------- the saver book: our own design ----------
if want("bk_c"):
    W, Hh = 1290, 1840
    def cover(back=False):
        im = Image.new("RGB", (W, Hh), PAPER); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, Hh), fill="#0c7f47"); d.rectangle((40, 40, W-40, Hh-40), outline=PAPER, width=8); d.rectangle((62, 62, W-62, Hh-62), outline=PAPER, width=2)
        if not back:
            d.text((W/2, 240), "GREEN STAMP", font=ft(B, 168), fill=PAPER, anchor="mm"); d.text((W/2, 470), "Saver Book", font=ft(Y, 250), fill=MANILA, anchor="mm"); d.ellipse((W/2-370, 660, W/2+370, 1400), fill=PAPER); d.ellipse((W/2-340, 690, W/2+340, 1370), outline="#0c7f47", width=6); d.text((W/2, 960), "1,200", font=ft(U, 205), fill=INK, anchor="mm"); d.text((W/2, 1150), "STAMPS FILL IT", font=ft(B, 96), fill="#0c7f47", anchor="mm"); d.text((W/2, 1600), "ONE STAMP FOR EVERY 10¢", font=ft(B, 104), fill=PAPER, anchor="mm")
        a = print_on(pil(im), 7 + back, .03); y, x = np.mgrid[0:Hh, 0:W].astype("f4"); s = 1 - .34*np.exp(-(x if not back else W - x)/26) + .05*np.exp(-((x if not back else W - x) - 60)**2/500); a[..., :3] *= s[..., None]; return a
    save("bk_cover", cover()); save("bk_back", cover(True))
    im = Image.new("RGB", (W, Hh), "#f1ead9"); d = ImageDraw.Draw(im); L = [("NOTICE", U, 128, 210, INK)]; d.text((W/2, 210), "NOTICE", font=ft(U, 128), fill=INK, anchor="mm"); d.line((150, 320, W-150, 320), fill=INK, width=5); save("bk_inside", print_on(pil(im), 9, .02))

# ---------- the green stamps in the 1965 photo, on the same canvas as ph_pair ----------
if want("ph_green"):
    m = cv2.imread(f"{MAT}/checkout_m.png", 0).astype("f4")/255; g = cv2.imread(f"{MAT}/checkout.png", 0).astype("f4")/255; h, w = g.shape; P = [(.534, .688), (.580, .682), (.582, .670), (.70, .663), (.765, .654), (.790, .662), (.803, .690), (.806, .722), (.775, .717), (.745, .727), (.705, .741), (.712, .712), (.70, .705), (.665, .716), (.625, .735), (.585, .757), (.536, .756)]
    q = np.zeros((h, w), "f4"); cv2.fillPoly(q, [np.array([(x*w, y*h) for x, y in P], "i4")], 1.); q = cv2.GaussianBlur(q, (0, 0), 2.5); c = duo(np.clip(g, .30, .92), "#075c33", "#d9efe0", .36, .86); ys, xs = np.where(m > .02); a = np.dstack([c, q])[ys.min()-2 if ys.min() > 1 else 0:ys.max()+2, max(0, xs.min()-2):xs.max()+2]; save("ph_green", resize(a, min(1, 1700/max(a.shape))))

# ---------- paper things ----------
def card(w, h, bg=PAPER, r=0): im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w-1, h-1), r, fill=bg); return im, d
def T(d, x, y, s, f, z, c=INK, a="mm"):
    if a == "mm":                                                                                    # centred words never touch the edge: shrink to 84% of the card
        L = d.textlength(s, font=ft(f, z)); z = z*min(1, .84*d.im.size[0]/max(L, 1))
    d.text((x, y), s, font=ft(f, z), fill=c, anchor=a)
def greek(d, x0, y0, x1, y1, step, c="#8d9088", seed=1, th=9):
    r = random.Random(seed); y = y0
    while y < y1: d.rectangle((x0, y, x0 + (x1-x0)*(1 if r.random() < .82 else r.uniform(.3, .8)), y+th), fill=c); y += step
def tagshape(w=760, h=1180, bg=MANILA, cut=150):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(cut, 0), (w-cut, 0), (w-1, cut*1.05), (w-1, h-1), (0, h-1), (0, cut*1.05)], fill=bg); d.ellipse((w/2-84, 60, w/2+84, 228), fill="#a9854f"); d.ellipse((w/2-50, 94, w/2+50, 194), fill=(0, 0, 0, 0)); return im, d
def fin(n, im, seed=1, amt=.022, edge=True):
    a = print_on(pil(im), seed, amt)
    if edge: k = cv2.GaussianBlur(a[..., 3], (0, 0), 5); a[..., :3] *= (1 - .13*np.clip(1 - (k - .5)*2, 0, 1)*(a[..., 3] > .5))[..., None]
    save(n, a)
if want("pp"):
    im, d = tagshape(); T(d, 380, 640, "gifts", Y, 330, "#0c7f47"); d.line((130, 850, 630, 850), fill=INK, width=5); T(d, 380, 940, "from the stamp company", B, 74); fin("pp_tag_gift", im, 1)
    im, d = tagshape(); fin("pp_tag_blank", im, 2)
    im, d = tagshape(); T(d, 380, 330, "SHOP PRICE", B, 100); T(d, 380, 490, "about", Y, 150); T(d, 380, 800, "$3", U, 420); fin("pp_tag_3", im, 3)
    im, d = tagshape(bg="#efe6cf"); T(d, 380, 640, "¢", U, 560); fin("pp_tag_cent", im, 4)
    im, d = tagshape(); T(d, 380, 560, "PAID BY", B, 130); T(d, 380, 800, "the store", Y, 230, "#0c7f47"); fin("pp_tag_store", im, 5)
    for i, s in enumerate(("29", "43", "59", "37", "45", "25", "39", "35")): im, d = card(420, 250, "#f4eedd", 14); T(d, 195, 140, s, U, 190); T(d, 350, 95, "¢", U, 110); fin(f"pp_shelf{i}", im, 10+i, .015)
    im, d = card(420, 250, "#f4eedd", 14); fin("pp_shelfblank", im, 19, .015)
    # receipt: ten cents a stamp, so $12.00 gives 120 stamps
    I = [("MILK 1 QT", ".25"), ("BREAD", ".20"), ("EGGS 1 DZ", ".55"), ("COFFEE 2 LB", "1.40"), ("CORN 4 CANS", ".60"), ("SOUP 6 CANS", ".75"), ("FLOUR 10 LB", "1.05"), ("CHUCK ROAST", "2.95"), ("BUTTER 1 LB", ".75"), ("SOAP FLAKES", ".65"), ("POTATOES", ".55"), ("ORANGES", ".90"), ("CHEESE", "1.40")]; assert abs(sum(float(v) for _, v in I) - 12) < 1e-9
    im, d = card(900, 2350, "#f6f2e6"); T(d, 450, 140, "FOOD MARKET", U, 92); T(d, 450, 240, "THANK YOU", C, 58)
    for i, (n, v) in enumerate(I): T(d, 80, 380 + i*98, n, C, 68, INK, "lm"); T(d, 820, 380 + i*98, v, C, 68, INK, "rm")
    y = 380 + 13*98; d.line((80, y - 30, 820, y - 30), fill=INK, width=6); T(d, 80, y + 45, "TOTAL", C, 92, INK, "lm"); T(d, 820, y + 45, "$12.00", C, 92, INK, "rm"); d.line((80, y + 125, 820, y + 125), fill=INK, width=3); T(d, 80, y + 225, "120 STAMPS", C, 78, "#0c7f47", "lm"); T(d, 820, y + 225, "0.00", C, 78, "#0c7f47", "rm"); a = pil(im)
    x = np.arange(900); z = (np.abs((x % 36) - 18)/18*20).astype(int)
    for k in range(900): a[2349 - z[k]:, k, 3] = 0; a[:z[k], k, 3] = 0
    save("pp_receipt", print_on(a, 21, .016)); b = a.copy(); b[..., :3] = H("#ddd6c4"); save("pp_receipt_back", print_on(b, 22, .02))
    im, d = card(1000, 1500, "#f4efe1"); T(d, 500, 170, "BILL", U, 210); d.line((90, 300, 910, 300), fill=INK, width=8); T(d, 90, 420, "TO", C, 74, INK, "lm"); T(d, 910, 420, "THE STORE", C, 74, INK, "rm"); T(d, 90, 560, "1,200 STAMPS", C, 74, INK, "lm"); T(d, 910, 560, "$2.65", C, 74, INK, "rm"); d.line((90, 680, 910, 680), fill=INK, width=3); T(d, 500, 960, "$2.65", U, 270); T(d, 500, 1190, "a book", Y, 190, "#0c7f47"); fin("pp_bill", im, 23, .016)
    # typeset title cards of real reports. Titles, numbers and dates are the reports' own
    def report(n, top, title, foot, seed, bg="#e6e0cf"):
        im, d = card(1100, 1500, bg); d.rectangle((60, 60, 1040, 1440), outline=INK, width=6); T(d, 550, 190, top[0], B, 74); T(d, 550, 275, top[1], C, 50) if len(top) > 1 else None; y = 520
        for s, z in title: T(d, 550, y, s, U, z); y += z*1.32
        d.line((300, 1130, 800, 1130), fill=INK, width=6)
        for i, s in enumerate(foot): T(d, 550, 1215 + i*78, s, C, 52)
        fin(n, im, seed, .02)
    report("pp_rep295", ("U.S. DEPARTMENT OF AGRICULTURE", "Marketing Research Report No. 295"), [("TRADING", 150), ("STAMPS", 150), ("and Their Impact", 84), ("on Food Prices", 92)], ["December 1958"], 31); report("pp_rep147", ("U.S. DEPARTMENT OF AGRICULTURE", "Marketing Research Report No. 147"), [("DO TRADING", 122), ("STAMPS", 150), ("Affect", 100), ("Food Costs?", 122)], ["January 1957"], 32, "#dfe0d2")
    report("pp_rep169", ("U.S. DEPARTMENT OF AGRICULTURE", "Marketing Research Report No. 169"), [("TRADING", 150), ("STAMPS", 150), ("and the Consumer's", 74), ("Food Bill", 130)], ["May 1957"], 33); report("pp_repnm", ("UNIVERSITY OF NEW MEXICO",), [("A study of", 100), ("WESTERN", 150), ("RETAILERS", 128)], ["as reported by Time, 1955"], 34, "#d8c9a4")
    report("pp_repnber", ("NATIONAL BUREAU OF ECONOMIC RESEARCH", "Working Paper 35067"), [("WHO PAYS", 140), ("for", 90), ("PAYMENTS?", 140)], ["Egan, Matvos, Seru, Wang, Yao", "April 2026"], 35, "#e9ece8")
    # the notice, in the words the Supreme Court quotes
    im, d = card(1290, 1840, "#f1ead9"); T(d, 645, 200, "NOTICE", U, 150); d.line((130, 320, 1160, 320), fill=INK, width=6); L = ["The only right", "which you acquire", "in said stamps is", "to paste them in", "books like this and", "present them to us", "for redemption."]
    for i, s in enumerate(L): T(d, 130, 500 + i*150, s, C, 86, INK, "lm")
    T(d, 645, 1690, "quoted by the U.S. Supreme Court, 1972", B, 58, "#59645c"); fin("pp_notice", im, 36, .016)
    # newspaper page with the real headline words, no paper's name
    im, d = card(1300, 1700, "#dcd7c8"); d.line((60, 90, 1240, 90), fill=INK, width=6); T(d, 650, 55, "ADVERTISEMENT", B, 50); T(d, 650, 300, "DOWN GO", U, 236); T(d, 650, 590, "PRICES", U, 300); d.line((60, 790, 1240, 790), fill=INK, width=10)
    for c in range(3): x = 70 + c*395; greek(d, x, 850, x + 350, 1240, 26, seed=c); d.rectangle((x, 1280, x + 350, 1500), fill="#b7b3a4"); greek(d, x, 1530, x + 350, 1650, 26, seed=c+9)
    fin("pp_news", im, 37, .03)
    im, d = card(1250, 760, "#dcd7c8"); T(d, 625, 200, "Stick to your", U, 128); T(d, 625, 375, "cooking", U, 190); T(d, 625, 590, "and let us decide prices", Y, 150, "#26382f"); fin("pp_quote", im, 38, .03)
    for i, (a_, b_) in enumerate((("LOWER", "PRICES"), ("BOY-", "COTT"), ("DOWN WITH", "PRICES"))): im, d = card(900, 680, (PAPER, "#dcd7c8", MANILA)[i], 10); T(d, 450, 220, a_, U, (200, 220, 122)[i]); T(d, 450, 470, b_, U, (180, 220, 180)[i]); fin(f"pp_sign{i}", im, 40+i)
    im, d = card(520, 520, "#f4eedd", 260); d.ellipse((24, 24, 496, 496), outline=INK, width=9); T(d, 260, 165, "NEW PRICE", B, 80); d.polygon([(260, 215), (355, 330), (300, 330), (300, 430), (220, 430), (220, 330), (165, 330)], fill=INK); fin("pp_sticker", im, 43, .012)
    im, d = card(1100, 780, "#cda868", 16); d.rounded_rectangle((60, 0, 470, 130), 24, fill="#cda868"); d.rectangle((0, 92, 1100, 100), fill="#b28e52"); d.rounded_rectangle((90, 22, 440, 92), 8, fill=PAPER); T(d, 265, 58, "COURT", B, 62); T(d, 550, 440, "S&H", U, 200, "#7d6233"); T(d, 550, 610, "against a merchant", Y, 100, "#7d6233"); fin("pp_folder", im, 44)
    im, d = card(760, 520, "#efe8d8", 18); d.rectangle((20, 20, 740, 500), outline=INK, width=6); T(d, 380, 90, "BINGO", U, 100); [d.rectangle((70 + c*125, 165 + r*105, 70 + c*125 + 110, 165 + r*105 + 92), outline=INK, width=4) for r in range(3) for c in range(5)]; fin("pp_bingo", im, 45)
    im, d = card(760, 480, MANILA, 18); d.rectangle((20, 20, 740, 460), outline=INK, width=6); T(d, 380, 170, "GAME", U, 170); T(d, 380, 340, "CARD", U, 130); fin("pp_game", im, 46)
    im, d = card(700, 460, "#f1ead9", 12); T(d, 350, 110, "DO YOU WANT STAMPS?", B, 78); [(d.rectangle((90 + k*330, 230, 170 + k*330, 310), outline=INK, width=8), T(d, 190 + k*330, 270, s, B, 82, INK, "lm")) for k, s in enumerate(("YES", "NO"))]; fin("pp_survey", im, 47)
    # a plain note: one dollar, our own drawing
    im, d = card(1240, 530, "#d6d8c6", 6); d.rectangle((26, 26, 1214, 504), outline="#3d4b42", width=8); d.rectangle((44, 44, 1196, 486), outline="#3d4b42", width=2); [d.ellipse((620 - 210 + k*9, 265 - 190 + k*8, 620 + 210 - k*9, 265 + 190 - k*8), outline="#5d6b61", width=2) for k in range(9)]; T(d, 620, 268, "1", U, 260, "#26382f"); [T(d, x, y, "1", U, 110, "#26382f") for x in (120, 1120) for y in (120, 410)]; T(d, 260, 265, "ONE", U, 72, "#3d4b42"); T(d, 970, 265, "DOLLAR", U, 56, "#3d4b42"); fin("pp_dollar", im, 48, .014)
    im, d = card(1000, 640, INK, 50); d.rounded_rectangle((90, 210, 250, 330), 18, fill=MANILA); [d.line((90, 210 + 30*k, 250, 210 + 30*k), fill="#a9854f", width=4) for k in range(1, 4)]; T(d, 90, 460, "0000 0000 0000 0000", C, 72, PAPER, "lm"); T(d, 900, 110, "REWARDS", U, 78, GREEN, "rm"); [d.arc((800 - k*26, 270 - k*26, 860 + k*26, 330 + k*26), -45, 45, fill=PAPER, width=9) for k in range(1, 4)]; fin("pp_card", im, 49, .01)
    im, d = card(420, 250, "#dfe5e0", 18); d.rounded_rectangle((22, 22, 398, 228), 8, fill="#c4cdc6"); T(d, 210, 125, "$", U, 180, "#1d2a24"); fin("pp_eshelf", im, 50, .006)
    # a gummed strip, a calendar leaf
    for k in range(5): im, d = card(560, 640, PAPER, 12); d.rounded_rectangle((0, 0, 559, 170), 12, fill="#26382f"); d.rectangle((0, 100, 559, 170), fill="#26382f"); T(d, 280, 88, "WEEK", B, 110, PAPER); T(d, 280, 410, str(k+1), U, 330); fin(f"pp_week{k+1}", im, 51+k)
    im, d = card(1400, 330, "#0c7f47", 0); d.rectangle((22, 22, 1378, 308), outline=PAPER, width=6); T(d, 700, 170, "GREEN STAMPS", U, 138, PAPER); fin("pp_banner", im, 57, .03); im, d = card(1400, 330, "#4a5a52", 0); d.rectangle((22, 22, 1378, 308), outline=PAPER, width=6); T(d, 700, 170, "TRADING STAMPS", U, 116, PAPER); fin("pp_banner2", im, 58, .03)

# ---------- the Supreme Court's own page ----------
if want("sc"):
    import pypdfium2 as pdf
    pg = pdf.PdfDocument(HERE + "/../assets/raw/usrep405233.pdf")[3]; a = pg.render(scale=1500/pg.get_width()).to_numpy(); g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype("f4")/255 if a.ndim == 3 and a.shape[2] == 3 else a[..., 0].astype("f4")/255; save("sc_page", print_on(np.dstack([duo(g, INK, "#f0ead9", .15, .97), np.ones(g.shape, "f4")]), 61, .016)); tp = pg.get_textpage(); s = tp.get_text_range(); k = [i for i in range(len(s)) if s.startswith("gifts", i)]; W, Hh = pg.get_width(), pg.get_height(); print("gifts at", [[round(v, 4) for v in (tp.get_charbox(i-1)[0]/W, 1 - tp.get_charbox(i-1)[3]/Hh, tp.get_charbox(i+5)[2]/W, 1 - tp.get_charbox(i)[1]/Hh)] for i in k], "aspect", Hh/W)

# ---------- map of the states (outline data: public domain, US Census via PublicaMundi) ----------
if want("map"):
    import json
    J = json.load(open(HERE + "/../assets/raw/us-states.json"))["features"]; r = math.radians; p1, p2, p0, l0 = r(29.5), r(45.5), r(37.5), r(-96); n = (math.sin(p1) + math.sin(p2))/2; cc = math.cos(p1)**2 + 2*n*math.sin(p1); r0 = math.sqrt(cc - 2*n*math.sin(p0))/n
    def pr(lon, lat): q = math.sqrt(cc - 2*n*math.sin(r(lat)))/n; th = n*(r(lon) - l0); return q*math.sin(th), r0 - q*math.cos(th)
    W, Hh = 2200, 1400; S = 2050/.78; pt = lambda lon, lat: (W/2 + pr(lon, lat)[0]*S + 10, Hh/2 - pr(lon, lat)[1]*S - 20); WEST = {"Washington", "Oregon", "California", "Nevada", "Idaho", "Montana", "Wyoming", "Utah", "Colorado", "Arizona", "New Mexico"}
    for name, pick, fill in (("map_east", lambda s: s not in WEST, "#cfc6ac"), ("map_west", lambda s: s in WEST, "#cfc6ac")):
        im = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for f in J:
            s = f["properties"]["name"]
            if s in ("Alaska", "Hawaii", "Puerto Rico") or not pick(s): continue
            G_ = f["geometry"]; 
            for poly in (G_["coordinates"] if G_["type"] == "MultiPolygon" else [G_["coordinates"]]): q = [pt(*c) for c in poly[0]]; d.polygon(q, fill=fill); d.line(q + q[:1], fill="#efe8d8", width=5)
        save(name, print_on(pil(im), 62, .02))
    print({c: tuple(round(v, 4) for v in ((pt(*ll)[0]/W, pt(*ll)[1]/Hh))) for c, ll in dict(Detroit=(-83.05, 42.33), Albuquerque=(-106.65, 35.08), Indianapolis=(-86.16, 39.77), Denver=(-104.99, 39.74), Anaheim=(-117.91, 33.84), NewYork=(-74.0, 40.71)).items()})

# ---------- 3D props: trimmed to their edge, so 'stands on the floor' is exact ----------
if want("p_"):
    for f in sorted(glob.glob(R3D + "/*.png")):
        n = os.path.basename(f)[:-4]; a = cv2.imread(f, -1).astype("f4"); a /= 65535. if a.max() > 255 else 255.; a = trim(a, 1); lift = {"pot": 1.22, "cup": 1.35, "crate": 1.15, "bread": 1.08, "reader": 1.25, "reader_on": 1.25}.get(n, 1.12); a[..., :3] = np.clip(a[..., :3]*lift, 0, 1)**.94; save("p_" + n, a)

# ---------- small scenery, drawn: houses, shops, plate, road, shelf, light ----------
if want("ex_cream"):
    W, Hh = 900, 170; im, d = card(W, Hh, "#e9e1cd", 6); [d.line((0, y, W, y), fill=("#cfc5ad" if y % 3 else "#dcd3bd"), width=1) for y in range(16, Hh-16, 3)]; d.rounded_rectangle((0, 0, W-1, 17), 6, fill="#0c7f47"); d.rounded_rectangle((0, Hh-18, W-1, Hh-1), 6, fill="#0a6d3d"); d.rectangle((0, 0, 26, Hh), fill="#0b7743"); a = print_on(pil(im), 70, .02); a[..., :3] *= np.linspace(1.06, .86, Hh, dtype="f4")[:, None, None]; save("ex_bookedge", a)
    for v in range(3):
        w, h = 420, 460; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); wall = ("#e9e1cf", "#d9cba8", "#c3ccc2")[v]; roof = ("#3d4f46", "#5b6a61", "#26382f")[v]; d.rectangle((40, 190, 380, 458), fill=wall)
        if v == 1: d.polygon([(14, 200), (100, 60), (320, 60), (406, 200)], fill=roof)
        else: d.polygon([(14, 200), (210, 30 + v*12), (406, 200)], fill=roof)
        d.rectangle((292, 40 + 20*(v == 1), 336, 140), fill=roof); d.rectangle((250, 300, 330, 458), fill="#4c5a52"); d.ellipse((312, 378, 322, 388), fill=wall); fin(f"ex_house{v}", im, 71 + v, .016)
    im = Image.new("RGBA", (150, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((4, 4, 145, 145), fill="#ffffff"); d.line((75, 0, 75, 150), fill="#8a9189", width=9); d.line((0, 75, 150, 75), fill="#8a9189", width=9); d.rectangle((2, 2, 147, 147), outline="#8a9189", width=9); save("ex_window", pil(im))
    w, h = 520, 460; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((20, 40, 500, 458), fill="#ffffff"); d.rectangle((0, 24, 520, 62), fill="#c9c9c4"); d.rectangle((50, 230, 220, 420), fill="#7d8580"); d.rectangle((300, 230, 470, 420), fill="#7d8580"); d.rectangle((226, 230, 294, 458), fill="#5c645f")
    for i in range(8): d.polygon([(28 + i*58, 150), (28 + (i+1)*58, 150), (28 + (i+1)*58 + (i-3)*3, 215), (28 + i*58 + (i-4)*3, 215)], fill="#e4e4de" if i % 2 else "#a4aba5")
    d.rounded_rectangle((90, 78, 430, 136), 8, fill="#5c645f"); T(d, 260, 108, "MARKET", B, 50, "#ffffff"); fin("ex_shop", im, 75, .012)
    im = Image.new("RGBA", (1400, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, 1399, 300), fill="#cfd4cb"); d.ellipse((0, 0, 1399, 276), fill="#eef0e8"); d.ellipse((170, 36, 1230, 226), fill="#dfe3da"); d.ellipse((190, 46, 1210, 226), fill="#eceee6"); fin("ex_plate", im, 76, .01)
    rng = np.random.default_rng(5); a = np.dstack([np.broadcast_to(H("#5b655f"), (1600, 1600, 3)).copy(), np.ones((1600, 1600), "f4")]); a[..., :3] += (nz(1600, 1600, .8, 8)*.035 + nz(1600, 1600, 60, 9)*.018)[..., None]; [a.__setitem__((slice(y, y + 130), slice(780, 820), slice(0, 3)), a[y:y+130, 780:820, :3]*.2 + H("#e9e1cd")*.8) for y in range(40, 1600, 260)]; a[:, :60, :3] = a[:, :60, :3]*.2 + H("#c7c4b4")*.8; a[:, -60:, :3] = a[:, -60:, :3]*.2 + H("#c7c4b4")*.8; save("ex_road", a, 88)
    a = np.dstack([np.broadcast_to(H("#d8cdb4"), (260, 2400, 3)).copy(), np.ones((260, 2400), "f4")]); g = cv2.GaussianBlur(np.random.default_rng(6).standard_normal((260, 2400)).astype("f4"), (0, 0), sigmaX=90, sigmaY=1.2); a[..., :3] *= (1 + g/g.std()*.045)[..., None]; a[:14, :, :3] *= 1.12; a[-40:, :, :3] *= .72; save("ex_plank", np.clip(a, 0, 1), 90)
    for n, base in (("ex_desk", "#31443b"), ("ex_wood", "#8d6b42"), ("ex_counter", "#c9b78f")):
        a = np.dstack([np.broadcast_to(H(base), (1400, 1400, 3)).copy(), np.ones((1400, 1400), "f4")]); g = cv2.GaussianBlur(np.random.default_rng(len(n)).standard_normal((1400, 1400)).astype("f4"), (0, 0), sigmaX=1.4 if n != "ex_desk" else 2, sigmaY=130 if n != "ex_desk" else 2); a[..., :3] *= (1 + g/g.std()*(.07 if n != "ex_desk" else .035))[..., None]; y, x = np.mgrid[0:1400, 0:1400].astype("f4"); [a.__setitem__((slice(None), slice(k*350, k*350 + 5), slice(0, 3)), a[:, k*350:k*350+5, :3]*.55) for k in range(1, 4)] if n != "ex_desk" else None; save(n, np.clip(a, 0, 1), 88)
    # ledger paper
    a = np.dstack([np.broadcast_to(H("#ece7d6"), (2200, 1500, 3)).copy(), np.ones((2200, 1500), "f4")]); [a.__setitem__((slice(y, y + 3), slice(None), slice(0, 3)), a[y:y+3, :, :3]*.2 + H("#a9c3b2")*.8) for y in range(60, 2200, 62)]; [a.__setitem__((slice(None), slice(x, x + 4), slice(0, 3)), a[:, x:x+4, :3]*.3 + H("#c98f7f")*.7) for x in (190, 200, 1090, 1290)]; save("ex_ledger", print_on(a, 77, .016), 90)
    for n, c in (("ex_cream", "#e6dcc4"), ("ex_kraft", "#c09a63"), ("ex_cool", "#d5dcd8"), ("ex_night", "#0e1a15"), ("ex_dim", "#2a3831")):
        a = np.dstack([np.broadcast_to(H(c), (1800, 1200, 3)).copy(), np.ones((1800, 1200), "f4")]); y, x = np.mgrid[-1:1:1800j, -1:1:1200j].astype("f4"); a[..., :3] *= (1.10 - .34*np.clip(np.hypot(x + .25, (y + .35)*.9), 0, 1.5))[..., None]; k = {"ex_kraft": .05, "ex_night": .010}.get(n, .022); a[..., :3] += (nz(1800, 1200, 1.1, 78)*.5*k + nz(1800, 1200, 70, 79)*.32*k)[..., None]; save(n, np.clip(a, 0, 1), 92)
    y = np.linspace(0, 1, 1800, dtype="f4")[:, None, None]
    def grad(n, stops):
        xs = [s[0] for s in stops]; c = np.stack([np.interp(y[:, 0, 0], xs, [H(s[1])[k] for s in stops]) for k in range(3)], -1)[:, None]; a = np.dstack([np.repeat(c, 900, 1), np.ones((1800, 900))]).astype("f4"); a[..., :3] += (nz(1800, 900, 1., 80)*.008 + nz(1800, 900, 70, 81)*.012)[..., None]; save(n, np.clip(a, 0, 1), 94)
    grad("ex_sky", [(0, "#8fa79c"), (.55, "#cfd6c6"), (1, "#eee6d0")]); grad("ex_dusk", [(0, "#101c1c"), (.45, "#24353a"), (.75, "#6b5a4d"), (1, "#c4834a")])
    # soft cloud
    q = nz(500, 1100, 40, 82)*.5 + nz(500, 1100, 14, 83)*.22; y, x = np.mgrid[-1:1:500j, -1:1:1100j]; m = np.clip((1 - np.hypot(x, y*1.15))*2.2 + q*.42 - .55, 0, 1).astype("f4"); m = m*m*(3 - 2*m); save("ex_cloud", np.dstack([np.full((500, 1100, 3), .97, "f4"), m*np.clip((1 - np.hypot(x, y))*4, 0, 1).astype("f4")]))
    # window light on a wall
    im = Image.new("L", (900, 1200), 0); d = ImageDraw.Draw(im); [d.polygon([(90 + c*250, 60 + r*270 + c*40), (300 + c*250, 60 + r*270 + (c+.84)*40), (300 + c*250, 290 + r*270 + (c+.84)*40), (90 + c*250, 290 + r*270 + c*40)], fill=255) for r in range(4) for c in range(3)]; g = cv2.GaussianBlur(np.asarray(im, "f4")/255, (0, 0), 14); save("ex_winlight", np.dstack([np.broadcast_to(H("#fff2d2"), (1200, 900, 3)), g]))
    # torn paper scrap and a blurred green stamp corner for the foreground are made from existing pieces

# ---------- fire: 36 frames that loop ----------
if want("fire"):
    N, w, h = 36, 300, 420; rng = np.random.default_rng(9); P = 420
    def per(bx, by, s): g = np.random.default_rng(s).standard_normal((P, w + 160)).astype("f4"); g = np.vstack([g, g, g]); g = cv2.GaussianBlur(g, (0, 0), sigmaX=bx, sigmaY=by)[P:2*P]; return g/g.std()
    n1, n2, n3 = per(26, 44, 1), per(12, 20, 2), per(5, 9, 3); y, x = np.mgrid[0:h, 0:w].astype("f4"); u = (x/w - .5)*2; v = 1 - y/h
    for f in range(N):
        k = f/N; s1 = np.roll(n1, -int(k*P), 0)[:h, 80:80+w]; s2 = np.roll(n2, -int(2*k*P), 0)[:h, 40:40+w]; s3 = np.roll(n3, -int(3*k*P), 0)[:h, 60:60+w]; sway = (s1*.16)*v; r = np.abs(u + sway)/(.74*(1 - v)**.55*(1 - .25*(1 - v)**6) + 1e-3); q = 1.12 - r**1.6 - v*.55 + (s1*.16 + s2*.17 + s3*.08)*(.25 + v); q *= np.clip(v*14, 0, 1); a = np.clip(q*1.5, 0, 1); a = a*a*(3 - 2*a); c = np.stack([np.interp(q, [0, .25, .5, .8, 1.1], z) for z in ([.02, .06, .16, .45, .80], [.10, .26, .55, .86, .96], [.45, .88, 1., 1., 1.])], -1); save(f"fire{f:02d}", np.dstack([c, a]).astype("f4"), 86)
