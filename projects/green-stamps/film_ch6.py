"""Chapter 6, The shopper behind you. Dim and quiet: the same basket, the same prices, no stamps; then the bill of one book is added up."""
from cast import *
from film_ch5 import OUT as A0, pile72
C = (335.5, 345.2, 360.35, 369.6, 384.95); T_ = [Through(c, 1.35) for c in C]; OUT = Through(394.2, 1.4); LG = REDL; MAN = CREAM; SHD = (.05, -.07, 16, .6)
def dimset(S, FY=-6.0, gx=0, g=.18, z=-16, x=0): S.quad(tex("desk"), x, 0, z, w=130, h=90, dof=False, shade=.62); glow(S, gx, 2, z + 1, 30, g, "gglow"); floor(S, "desk", FY, z=-2, w=130, d=40, shade=.62)

def s1(S, t):                                                                         # the saver, then the shopper behind her; the same basket twice
    be = W(84, "behind") - .75; Y2 = -32.; mv_ = L(85) - .55; mk = W(85, "milk") - .35; br = W(85, "bread") - .35; pr = W(85, "prices") - .75; no = W(86, "doesnt") - .4
    q = ez(t, be, 1.3); fz = mix(0, -3.4, q); cam = rig(t, dict(x=2.2, y=1.4, d=13.5, az=8, el=2), (325.4, 2.4, dict(x=1.4, d=15.4, az=2, y=.9)), (be - .1, 1.7, dict(x=-2.7, y=.9, d=17.4, az=-5)), (mv_, 1.8, dict(x=0, y=Y2, d=18.6, az=3)), (no - .3, 1.8, dict(d=17.4, az=-3, y=Y2 + .1)), seed=83, ap=.42, add=dict(x=17*A0.inn(t), d=-1.25*T_[0].out(t))); S.camera(cam)
    if t < mv_ + 1.5: cam.focus = fz; S.camera(cam)
    S.quad(tex("desk"), 0, -14, -16, w=130, h=130, dof=False, shade=.62)
    if t < mv_ + 1.8:
        S.quad(tex("ph_checkout_bg"), 1.0, 1.5, -10, h=34, shade=.42, sat=.8); glow(S, -3.4, 2.5, -9, 17, .22*q)
        person(S, "c", -4.6, -8.9, -3.4, 16.0, mix(hexc("#5a5850"), MAN, q), sh=0); S.quad(tex("ph_customer"), 3.5, -.9, 0, h=17.5, sat=.4, shadow=(.4, -.3, 40, .5, -1.5), shade=1 - .38*q)
        for i in range(3): stamp(S, 6.1 + rng(i, -.6, .6), -.8 + 1.0*i + .2*math.sin(t + i), 1 + i, 1.1, 20*math.sin(t*.9 + i*2), op=1 - q)
    # two shelves: hers with stamps, hers without
    for r, (y, c, who) in enumerate(((Y2 + 1.6, SAVER, "e"), (Y2 - 6.2, MAN, "c"))):
        S.quad(tex("blob"), 0, y - .9, -1.8, w=13, h=2.6, op=.6); S.quad(tex("plank"), 0, y - .25, -.4, w=11.8, h=.6, shade=.55); person(S, who, -4.0, y, -.2, 5.6, c, sh=.4, flip=who == "e")
        for n, x, hh, a in (("cl_milk", -1.05, 2.35, mk), ("bread", 2.55, 1.65, br)): u = SNAP((t - a - r*.10)/.7); stand(S, n, x, y, -.1, hh, lift=8*(1 - u), sh=.4*u, op=min(1, 3*max(0, u)), rz=12*(1 - u))
        for i, (n, x) in enumerate((("shelf8", -1.05), ("shelf9", 2.55))): u = SNAP((t - pr - i*.14 - r*.08)/.6); S.quad(tex(n), x, y - .85 + 1.2*(1 - u), .3, w=2.35, op=min(1, 3*max(0, u)), shadow=(.08, -.12, 10, .5))
    for i in range(3): u = SNAP((t - W(86, "stamps") + .55 - i*.12)/.65); stamp(S, 3.55, Y2 + 4.15 + i*.95 + 6*(1 - u), .1 + .1*i, 1.35, (-9, 6, -4)[i] + 40*(1 - u), op=min(1, 3*max(0, u)))
    e = ez(t, W(86, "stamps") - .3, .7); S.quad(tex("dash"), 3.3, Y2 - 2.05, .1, w=2.9, h=2.4, tint=MAN, op=.9*e); lab(S, "NO", 3.3, Y2 - 1.6, .2, 2.2, t, W(86, "stamps") - .35, c=MAN, h=.95); lab(S, "STAMPS", 3.3, Y2 - 2.5, .2, 2.5, t, W(86, "stamps") - .2, c=MAN, h=.95)
    lab(S, "SAME PRICES", 0, Y2 + 8.0, .2, 7.4, t, pr + .05, c=CREAM, h=1.35, shadow=SHD)

