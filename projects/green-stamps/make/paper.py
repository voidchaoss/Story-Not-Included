"""Everything with words on it: photographed old paper, card and tags, lettered in the four fonts of the reference and nothing else.
These are title cards and labels, not copies of real documents. Titles, numbers and dates of reports are the reports' own."""
import os, sys; ARG = sys.argv[1:]; sys.argv = ["x", "none"]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuts import *
from PIL import Image, ImageDraw, ImageFont
FD = H + "/../../.claude/skills/video-production-workflow/assets/fonts/"; FT = dict(hero="Anton-Regular", voice="VoiceSerif-600i", info="InterTight-800", mono="RobotoMono-500"); ft = lambda r, s: ImageFont.truetype(FD + FT[r] + ".ttf", int(s))
INK, CREAM, RED = "#10131a", "#f6ecd9", "#dc2f1c"; TAGP = "smithsonian_ld1-1643399842277-1643399842331-0.jpg"; _P = {}
def stock(w, h, col, seed=1, k=1.):                                                    # a piece of the photographed sheet, coloured
    if "p" not in _P: a = rd(PAP)[500:3500, 700:5200]; _P["p"] = np.clip(flat(a, 200), .82, 1.10)
    a = _P["p"]; g = np.random.default_rng(seed); s = max(1., w/2400, h/2800); hh, ww = int(h/s), int(w/s); y, x = int(g.integers(0, a.shape[0] - hh)), int(g.integers(0, a.shape[1] - ww)); q = a[y:y+hh, x:x+ww]; q = cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC) if s > 1 else q; q = q[:, ::-1] if seed % 2 else q; return hexb(col)*(1 + (q - 1)*k)[..., None]
class Page:
    def __init__(s, w, h, col="#efe5cf", seed=1, base=None, src=PAP, mask=None): s.w, s.h, s.seed, s.src = w, h, seed, src; s.c = stock(w, h, col, seed) if base is None else base; s.m = mask; s.L = []
    def t(s, x, y, txt, role="hero", z=100, c=INK, a="mm", mx=.86):                       # x, y in pixels; shrinks to fit
        txt = txt.upper() if role in ("hero", "info") else txt; im = Image.new("L", (s.w, s.h)); d = ImageDraw.Draw(im); L = d.textlength(txt, font=ft(role, z)); z = z*min(1, mx*s.w/max(L, 1)); d.text((x, y), txt, font=ft(role, z), fill=255, anchor=a); s.L.append((np.asarray(im, "f4")/255, c)); return s
    def r(s, x0, y0, x1, y1, c=INK, w=0): im = Image.new("L", (s.w, s.h)); ImageDraw.Draw(im).rectangle((x0, y0, x1, y1), outline=255 if w else None, width=w, fill=None if w else 255); s.L.append((np.asarray(im, "f4")/255, c)); return s
    def save(s, n, edge="cut", kind="scan", amp=4, rim=9):
        g = np.random.default_rng(s.seed + 50); c = s.c.copy(); wear = np.clip(1.05 - .20*np.abs(smooth(g.standard_normal((s.h, s.w)).astype("f4"), 2.2))*4, .72, 1)
        for m, col in s.L: a = (m*wear)[..., None]*.95; c = c*(1 - a) + (hexb(col)*(.92 + .08*lum(s.c)[..., None]))*a
        if s.m is not None: q = np.dstack([c, s.m])
        elif edge == "torn": q = torn(c, 0, s.seed, amp, rim)
        else:
            yy, xx = np.mgrid[:s.h, :s.w].astype("f4"); d = np.minimum(np.minimum(xx, s.w - 1 - xx), np.minimum(yy, s.h - 1 - yy)); n1 = smooth(g.standard_normal((s.h, s.w)).astype("f4"), 8)*12; q = np.dstack([c*(1 - .10*np.exp(-d/22))[..., None], np.clip((d - 2 - np.abs(n1))/1.6, 0, 1)])
        save(n, q, s.src, 92, kind)
def tagpage(seed=1, w=900):                                                             # the museum's paper tag, hung from its own hole
    if "t" not in _P: a = np.rot90(cutf("r_tag2"), -1).copy(); l = lum(a)[..., None]; c = l + (a[..., :3] - l)*.62; c = c*1.42 + .03; _P["t"] = rs(np.dstack([np.clip(c, 0, 1), a[..., 3]]), w=w)
    a = _P["t"]; return Page(a.shape[1], a.shape[0], seed=seed, base=a[..., :3].copy(), src=TAGP, mask=a[..., 3])
