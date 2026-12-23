"""Chapter 1, 0 to 60.7 s: the free coffee pot, the stamps, the book, the company, the question."""
from common import *
C = [5.2, 13.2, 36.5, 43.2, 56.2]
T1, T2, T3, T4, T5 = Through(C[0], 1.3), Through(C[1], 1.3), Through(C[2], 1.2), Through(C[3], 1.5), Through(C[4], 1.5)
def build():
    label("l_1966", "In 1966", seed=3); label("l_book", "1 full book", seed=4); label("l_4", "4 books", stock="red", seed=5); label("l_sh", "Sperry and Hutchinson", seed=6); label("l_q", "Worth: $ ?", role="hero", seed=7); label("l_shop", "of shopping", seed=8); label("l_goods", "of goods", seed=9); label("l_cons", "of American consumers", seed=11)

def s1(S, t):
    """The pot fills the frame, the camera pulls back, FREE stands behind it, then everything travels to the shelves."""
    go = 16 * T1.out(t); u = ez(t, -.7, 3.0); d = zoom(6.6, 18, u) + drift(t, 3, .25)
    S.camera(Cam(go + mix(.4, 0, u) + drift(t, 1, .16), mix(1.7, 0, u) + drift(t, 2, .12), d, 0, 0, Track((-.7, -5), (2.3, 0), (5.4, 1.5))(t), focus=.2, ap=.42))
    cover(S, "bg_gifts", -12, 20, x=9.5, y=-3, travel=14, blur=6, tint=(.26, .36, .30)); glow(S, 0, 1, -8, 20, "#cfe0b8", .20)
    line(S, t, "free", "hero", 10.0, 0, 2.55, -3.2, wt(0, "free") - .55, key=True)
    tag(S, t, "l_1966", -2.6, 6.9, .6, 3.6, wt(0, "1966") - .35, rz=-4)
    S.quad(tex("pot"), 0, -1.9 + ez(t, -.8, 2.4, -.5, 0), 0, w=5.7, r=(0, 0, drift(t, 4, 1.4, 11)), shadow=(.5, -.4, 34, .6, -1.4))
    S.quad(tex("glow"), .1, -6.4, -.3, w=8, h=1.3, tint=(0, 0, 0), op=.75)
    for i, (x, y, z, w, r) in enumerate([(-6.4, -5.2, 5.5, 3.0, 18), (6.6, 4.4, 5, 2.4, -24), (5.4, -7.0, 6.5, 2.6, 30)]): S.quad(tex("stamp"), x + ez(t, .3, 4, 0, -.6, GLIDE), y + drift(t, i, .3), z, w=w, r=(10, 14, r + drift(t, i + 3, 6, 9)), blur=9, tint=(.8, .8, .8))
    dust(S, t, -10, 26, n=30)

def s2(S, t):
    """Down the aisle: what you had to spend first, and what that is today."""
    inn = 16 * T1.inn(t); X = inn + ez(t, 8.6, 1.6, 0, 13.5); dn = -15 * T2.out(t)
    S.camera(Cam(X + drift(t, 5, .16) + ez(t, 5.8, 3, 0, .5, GLIDE), dn + drift(t, 6, .12), 18 - ez(t, 6.0, 2.6, 0, 1.3) + ez(t, 8.7, 1.4, 0, 1.3) - ez(t, 11.0, 2.4, 0, 1.0), 0, Track((5, -3), (6.8, 0), (8.8, 0), (9.5, -4), (10.6, 0))(t), T1.inn(t) * -2, focus=-.6, ap=.4))
    cover(S, "bg_cans", -7, 18, x=1, travel=11, up=5, blur=2.2, tint=(.42, .50, .44)); S.quad(tex("bg_soup_f"), 15.2, -1, -6.4, w=29, blur=1.4, tint=(.45, .53, .47))
    line(S, t, "first, spend", "info", 6.2, 1.0, 6.25, -2.4, wt(1, "spend") - .5); roll(S, t, "$480", "hero", 9.0, .6, 1.75, -2.6, wt(1, "four") - .35, 1.25)
    S.quad(tex("coat"), -2.6, -4.1, 0, w=6.9, r=(0, 0, drift(t, 8, .7)), shadow=SH)
    line(S, t, "in today's money", "voice", 8.8, 13.7, 5.7, -1.6, wt(2, "today's") - .35); roll(S, t, "$5,000", "hero", 10.0, 13.6, 1.05, -2.6, wt(2, "five") - .5, 1.2, key=True); line(S, t, "about", "info", 3.0, 10.9, 4.9, -2.4, wt(2, "about") - .3)
    S.quad(tex("blond"), 14.1, -4.5, 0, w=9.6, shadow=SH)
    for i, x in enumerate((5.6, 7.9, 22)): S.quad(tex("coat"), x, -7.5, 6.2, w=5.0, tint=(.12, .16, .14), blur=16) if i == 0 else None
    dust(S, t, -8, 24, n=26, seed=2)