def s2(S, t):                                                                         # her seventy-two cents; a tag that charges everyone
    py = W(87, "seventytwo") - .55; hm = W(87, "goes") - .3; tg = L(88) - .5; al = W(88, "charges") - .4; X2 = 24.; FY = -6.4
    S.camera(rig(t, dict(x=0, y=.4, d=16, az=-7, el=3), (335.0, 2.4, dict(d=18.6, az=4)), (py - .3, 1.8, dict(d=17.2, x=.5, az=-3)), (hm, 1.7, dict(d=18.8, x=0, az=3)), (tg, 1.9, dict(x=X2, y=.6, d=18.0, az=-4)), (al - .3, 1.8, dict(d=19.8, y=.2, az=3)), seed=85, ap=.28, add=dict(d=-.55*T_[0].inn(t), y=-17*T_[1].out(t))))
    dimset(S, FY, 0, .16, x=12); glow(S, X2, 2, -15, 30, .18, "gglow"); w_ = ez(t, hm + .1, 2.4, e=SOFT)
    stand(S, "till", 2.9, FY, -1.0, 6.4, sh=.5); paid = [(py + i*.13 + 1.08, v) for i, v in enumerate((50, 10, 10, 1, 1))]; tot = sum(v for a, v in paid if t >= a); TW = wid("till", 6.4)
    if tot: S.quad(tex("bar"), 2.9 + TW*.06, FY + 6.4*(1 - .096), -.97, w=TW*.475, h=6.4*.088, tint=INK); digits(S, f"0.{tot}", 2.9 + TW*.06, FY + 6.4*(1 - .096), -.95, .62, c=CREAM, role="mono", shadow=None)
    person(S, "c", -2.7 - 4.6*w_, FY + .06*abs(math.sin(t*6))*(0 < w_ < 1), 0, 10.5, MAN, ry=180*ez(t, hm - .2, .9, e=SOFT), sh=.5)
    for i, (v, w) in enumerate(((50, 1.7), (10, 1.1), (10, 1.1), (1, 1.1), (1, 1.1))):
        u = ez(t, py + i*.13, 1.15, e=SOFT); a = ez(t, py - .25 + i*.05, .3)
        if a > 0 and u < 1: coin(S, v, mix(-1.7, 2.9, u), mix(1.2 + .5*i, FY + 1.3, u) + 3.4*math.sin(math.pi*u), .8 + .1*i, w, 300*u, ry=200*u, op=a*(1 - ez(u, .92, .08)))
    hero(S, "72¢", 2.3, 5.4, .3, 5.6, t, py + .2, c=CREAM, shadow=SHD); lab(S, "MORE", 2.3, 2.9, .3, 4.0, t, py + .35, W(87, "nothing") - .5, c=MAN, h=1.0, shadow=SHD); lab(S, "SHE PAYS IT TOO", 2.0, 7.6, .3, 6.0, t, W(87, "she") - .1, c=MAN, h=.95, shadow=SHD)
    e = ez(t, W(87, "nothing") - .45, .8); x = -4.1; S.quad(tex("dash"), -1.0, 2.0, .3, w=3.4*e, h=4.0*e, tint=MAN, op=.85); lab(S, "NOTHING", -1.0, 2.0, .4, 2.8, t, W(87, "nothing") - .15, c=MAN, h=.8)
    # one tag, everybody
    k = pulse(t, al + .2, .3, .7); u = SNAP((t - tg - .1)/1.0); S.quad(tex("shelf0"), X2, 5.6 + 7*(1 - u) , .5, w=7.6*(1 + .04*k), r=(0, 0, -2 + swing(t, tg + .6, 4, 1.8, .9)), op=min(1, 3*max(0, u)), shadow=(.3, -.4, 30, .5))
    for i in range(5):
        x = X2 + (i - 2)*2.15; a = ez(t, tg + .25 + i*.10, 1.1); sv = i in (0, 3); person(S, "ecbda"[i], x, FY, -.4 + .3*(i % 2), 6.2, (SAVER if sv else MAN), sh=.45, op=a, lift=.0, flip=i % 2 == 1)
        d_ = SNAP((t - al - i*.12)/.7); S.ribbon(tex("string"), sag((X2 + (i - 2)*1.1, 3.6, .4), (x, -1.45, .3), .2), .05, b=max(0, min(1, d_)), op=min(1, max(0, d_)*3)) if d_ > .02 else None
        if d_ > 0: S.quad(tex("tag_cent"), x, -1.55 + 3.4*(1 - d_), .5, h=2.35, anchor=(.555, .135), r=(0, 0, swing(t, al + .4 + i*.12, 9, 1.4, 1.0)), op=min(1, 3*d_), shadow=(.1, -.14, 12, .5))
    lab(S, "SAVER OR NOT", X2, -7.35, 1.2, 6.4, t, al + .5, c=CREAM, h=1.0, shadow=SHD)