def go(n): return not ARG or any(n.startswith(a) for a in ARG)
if go("tag"):
    p = tagpage(); W_, H_ = p.w, p.h; print("tag", W_, H_); C_ = W_*.50
    p.save("pp_tag_blank", kind="photo")
    tagpage().t(C_, H_*.50, "gifts", "voice", 400, RED).t(C_, H_*.74, "from the", "info", 84).t(C_, H_*.82, "stamp company", "info", 84).save("pp_tag_gift", kind="photo")
    tagpage().t(C_, H_*.30, "shop price", "info", 92).t(C_, H_*.41, "about", "voice", 170).t(C_, H_*.68, "$3", "hero", 520).save("pp_tag_3", kind="photo"); tagpage().t(C_, H_*.55, "¢", "hero", 760).save("pp_tag_cent", kind="photo"); tagpage().t(C_, H_*.42, "paid by", "info", 120).t(C_, H_*.62, "the store", "voice", 260, RED).save("pp_tag_store", kind="photo")
if go("shelf"):
    for i, s in enumerate(("29", "43", "59", "37", "45", "25", "39", "35", "51", "23")): Page(420, 250, "#f4ecd8", 10 + i).t(210, 128, s + "¢", "hero", 190).save(f"pp_shelf{i}")
    Page(420, 250, "#f4ecd8", 19).save("pp_shelfblank")