PG = lambda k: ((k % 4 - 1.5) * 2.66, (2.5 - k // 4) * 3.45); PW = 2.5; K0 = 9; Z0 = 1.92; X0, Y0 = PG(K0); SX, SY = X0 + cell(0, PW)[0], Y0 + cell(0, PW)[1]
def s3(S, t):
    """At the till. Money goes over, one green stamp comes back and flies towards us."""
    inn = -15 * T2.inn(t) * -1; a = ez(t, 15.6, 2.0); b = ez(t, 18.1, 1.8)
    S.camera(Cam(mix(mix(.2, -.1, a), 1.45, b) + drift(t, 9, .14), 15 * -T2.inn(t) + mix(mix(0, -.6, a), -2.2, b) + drift(t, 10, .1), 18 - 3.6 * a - 3.4 * b, 0, Track((13, 4), (15, 0), (18, -3), (20, 0))(t), T2.inn(t) * 1.5, focus=mix(0, 1.6, b), ap=.38))
    cover(S, "bg_busy", -11, 19, x=1, up=9, blur=5, tint=(.33, .42, .36)); glow(S, 3, 4, -8, 17, op=.14)
    line(S, t, "10¢", "hero", 6.3, -1.3, 2.7, -3.4, wt(4, "ten") - .4, out=18.55)
    S.quad(tex("cashier"), 2.5, -3.0, -1.4, w=6.3, r=(0, 0, drift(t, 2, .5)), shadow=SH)
    p = ez(t, wt(3, "paid") - .35, 1.1); g = ez(t, wt(3, "paid") + .7, .5, e=SOFT); S.quad(tex("dollars"), mix(-2.6, 1.3, p), mix(-5.6, -2.7, p) + math.sin(p * math.pi) * 1.0, .5, w=2.7 * (1 - .35 * p), r=(0, 0, mix(-34, 14, p)), op=1 - g, shadow=SHS)
    S.quad(tex("shopper"), -3.5 - 1.9 * a - 3.6 * b, -4.0, 1.8, w=7.2, r=(0, 0, drift(t, 3, .6)), blur=3 * a + 8 * b, shadow=SH)
    dust(S, t, -8, 8, n=22, seed=3)
def bigstamp(S, t):
    """The one stamp that leaves the till, is turned over once and pressed into the first field. It carries the change of set."""
    u = ez(t, wt(4, "one") - .5, 1.5); q = ez(t, wt(5, "stuck") - .55, .95); f = math.sin(clamp((t - wt(5, "licked") + .25) / .9) * math.pi)
    return u, q, f
def s3b(S, t):
    """The stamp in front of the till, before the page comes up behind it."""
    u, q, f = bigstamp(S, t); k = 8.8 / Z0; up = (1 - ez(t, 19.75, .78, e=GLIDE)) * -17.5
    if up > -17.4:
        S.quad(S.white, 1.45, -2.2 + up - 1.5, .5, w=20, h=22, tint=hexc(GREEN), dof=False)
        for K in (K0 - 5, K0 - 4, K0 - 1, K0): S.quad(tex("page_empty" if K == K0 else "page_full"), 1.45 + (PG(K)[0] - SX) * k, -2.2 + (PG(K)[1] - SY) * k + up, 2.2 - (0 if K == K0 else (.2 + .02 * abs(K - K0)) * k), w=PW * k, r=(0, 0, 0 if K == K0 else (K % 3 - 1) * .7), shadow=(SHS[0] * k, SHS[1] * k, SHS[2], SHS[3], SHS[4] * k), dof=False)
    if u > 0: S.quad(tex("stamp"), mix(1.75, 1.45, u) + drift(t, 4, .05), mix(-2.6, -2.0, u) + math.sin(u * math.pi) * .8, mix(.6, 3.2, u), w=mix(.35, 3.5, u), r=(26 * f, 0, mix(-50, -5, u) + drift(t, 6, 1.6)), shadow=(.18, -.26, 20, .5, -.4), op=clamp(u * 6)); line(S, t, "one green stamp", "voice", 3.7, 1.45, -3.95, 3.4, wt(4, "little") - .3, out=20.35, height=.95)
def s4(S, t):
    """One stamp, one page, twenty-four pages, one book. Then what it cost, and what it bought."""
    u, q, f = bigstamp(S, t); z0 = Z0; a = ez(t, 22.7, 2.4, e=GLIDE); b = ez(t, 25.0, 1.3); c = ez(t, 26.5, 1.5); e = ez(t, 29.6, 1.5); g = ez(t, 32.8, 1.7); w = T3.out(t)
    x, y, d = mix(SX, 0, a), mix(SY, 0, a), zoom(z0, 19.5, a); d = mix(d, 17.4, b) + .5 * ez(t, 31.0, 1.8) ; x += .35 * e * (1 - g) + g * 14 + w * 8; y += -1.2 * e + 1.2 * g
    hs = 1 - ez(t, 20.6, 1.8); ks = Z0 / 8.8      # the hand-held sway of the shot before runs on into this one
    S.camera(Cam(x + mix(drift(t, 5, .1) * min(1, d / 18), drift(t, 9, .14) * ks, hs), y + mix(drift(t, 6, .1) * min(1, d / 18), drift(t, 10, .1) * ks, hs), d, 0, 0, Track((20.6, 0), (22.3, -5), (24.4, 2.5), (25.8, 0), (26.6, 0), (28, -1.2), (30.8, .8), (33, 0), (34.6, 0))(t), focus=0, ap=.34 * clamp(d / 10)))
    backdrop(S, "green", -6, 24, x=7, travel=22, extra=1.5); 
    if t > 22.6: S.quad(tex("bg_frozen_f"), 3, 1, -5.8, w=44, blur=8, tint=(.17, .26, .20)); S.quad(tex("bg_gifts_f"), 22, -2, -5.7, w=22, blur=8, tint=(.2, .28, .23), op=ez(t, 32.6, .8, e=SOFT)) if t > 32.6 else None
    glow(S, 0, 0, -5, 26, "#6fa07c", .16); glow(S, 14, 0, -5, 20, "#cfe0b8", .16)
    # the wall of pages, which closes into one book
    for k in sorted(range(24), key=lambda k: -abs(k - K0)):
        px, py = PG(k); v = ez(t, 24.75 + .012 * abs(k - K0), 1.15); X, Y = mix(px, .0 + .05 * (k % 5), v), mix(py, -.9 - .04 * (k % 5), v); s = mix(PW, 4.5, v) * (1 - .0 * v)
        if k == K0: continue
        S.quad(tex("page_full"), X, Y, -.2 - .02 * abs(k - K0) + math.sin(v * math.pi) * (.6 + k % 4 * .3), w=s, r=(0, 0, math.sin(v * math.pi) * (k % 7 - 3) * 6 + (k % 3 - 1) * .7), shadow=SHS if v < .98 or k in (8, 10) else None, tint=mix((1, 1, 1), (.82, .82, .82), v), op=1 if k in (8, 10, 11, 5) else 1 - ez(t, 26.6, .3, e=SOFT))
    v = ez(t, 24.75, 1.15); PX, PY, PS = mix(X0, 0, v), mix(Y0, -.9, v), mix(PW, 4.5, v); fl = ez(t, 23.55, .9, e=GLIDE); S.quad(tex("page_empty"), PX, PY, 0, w=PS, shadow=SHS); 
    for i in range(1, 50): o = clamp((fl * 60 - i) / 6); cx, cy = cell(i, PS); S.quad(tex("stamp"), PX + cx, PY + cy, .001 + (1 - SNAP(o)) * .25, w=PS * .178, op=SNAP(o)) if o > 0 and t < 25.95 else None
    S.quad(tex("page_full"), PX, PY, .002, w=PS, op=ez(t, 24.5, .4, e=SOFT)) if t > 24.5 else None
    if t < 24.95:
        cw = PS * .178; S.quad(tex("stamp"), PX + cell(0, PS)[0] + drift(t, 4, .05) * ks * (1 - q), PY + cell(0, PS)[1] + mix(.2 * ks, 0, q), mix(ks, .003, q), w=mix(3.5 * ks, cw, q), r=(26 * f, 0, mix(-5, 0, q) + drift(t, 6, 1.6) * (1 - q)), shadow=(mix(.18 * ks, .01, q), mix(-.26 * ks, -.015, q), 18 * (1 - q) + 2, mix(.5, .45, q), mix(-.4 * ks, 0, q)))
    dm = ez(t, 23.6, .8) * (1 - ez(t, 25.2, .8)); dim(S, .62 * dm, z=.6)
    roll(S, t, "1,200", "hero", 8.7, 0, -.9, 1.2, wt(6, "twelve") - .15, 1.0, out=25.1) if t < 25.7 else None; line(S, t, "stamps", "info", 5.0, 0, -2.1, 1.25, wt(6, "stamps") - .35, out=25.05)
    tag(S, t, "l_book", -1.4, -4.3, .5, 4.2, wt(6, "full") - .2, rz=-3, out=30.0)
    roll(S, t, "$120", "hero", 9.3, .2, 3.05, -.6, wt(7, "hundred") - .55, .95); tag(S, t, "l_shop", 1.9, 2.55, .4, 4.8, wt(7, "shopping") - .5, rz=2.5)
    line(S, t, "about", "voice", 2.7, 3.2, -.75, 1.0, wt(8, "about") - .35, height=1.35); line(S, t, "$3", "hero", 3.1, 3.2, -4.2, .9, wt(8, "three") - .45, key=True); tag(S, t, "l_goods", 3.15, -5.0, 1.0, 3.3, wt(8, "goods") - .45, rz=-3)
    # four books, one pot
    if t > 32.4:
        h = ez(t, 33.2, 1.2); S.quad(tex("pot"), 15.6, mix(6, -.35, h), -.4, w=5.2, r=(0, 0, (1 - h) * 9 + drift(t, 3, .8)), shadow=(.5, -.4, 30, .5, -1)); S.quad(tex("glow"), 15.7, -4.4, -.7, w=7, h=1.1, tint=(0, 0, 0), op=.7 * h)
        for i in range(4):
            r = ez(t, wt(9, "took") - .2 + .2 * i, .6, e=SNAP); S.quad(tex("page_full"), 10.9 + 1.0 * i, -3.1 + (0, .28, .3, .05)[i] + (1 - r) * 6, .5 + i * .15, w=3.1, r=(0, 0, 13 - 8 * i + (1 - r) * 25 + drift(t, i, .5)), op=clamp(r * 4), shadow=SHS) if r > 0 else None
        tag(S, t, "l_4", 11.7, -5.6, 1.4, 4.6, wt(9, "four") - .3, rz=-4)
    if t > 26: S.quad(tex("stamp"), 5.6 - .4 * (t - 26) * .3, -7.4, 6, w=3.6, r=(12, 10, 24 + drift(t, 2, 5)), blur=10, tint=(.6, .6, .6)); S.quad(tex("stamp"), 9.2, 5.8, 6, w=2.8, r=(12, 10, -30 + drift(t, 3, 5)), blur=10, tint=(.6, .6, .6))
    if w > .02: S.quad(tex("page_full"), 24.5 - 14 * w / T3.k * 1.05 + w * 8, 1.5, 9, w=11, r=(0, 0, 14 - 20 * w), blur=10, tint=(.75, .75, .75))
    dust(S, t, -8, 22, n=24, seed=4) if d > 9 else None

def s5(S, t):
    """Whose stamps these were: the company's own showroom, then its trademark. We leave through the black of its seal."""
    i = T3.inn(t); p = ez(t, 38.0, 2.2); a = ez(t, 40.1, 1.6); u = T4.out(t) / T4.k; q = ez(t, 42.2, 1.0); ox, oy = 10.455, -1.207
    S.camera(Cam(mix(8 * i + mix(0, .1, p), 10.6, a) + (ox - 10.6) * SOFT(clamp(u * 1.6)) + drift(t, 1, .12) * (1 - u), mix(mix(-.4, .5, p), .1, a) + (oy - .1) * SOFT(clamp(u * 1.6)) + drift(t, 2, .1) * (1 - u), zoom(zoom(18, 14.6, p) + 2.6 * a, .42, u), 0, 0, Track((36.4, 3), (38, -1.5), (40.1, -1.5), (41.6, 1.2), (43.2, 6))(t), focus=0, ap=.3 * (1 - u)))
    backdrop(S, "green", -5, 24, x=5, travel=16, extra=1.4); glow(S, 0, 1, -4, 22, "#cfe0b8", .3); glow(S, 11, 0, -4, 20, "#cfe0b8", .22)
    S.quad(tex("pr_office"), -5.2, -7.0, -2.6, w=9, r=(0, 0, 11), shadow=SHS, tint=(.5, .55, .5), blur=3); S.quad(tex("pr_showroom2"), 5.4, 7.6, -2.6, w=9, r=(0, 0, -9), shadow=SHS, tint=(.5, .55, .5), blur=3)
    v = ez(t, 36.0, 1.5); S.quad(tex("pr_showroom"), 0, .6 - (1 - v) * 3, .1, w=10.0, r=(0, 0, -1.6 + (1 - v) * -6), shadow=SH)
    line(S, t, "biggest", "voice", 6.6, 0, 4.75, 1.0, wt(10, "biggest") - .3, height=2.2); tag(S, t, "l_sh", -.2, -3.9, 1.0, 7.8, wt(10, "sperry") - .45, rz=1.4)
    r = ez(t, 40.0, 1.5); S.quad(tex("doc_mark"), 10.6 + (1 - r) * 5, -.4, .2, w=9.4, r=(0, 0, 0 + (1 - r) * 12), shadow=SH)
    o = 1 - ez(t, 42.35, .35, e=SOFT); line(S, t, "since", "voice", 4.4, 9.2, 1.9, 1.2, wt(11, "since") - .35, on="light", out=42.3); line(S, t, "1896", "hero", 7.6, 10.75, -6.35, 1.0, wt(11, "1896") - .4, on="light", key=True, out=42.3)
    dust(S, t, -8, 18, n=20, seed=5, op=.4 * (1 - u))

CAST = [("cust_left", -7.6, -3.2, -2.6, 5.4, 0), ("polka", -3.9, -3.3, -1.0, 4.4, 1), ("shopper", .0, -4.0, .2, 6.0, 1), ("coat", 4.3, -3.4, -1.0, 5.9, 1), ("clerk", 8.6, -3.4, -2.6, 6.0, 0)]
def s6(S, t):
    """Three out of five carry stamps. Then the question nobody could answer: a book with an empty price tag."""
    i = ez(t, 43.05, 1.9, 1, 0); a = ez(t, 49.3, 1.7); w = T5.out(t)
    S.camera(Cam(mix(ez(t, 43.2, 5.5, -2.0, .3, GLIDE), 0, a) + drift(t, 3, .14), a * 21 + w * 9 + drift(t, 4, .12), zoom(18, 40, -T4.inn(t)) - 1.6 * ez(t, 51.6, 3.0) + ez(t, 47.4, 1.6, 0, 1.0) * (1 - a), 0, 0, Track((43.2, 3), (45.6, 0), (49.4, 0), (50.3, -4), (51.4, 0))(t), focus=0, ap=.34))
    S.quad(tex("bg_busy_f"), 0, 1, -10, w=52, blur=8, tint=(.18, .27, .21)); S.quad(tex("bg_soup"), 0, 24, -9.9, w=30, blur=10, tint=(.13, .20, .16), op=ez(t, 48.9, .8, e=SOFT)) if t > 48.9 else None; glow(S, 0, 3, -9, 22, "#cfe0b8", .16); glow(S, 0, 21, -9, 24, "#cfe0b8", .30)
    line(S, t, "in 1964, more than", "info", 7.6, 0, 7.15, -3.6, wt(12, "1964") - .25); roll(S, t, "60%", "hero", 9.6, 0, 1.75, -3.8, wt(12, "sixty") - .4, 1.0, key=True)
    for k, (n, x, y, z, ww, s) in enumerate(CAST):
        r = ez(t, 43.25 + .16 * k, 1.2); S.quad(tex(n), x + (1 - r) * (3 if x > 0 else -3), y - (1 - r) * 1.6, z, w=ww, r=(0, 0, drift(t, k, .6)), shadow=SH, tint=(1, 1, 1) if s else (.5, .56, .52))
    tag(S, t, "l_cons", 0, -4.9, 2.4, 7.8, wt(12, "american") - .4, rz=-1.5)
    for k, (x, y) in enumerate([(-3.4, -.9), (.5, -1.5), (4.3, -.4)]):
        u = ez(t, wt(12, "saved") - .2 + .2 * k, .65, e=SNAP); S.quad(tex("stamp"), x, y + (1 - u) * 2.5, 1.5 + (1 - u) * 3, w=2.0, r=(0, 0, (-8, 5, -4)[k] + (1 - u) * 60), op=clamp(u * 3), shadow=SHS) if u > 0 else None
    if t > 49:
        v = ez(t, 49.7, 1.5); book(S, t, -.9, 20.4 - (1 - v) * 2, -.6, 6.0, rz=-5 + (1 - v) * 14 + drift(t, 5, .8))
        sw = 16 * math.exp(-max(0, t - 53.2) * .9) * math.sin((t - 53.2) * 3.4) * ez(t, 53.0, .5, e=SOFT); u = ez(t, wt(13, "idea") - .75, .8); hx, hy = 1.5, 23.4; aa = math.radians(sw - 90); tx_, ty_ = hx + 2.6 * math.cos(aa), hy + 2.6 * math.sin(aa) + (1 - u) * 4
        S.ribbon(tex("cord"), np.linspace((hx, hy + (1 - u) * 4, .9), (tx_, ty_, .9), 12), .07, b=1) if u > 0 else None; S.quad(tex("l_q"), tx_, ty_ - .75, 1.0, w=4.6, r=(0, 0, sw), op=clamp(u * 4), shadow=(.2, -.3, 16, .5, -.4)) if u > 0 else None
        line(S, t, "almost", "voice", 4.2, -1.7, 27.1, 1.0, wt(13, "almost") - .35); line(S, t, "half", "hero", 6.6, -1.2, 23.6, -.9, wt(13, "half") - .4); line(S, t, "had no idea", "info", 7.8, 0, 15.75, 1.6, wt(13, "had") - .2)
    dust(S, t, -9, 9, -10, 30, n=40, seed=6); dim(S, 1 - ez(t, 43.2, .75, e=SOFT), z=6, w=90, h=90, c="#1a1613")

def s7(S, t):
    """The same pot as in the first shot, now alone in one lamp. Somebody paid for it."""
    i = T5.inn(t); d = zoom(18, 12.6, ez(t, 56.6, 4.2, e=GLIDE)) + .3
    S.camera(Cam(-15 * TB[60.7].out(t) + drift(t, 1, .1), 9 * i + mix(0, .3, ez(t, 58.8, 1.4)) + drift(t, 2, .08), d, 0, 0, Track((56, 2.5), (58, 0), (60.7, -1))(t), focus=0, ap=.4))
    lamp = ez(t, 56.0, 1.8, .25, 1, SOFT); backdrop(S, "green", -10, 20, travel=16, extra=1.7, tint=(.35, .4, .38)); glow(S, 0, 1.2, -7, 17, "#e8dcae", .42 * lamp)
    line(S, t, "somebody paid", "info", 7.4, 0, 5.75, -1.2, wt(14, "somebody") - .3, out=59.0); line(S, t, "so who?", "hero", 7.7, 0, 3.2, -1.6, wt(15, "so") - .3)
    k = .30 + .70 * lamp; S.quad(tex("pot"), 0, -2.1, 0, w=4.4, r=(0, 0, drift(t, 4, .8, 11)), tint=(k, k, k * .97), shadow=(.4, -.3, 30, .6, -1.2)); S.quad(tex("glow"), .1, -5.6, -.3, w=6.6, h=1.0, tint=(0, 0, 0), op=.8)
    dust(S, t, -5, 5, n=26, seed=7, op=.5)

def scene(S, t):
    if t < C[0]: s1(S, t)
    elif t < C[1]: s2(S, t)
    elif t < 20.6:
        s3(S, t); s3b(S, t)
    elif t < C[2]: s4(S, t)
    elif t < C[3]: s5(S, t)
    elif t < C[4]: s6(S, t)
    else: s7(S, t)