def s3(S, t):                                                                         # plenty of people like her: forty houses in Indianapolis
    pl = W(89, "plenty") - .5; hs = L(90) - .45; n1 = W(91, "one") - .5; n2 = W(92, "one") - .5; Y2 = -26.; FY = -5.2; od = sorted(range(40), key=lambda i: rng(i, 0, 1, 4))
    S.camera(rig(t, dict(x=-.6, y=.2, d=15, az=-10, el=4), (344.7, 2.2, dict(x=0, d=19, az=6, el=8, y=1.0)), (hs, 2.0, dict(y=Y2 + .4, d=18.6, az=-3, el=-2)), (n1 - .3, 1.9, dict(d=17.6, az=3)), (n2 - .3, 1.9, dict(d=18.6, az=-3)), seed=87, ap=.24, add=dict(y=-17*T_[1].inn(t), x=17*T_[2].out(t))))
    S.quad(tex("desk"), 0, -12, -40, w=200, h=160, dof=False, shade=.62)
    if t < hs + 1.8:
        glow(S, 0, 6, -38, 60, .16, "gglow"); floor(S, "desk", FY, z=-14, w=130, d=60, shade=.6, haze=.3)
        for i in range(13, -1, -1): a = ez(t, 344.9 + .09*i if i else 300, .8); person(S, "cbaedbgaebdaeb"[i], -3.0 + 1.42*i + rng(i, -.15, .15), FY, 1.0 - 2.5*i, 8.4, mix(MAN, hexc("#5a5850"), min(1, i/11 + .10*(i % 2))), op=a, lift=2.5*(1 - a), sh=.5*a, shadow=(.22, -.12, 20, .55), flip=i in (4, 9))
    S.quad(tex("desk"), 0, Y2 - 6, -3, w=60, h=40, dof=False, shade=.75) if t > hs - .5 else None
    if t > hs - .3:
        glow(S, 0, Y2, -2.8, 26, .14); lab(S, "INDIANAPOLIS", 0, Y2 + 8.0, .2, 8.6, t, W(90, "indiana") - .3, c=CREAM, h=1.35, shadow=SHD); lab(S, "ABOUT 1,000 FAMILIES", 0, Y2 + 6.65, .2, 7.4, t, W(90, "about") - .2, n1 + .1, c=MAN, h=.95, shadow=SHD)
        for i in range(40):
            c, r = i % 5, i // 5; k = od.index(i); a = SNAP((t - hs - .2 - (c + r)*.06)/.7); g0 = ez(t, n1 + k*.07, .6) if k < 7 else 0; g1 = ez(t, n2 + (k - 7)*.06, .6) if 7 <= k < 16 else 0; x = (c - 2)*2.0; y = Y2 + 4.1 - r*1.42
            if a <= 0: continue
            hp = pulse(t, (n1 + k*.07) if k < 7 else (n2 + (k - 7)*.06), .2, .4) if k < 16 else 0; tn = mix((.74, .74, .74), (1.45, .34, .26), g0); S.quad(tex("house"), x, y + 5*(1 - a) + .1*hp, .1, h=1.26*(1 + .14*hp), op=min(1, 3*a), tint=tn, shadow=(.08, -.1, 10, .45), flip=(i*7) % 3 == 1); S.quad(tex("st_green"), x + .42, y - .02, .25, h=1.22*(1.4 - .4*g1), r=(0, 0, rng(i, -9, 9)), op=min(1, 2*g1), shadow=(.05, -.07, 7, .5)) if g1 > .01 else None
        lab(S, "1 IN 6 SAVED NONE", 0, Y2 + 6.55, .3, 8.4, t, n1 + .15, n2 - .1, c=MAN, h=1.25, shadow=SHD); lab(S, "FEWER THAN 1 IN 4: TRULY ACTIVE", 0, Y2 + 6.55, .3, 9.4, t, n2 + .05, c=LG, h=1.1, shadow=SHD); lab(S, "EACH HOUSE = ONE FAMILY IN 40", 0, Y2 - 7.5, .2, 8.4, t, W(90, "families") - .1, c=CREAM, h=.72)