if go("doc"):
    p = Page(1000, 1500, "#f1e8d4", 23); p.t(500, 190, "BILL", "hero", 250).r(90, 330, 910, 338).t(90, 430, "TO", "mono", 66, a="lm").t(910, 430, "THE STORE", "mono", 66, a="rm").t(90, 560, "1,200 STAMPS", "mono", 66, a="lm").t(910, 560, "$2.65", "mono", 66, a="rm").r(90, 670, 910, 673).t(500, 930, "$2.65", "hero", 330).t(500, 1230, "a book", "voice", 230, RED).save("pp_bill")
    def report(n, top, title, foot, seed, col="#e9e0cb"):
        p = Page(1100, 1500, col, seed).r(56, 56, 1044, 1444, w=6).t(550, 180, top[0], "info", 58)
        if len(top) > 1: p.t(550, 262, top[1], "mono", 46)
        y = 470
        for s, z, r in title: y += z*.62; p.t(550, y, s, r, z); y += z*.62
        p.r(300, 1160, 800, 1166); [p.t(550, 1245 + i*78, s, "mono", 50) for i, s in enumerate(foot)]; p.save(n)
    USDA = "U.S. DEPARTMENT OF AGRICULTURE"
    report("pp_rep295", (USDA, "Marketing Research Report No. 295"), [("TRADING", 180, "hero"), ("STAMPS", 180, "hero"), ("and Their Impact", 100, "voice"), ("on Food Prices", 100, "voice")], ["December 1958"], 31)
    report("pp_rep147", (USDA, "Marketing Research Report No. 147"), [("DO TRADING", 180, "hero"), ("STAMPS", 180, "hero"), ("Affect Food Costs?", 104, "voice")], ["January 1957"], 32, "#e2dcc8"); report("pp_rep169", (USDA, "Marketing Research Report No. 169"), [("TRADING", 180, "hero"), ("STAMPS", 180, "hero"), ("and the Consumer's", 100, "voice"), ("Food Bill", 100, "voice")], ["May 1957"], 33)
    report("pp_repnm", ("UNIVERSITY OF NEW MEXICO",), [("A study of", 130, "voice"), ("WESTERN", 190, "hero"), ("RETAILERS", 170, "hero")], ["as reported by Time, 1955"], 34, "#ddcfae"); report("pp_repnber", ("NATIONAL BUREAU OF ECONOMIC RESEARCH", "Working Paper 35067"), [("WHO PAYS", 190, "hero"), ("for", 120, "voice"), ("PAYMENTS?", 180, "hero")], ["Egan, Matvos, Seru, Wang, Yao", "April 2026"], 35, "#efece4")
    p = Page(1290, 1840, "#efe6d0", 36).t(645, 200, "NOTICE", "hero", 210).r(130, 340, 1160, 347)
    for i, s in enumerate(("The only right", "which you acquire", "in said stamps is", "to paste them in", "books like this and", "present them to us", "for redemption.")): p.t(130, 500 + i*150, s, "mono", 88, a="lm")
    p.t(645, 1660, "quoted by the", "info", 56).t(645, 1735, "U.S. Supreme Court, 1972", "info", 56).save("pp_notice")
    NEWS = "news_sidney_herald_1955-05-12.jpg"
    Page(1300, 1150, "#ddd6c4", 37).t(650, 330, "DOWN GO", "hero", 400).t(650, 780, "PRICES", "hero", 470).save("pp_news", "torn", amp=9, rim=12); Page(1250, 860, "#ddd6c4", 38).t(625, 165, "Stick to your", "voice", 180).t(625, 430, "COOKING", "hero", 270).t(625, 690, "and let us decide prices", "voice", 130).save("pp_quote", "torn", amp=9, rim=12)
    for i, (a_, b_, col, ic) in enumerate((("LOWER", "PRICES", "#efe5cf", INK), ("BOY-", "COTT", "#d92f1c", CREAM), ("DOWN WITH", "PRICES", "#efe5cf", INK))): Page(900, 680, col, 40 + i).t(450, 210, a_, "hero", (260, 290, 190)[i], ic).t(450, 485, b_, "hero", (250, 290, 250)[i], ic).save(f"pp_sign{i}")
    yy, xx = np.mgrid[:520, :520]; m = np.clip(256 - np.hypot(xx - 259.5, yy - 259.5), 0, 1).astype("f4"); Page(520, 520, "#d92f1c", 43, mask=m).t(260, 205, "new", "voice", 150, CREAM).t(260, 330, "PRICE", "hero", 150, CREAM, mx=.7).save("pp_sticker")
    p = Page(1100, 780, "#c9a56c", 44); p.r(0, 96, 1100, 102, "#8f6d3c").t(60, 50, "COURT", "info", 62, a="lm").t(550, 380, "S&H", "hero", 300).t(550, 630, "against a merchant", "voice", 118).save("pp_folder")
    p = Page(760, 520, "#efe5cf", 45).r(20, 20, 740, 500, w=6).t(380, 92, "BINGO", "hero", 110); [p.r(70 + c*125, 165 + r*105, 180 + c*125, 257 + r*105, w=4) for r in range(3) for c in range(5)]; p.save("pp_bingo"); Page(760, 480, "#e2cfa6", 46).r(20, 20, 740, 460, w=6).t(380, 240, "GAME CARD", "hero", 220).save("pp_game")
    p = Page(700, 460, "#efe5cf", 47).t(350, 110, "do you want stamps?", "info", 64); [p.r(90 + k*330, 230, 170 + k*330, 310, w=8).t(190 + k*330, 270, s, "hero", 110, a="lm") for k, s in enumerate(("YES", "NO"))]; p.save("pp_survey")
    for k in range(5): Page(560, 640, "#f1e8d4", 51 + k).r(0, 0, 560, 170, "#d92f1c" if k == 4 else INK).t(280, 88, "WEEK", "info", 104, CREAM).t(280, 400, str(k + 1), "hero", 400).save(f"pp_week{k+1}")
    Page(1400, 330, "#d92f1c", 57).t(700, 168, "WE GIVE STAMPS", "hero", 215, CREAM).save("pp_banner"); Page(1400, 330, "#efe5cf", 58).t(700, 168, "TRADING STAMPS", "hero", 215).save("pp_banner2"); Page(900, 1955, "#ded5c2", 22).save("pp_receipt_back"); Page(420, 250, "#f6f3ea", 59).t(210, 128, "$", "hero", 200).save("pp_eshelf")
    for i, (n, a_, b_) in enumerate((("blue", "BLUE CHIP", "stamps"), ("gold", "GOLD BELL", "stamps"), ("plaid", "PLAID", "stamps"))): Page(700, 460, ("#2f5f96", "#d3a83c", "#efe5cf")[i], 60 + i).t(350, 190, a_, "hero", 190, (CREAM, INK, RED)[i]).t(350, 370, b_, "voice", 130, (CREAM, INK, INK)[i]).save("st_" + n, "torn")