SENT = [["Those", "who"], ["do", "not", "save"], ["stamps", "may", "be"], ["paying", "part", "of"], ["the", "bill", "for"], ["those", "who", "do."]]
def s4(S, t):                                                                         # one careful sentence, word by word
    rp = L(93) - .35; q = L(94) - .55; tm = [w[0] for w in __import__("cast")._J["lines"][93]["words"]]; Y2 = -21.
    S.camera(rig(t, dict(x=0, y=.4, d=15.5, az=7, el=-9, ro=-3), (359.9, 2.4, dict(d=17.4, az=-4, el=-4, ro=0)), (q, 1.9, dict(y=Y2 + .2, d=18.6, az=3)), (W(94, "part") - .4, 2.4, dict(d=17.0, az=-2, y=Y2 - .4)), seed=89, ap=.24, add=dict(x=17*T_[2].inn(t), y=-17*T_[3].out(t))))
    S.quad(tex("desk"), 0, -12, -2.2, w=80, h=70, dof=False, shade=.66); glow(S, 0, 1, -2.1, 24, .16); u = SNAP((t - rp + .3)/.9); S.quad(tex("rep169"), 0, .3, .1 + 6*(1 - u), w=8.6, r=(0, 0, 14*(1 - u) - 1.5), op=min(1, 3*max(0, u)), shadow=(.35, -.45, 36, .6))
    S.quad(tex("bar"), 0, Y2 + .1, -.2, w=10.2, h=15.6, r=(0, 0, .5), tint=PAPER, shadow=(.35, -.45, 36, .6)); i = 0; em = 1.43
    for r, ws in enumerate(SENT):
        e = em; W_ = [text(w, "voice", e) for w in ws]; sp = .24*e; x = -4.4; y = Y2 + 6.1 - r*2.12
        for w, wd in zip(ws, W_):
            a = tm[i]; S.word(wd, x + wd.w/2, y - e*.30, .05, fn=focusin(t, a - .22, e), tint=RED if w == "may" else INK)
            if w == "may": k = ez(t, a - .05, .7); S.quad(tex("bar"), x, y - .80, .04, w=wd.w*k, h=.13, tint=RED, anchor=(0, .5))
            x += wd.w + sp; i += 1
    dateline(S, "U.S. DEPT. OF AGRICULTURE, 1957", 0, Y2 - 7.15, .3, t, q + .9, w=9.0)

HB = 11.6; KP = .72/2.65
def tally(S, t, X=-2.4, Y0=-6.6): return X, Y0
def est(S, x, y, z, t, t0):                                                            # the label that never leaves: this is an estimate
    u = SNAP((t - t0)/.6)
    if u > 0: wd = textw("ROUGH ESTIMATE", "info", 5.2, height=1.0); S.quad(tex("bar"), x, y, z, w=6.1, h=1.45, r=(0, 0, 3), tint=CREAM, op=min(1, 3*u), sx=1.5 - .5*u, sy=1.5 - .5*u, shadow=(.1, -.14, 12, .4)); S.word(wd, x, y - wd.em*.365, z + .01, r=(0, 0, 3), tint=INK, op=min(1, 3*u))