if go("st"):                                                                             # three real registrations from the US Patent Office, 1904 and 1907; and real Top Value stamps
    for n, f in (("eagle", "loc_2026687451.tif"), ("lion", "loc_2024653439.tif"), ("crown", "loc_2024652679.tif")): a = rd(f); h, w = a.shape[:2]; save("doc_" + n, rs(a, w=900), f, kind="scan")
if go("map"):
    import json, math
    J = json.load(open(RAW + "us-states.json"))["features"]; r = math.radians; p1, p2, p0, l0 = r(29.5), r(45.5), r(37.5), r(-96); n = (math.sin(p1) + math.sin(p2))/2; cc = math.cos(p1)**2 + 2*n*math.sin(p1); r0 = math.sqrt(cc - 2*n*math.sin(p0))/n
    def pr(lon, lat): q = math.sqrt(cc - 2*n*math.sin(r(lat)))/n; th = n*(r(lon) - l0); return q*math.sin(th), r0 - q*math.cos(th)
    W, Hh = 2200, 1400; S = 2050/.78; pt = lambda lon, lat: (W/2 + pr(lon, lat)[0]*S + 10, Hh/2 - pr(lon, lat)[1]*S - 20); WEST = {"Washington", "Oregon", "California", "Nevada", "Idaho", "Montana", "Wyoming", "Utah", "Colorado", "Arizona", "New Mexico"}; base = stock(W, Hh, "#d8ccb2", 62)
    for name, pick in (("map_east", lambda s: s not in WEST), ("map_west", lambda s: s in WEST)):
        im = Image.new("L", (W, Hh)); d = ImageDraw.Draw(im); im2 = Image.new("L", (W, Hh)); d2 = ImageDraw.Draw(im2)
        for f in J:
            if f["properties"]["name"] in ("Alaska", "Hawaii", "Puerto Rico") or not pick(f["properties"]["name"]): continue
            G_ = f["geometry"]
            for poly in (G_["coordinates"] if G_["type"] == "MultiPolygon" else [G_["coordinates"]]): q = [pt(*c) for c in poly[0]]; d.polygon(q, fill=255); d2.line(q + q[:1], fill=255, width=4)
        m, e = np.asarray(im, "f4")/255, np.asarray(im2, "f4")[..., None]/255*.55; save(name, np.dstack([base*(1 - e) + hexb("#f6ecd9")*e, smooth(m, 1)]), PAP, kind="scan")
if go("court"):
    import pypdfium2 as pdf
    pg = pdf.PdfDocument(RAW + "usrep405233.pdf")[3]; a = pg.render(scale=1500/pg.get_width()).to_numpy()[..., :3].astype("f4")/255; g = lum(a); b = stock(g.shape[1], g.shape[0], "#f1e8d4", 61); save("sc_page", b*np.clip(g[..., None], .08, 1), ["usrep405233.pdf"], kind="scan"); a = cv2.imread("/tmp/claude-0/s/392204559549/scratchpad/court.png").astype("f4")/255; h, w = a.shape[:2]; save("ph_court", np.clip(bw(a, 0)*1.05, 0, 1), "loc_2011636057.jpg")
if go("bk_cover"):                                                                       # a worn cloth cover with a paper label of our own
    a = cutf("bk_cover0"); h, w = a.shape[:2]; p = Page(860, 400, "#efe5cf", 71).t(430, 196, "STAMP BOOK", "hero", 250, mx=.80); c = p.c.copy()
    for m, col in p.L: c = c*(1 - m[..., None]*.93) + hexb(col)*m[..., None]*.93
    q = torn(c, 0, 9, 5, 7); H_, W_ = q.shape[:2]; y0, x0 = int(h*.56 - H_/2), int(w*.5 - W_/2); sh = np.zeros((h, w), "f4"); sh[y0+10:y0+10+H_, x0-6:x0-6+W_] = q[..., 3]; a[..., :3] *= 1 - .45*smooth(sh, 9)[..., None]; k = q[..., 3:]; a[y0:y0+H_, x0:x0+W_, :3] = a[y0:y0+H_, x0:x0+W_, :3]*(1 - k) + q[..., :3]*k; save("bk_cover", a, ["smithsonian_ld1-1643398738600-1643398747521-0.jpg", PAP], kind="photo")