def s5(S, t):                                                                         # the bill of one book: $2.65; about seventy cents from everybody
    st = L(96) - .3; ab = L(97) - .25; pr = W(97, "higher") - .3; ev = W(97, "everybody") - .35; X, Y0 = -2.7, -6.3; bk = 369.1
    S.camera(rig(t, dict(x=0, y=.2, d=16, az=-7, el=-6, ro=2), (369.1, 2.4, dict(d=18.8, az=4, el=-3, ro=0)), (W(95, "rough") - .7, 1.8, dict(d=17.4, y=1.2, az=-3)), (st - .2, 1.9, dict(d=18.8, y=0, az=3)), (ab - .2, 1.9, dict(d=17.6, y=-.6, az=-3)), (ev - .4, 1.8, dict(d=18.8, y=0, az=2)), seed=91, ap=.22, add=dict(y=-17*T_[3].inn(t))))
    S.quad(tex("desk"), 0, 0, -2.2, w=80, h=70, dof=False, shade=.70); glow(S, 0, 1, -2.1, 26, .15); k = ez(t, st - .1, 1.1)
    u = SNAP((t - bk)/.9); S.quad(tex("bk_cover"), mix(0, 2.6, k), mix(.6, 3.1, k) + 13*(1 - u), .1, w=mix(6.6, 3.4, k), r=(0, 0, -3 + 18*(1 - u) + 5*k), op=min(1, 3*max(0, u))*(1 - ez(t, ab, .7)), shadow=(.3, -.4, 30, .5))
    est(S, 0, 7.75, 1.0, t, W(95, "rough") - .3); nb = W(95, "numbers") - .35
    for i, s in enumerate(("$120", "0.6%", "$2.65")):                                # the numbers we have, on slips
        a = SNAP((t - nb - i*.16)/.7); q = ez(t, st - .25 + i*.06, .7)
        if a > 0 and q < 1: x = (-3.0, 0, 3.0)[i]; y = -5.9 - 5*(1 - a) - 9*q; S.quad(tex("bar"), x, y, .5, w=2.75, h=1.7, r=(0, 0, (4, -2, 3)[i]), tint=PAPER, shadow=(.12, -.16, 14, .5)); S.word(textw(s, "hero", 2.1, height=1.25), x, y - .50, .52, r=(0, 0, (4, -2, 3)[i]), tint=INK)
    h = ez(t, st, 1.2); out = ez(t, ab, 1.1); cut = Y0 + HB*KP
    if h > 0:
        S.quad(tex("bar"), X, cut + (HB*h - HB*KP)/2 if h > KP else Y0, .1, w=3.6, h=max(.005, HB*h - HB*KP), tint=PAPER, shadow=(.2, -.28, 20, .5)); hh = min(HB*h, HB*KP); S.quad(tex("bar"), X, Y0 + hh/2 - .35*out, .12, w=3.6 + .25*out, h=hh, tint=mix(PAPER, RED, out), shadow=(.2, -.28, 20, .5))
    hero(S, "$2.65", X, cut + 4.0, .3, 3.2, t, W(96, "two") - .2, ab - .1, c=INK); lab(S, "THE STORE PAID", 2.5, -.6, .3, 4.9, t, W(96, "store") - .2, ab - .1, c=CREAM, h=1.0, shadow=SHD)
    for i, (v, x, w) in enumerate(((50, 1.1, 2.3), (10, 2.95, 1.45), (10, 4.35, 1.45))):  # fifty and ten and ten
        a = SNAP((t - W(97, "seventy") + .2 - i*.13)/.65); q = ez(t, ev - .35 + i*.05, .6)
        if a > 0 and q < 1: coin(S, v, x, -.7 + 8*(1 - a) - 11*q, .4, w, rng(i, -14, 14) + 120*(1 - a), op=min(1, 3*a))
    GO = 384.2; lab(S, "THE REST", X, cut + 4.2, .3, 2.9, t, ab + .5, GO, c=INK, h=1.0)
    hero(S, "70¢", X, cut - 2.35, .4, 2.6, t, W(97, "seventy") - .2, GO, c=CREAM); lab(S, "ABOUT", X, cut - .62, .4, 2.0, t, W(97, "about") - .1, GO, c=CREAM, h=.75)
    lab(S, "HIGHER PRICES", 2.35, 3.1, .3, 5.2, t, pr, GO, c=LG, h=1.15, shadow=SHD); lab(S, "FROM EVERYBODY", 2.35, 1.75, .3, 5.2, t, ev, GO, c=CREAM, h=1.0, shadow=SHD)
    for i in range(6): a = SNAP((t - ev - .15 - i*.10)/.65); person(S, "abcdeb"[i], .35 + (i % 3)*1.95, (-2.6, -6.5)[i // 3], .3 + .1*i, 3.3, SAVER if i in (1, 3) else MAN, sh=.0, op=min(1, 3*max(0, a))*(1 - ez(t, GO + i*.03, .5)), lift=3*(1 - a) - 2.2*ez(t, GO + i*.03, .6), shadow=(.1, -.12, 14, .5))

def s6(S, t):                                                                         # the rest: almost two dollars out of the grocery business
    r2 = W(98, "almost") - .4; gb = W(98, "grocery") - .4; sw_ = L(99) - .35; pf = W(99, "profit") - .4; X, Y0 = -2.7, -6.3; cut = Y0 + HB*KP; m = ez(t, r2 - .4, 1.3); q = ez(t, sw_, 1.2)
    S.camera(rig(t, dict(x=0, y=0, d=18.8, az=2, el=-3), (r2 - .5, 2.0, dict(d=17.8, y=.6, az=-3)), (gb - .4, 1.9, dict(d=18.8, y=.4, az=3)), (sw_ - .1, 1.9, dict(d=18.2, y=-.2, az=-2)), seed=91, ap=.22, add=dict(x=17*OUT.out(t))))
    S.quad(tex("desk"), 0, 0, -2.2, w=80, h=70, dof=False, shade=.70); glow(S, 0, 1, -2.1, 26, .15); est(S, 0, 7.75, 1.0, t, 300)
    H1 = HB*(1 - KP); yy = mix(cut + H1/2, 2.0, m); S.quad(tex("bar"), mix(X, 0, m), yy + 1.2*q, .1, w=mix(3.6, 9.4, m), h=mix(H1, 5.8, m)*(1 - .0*q), tint=PAPER, shadow=(.2, -.28, 20, .5)); S.quad(tex("bar"), X - 9*m, Y0 + HB*KP/2 - .35 - 4*m, .12, w=3.85, h=HB*KP, tint=RED, op=1 - m, shadow=(.2, -.28, 20, .5)) if m < 1 else None
    lab(S, "ALMOST", 0, 4.0 + 1.2*q, .3, 4.0, t, r2 + .1, c=INK, h=1.1); hero(S, "$2", 0, 1.45 + 1.2*q, .4, 3.6, t, W(98, "two") - .3, c=INK, h=3.4)
    lab(S, "FROM THE GROCERY", 0, -1.8, .3, 8.6, t, gb, sw_ - .1, c=CREAM, h=1.2, shadow=SHD); lab(S, "BUSINESS ITSELF", 0, -3.1, .3, 8.6, t, gb + .2, sw_ - .05, c=CREAM, h=1.2, shadow=SHD)
    for s, a0, n, l1, l2, hh in ((-1, sw_ + .1, "store_a_on", "SALES WON", "FROM A RIVAL", 3.0), (1, pf, "till_open", "PROFIT", "GIVEN UP", 3.4)): u = SNAP((t - a0)/.85); stand(S, n, s*2.55, -4.9 - 7*(1 - u), .2, hh, sh=0, op=min(1, 3*max(0, u)), shadow=(.2, -.25, 18, .5)); lab(S, l1, s*2.55, -5.75, .3, 4.6, t, a0 + .2, c=CREAM, h=1.0, shadow=SHD); lab(S, l2, s*2.55, -6.85, .3, 4.6, t, a0 + .35, c=(MAN if s < 0 else LG), h=1.0, shadow=SHD)

SCENES = [(326.05, s1)] + list(zip(C, (s2, s3, s4, s5, s6)))
