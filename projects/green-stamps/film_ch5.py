"""Chapter 5, The price of the stamps. Ledger paper: two studies, two answers. Six tenths of one percent, or four percent."""
from cast import *
from film_ch4 import OUT as A0
C = (273.75, 287.35, 299.35, 304.85, 315.95); T_ = [Through(c, 1.3) for c in C]; OUT = Through(326.05, 1.4)
def paper(S, n="ledger", y=0): S.quad(tex(n), 0, y, -1.6, w=60, h=60, dof=False, shade=.92)

def s1(S, t):                                                                         # a row of price tags; a report
    m = W(69, "more") - .3; rp = W(70, "department") - .7; X2 = 0; Y2 = -19.
    S.camera(rig(t, dict(x=0, y=.4, d=16, az=-8, el=3), (265.6, 2.5, dict(d=18.4, az=4)), (m - .7, 1.7, dict(d=16.4, y=.9, az=-3)), (rp - .35, 2.0, dict(y=Y2 + .2, d=18.0, az=4, el=-3)), (W(70, "checked") - .3, 1.8, dict(d=15.6, y=Y2 + .5, az=-3)), seed=71, ap=.26, add=dict(x=-17*A0.inn(t), y=17*T_[0].out(t))))
    tiles(S, "ledger", (0, -30), -2.4, shade=.86)
    for r, y in enumerate((5.6,)):                                                # price tags hang from two strings and nod
        S.ribbon(tex("cord"), sag((-9, y + 1.4, -.6), (9, y + 1.4, -.6), .7), .10, shadow=(.1, -.15, 10, .3))
        for i in range(5):
            x = (i - 2)*3.35 + (r*1.6 - .8); sy_ = y + 1.4 - .7*(1 - (x/9)**2); a = SNAP((t - 265.7 - i*.10 - r*.2)/.8); k = pulse(t, m + .1 + i*.06 + r*.1, .3, .7)
            S.quad(tex("tag_cent"), x, sy_ + 3*(1 - a), -.4 + .1*(i % 2), h=4.5*(1 + .05*k), anchor=(.5, 144/1180), r=(0, 0, rng(i + r*5, -4, 4) + swing(t, 266.1 + i*.1, 8, 2.1, .7) + 5*k*(-1)**i), op=min(1, 3*max(0, a)), shadow=(.25, -.32, 18, .55), tint=mix(((1, 1, 1), (.86, .79, .68), (.94, .90, .83))[(i + r) % 3], (1.15, .62, .50), .8*k))
    for i, (n, x, y, w, rz) in enumerate((("ad_always1", -.1, -.65, 9.9, -1.2), ("ad_always2", .75, -1.75, 7.7, .9))): u = ez(t, 266.35 + i*.35, 1.0); S.quad(tex(n), x + (-9 if i == 0 else 9)*(1 - u), y, .05 + .05*i, w=w, r=(0, 0, rz + (-8 if i == 0 else 8)*(1 - u)), op=min(1, u*3), shadow=(.14, -.2, 14, .45)) if u > 0 else None
    dateline(S, "SAFEWAY AD, 1955", -1.9, .75, .2, t, 266.9, w=5.0)
    lab(S, "DID STAMPS MAKE", 0, -5.0, .4, 9.2, t, W(69, "stamps") - .3, h=1.2); hero(S, "FOOD COST MORE?", 0, -6.7, .4, 9.6, t, W(69, "food") - .25, c=RED)
    u = SNAP((t - rp)/.95); S.quad(tex("rep295"), 0, Y2 + .3, .1 + 6*(1 - u), w=8.8, r=(0, 0, -16*(1 - u) + 1.5), op=min(1, 3*max(0, u)), shadow=(.35, -.45, 36, .5))
    for i in range(3): stamp(S, (-5.0, 5.2, 4.6)[i], Y2 + (-7.4, 5.8, -7.8)[i], (3.6, 4.4, 5)[i], 2.2, (18, -12, 26)[i] + drift(t, i, 5), shade=.8)

def s2(S, t):                                                                         # twenty-one cities; two columns that look alike; the difference under the lens
    n21 = W(71, "twentyone"); cp = W(71, "compared") - .4; ad = W(71, "added"); dn = W(71, "didnt"); up = W(72, "gone") - .5; ln = L(73) - 1.0
    S.camera(rig(t, dict(x=0, y=.4, d=16, az=6, el=-6, ro=2), (273.3, 2.4, dict(d=18.4, az=-4, el=-3, ro=0)), (cp - .1, 1.9, dict(d=19.6, y=.2, az=3)), (L(72) - .5, 2.0, dict(d=17.4, y=.6, az=-3)), (ln, 1.9, dict(d=18.0, y=.2, az=0, el=0)), seed=73, ap=.22, add=dict(y=-17*T_[0].inn(t), x=17*T_[1].out(t))))
    paper(S); g = ez(t, cp, 1.5)
    if g < 1:
        for i in range(21):
            c, r = i % 3, i // 3; a = SNAP((t - 273.5 - i*.085)/.65); q = ez(t, cp + rng(i, 0, .5), .9); x = mix((c - 1)*3.05, (-1 if i % 2 else 1)*2.6, q); y = mix(4.15 - r*1.95, -6.5, q)
            if a > 0 and q < 1: S.quad(tex(f"house{i % 3}" if False else "shop"), x, y + 7*(1 - a), .1 + .02*i, w=1.42*(1 - .75*q), r=(0, 0, rng(i, -3, 3)), op=min(1, 3*a)*(1 - ez(q, .8, .2)), shadow=(.08, -.12, 10, .35), tint=(.86, .90, .86))
        o = 1 - g; n = ez(t, 273.6, 2.0, 1, 21, SOFT)
        if o > 0: digits(S, str(int(round(n))), -2.4, 7.3, .3, 2.6, INK, o); lab(S, "CITIES", 1.9, 7.3, .3, 4.2, t, n21 - .1, cp - .1, h=1.9)
    # two columns, drawn to scale: 100 against 100.6. The lens comes closer (Z) while their tops stay in view.
    h = ez(t, cp + .3, 1.7); Z = math.exp(math.log(38)*ez(t, ln, 2.0, e=HERO)); H0 = 9.4; top = mix(2.9, .4, ez(t, ln, 2.0)); grow = ez(t, up, 1.2)*.006; w0 = 3.5*(1 + .28*ez(t, ln, 2.0))
    if h > 0:
        for s, col, q in ((-1, GREY, 0), (1, RED, grow)):
            y1 = top - H0*(1 - h) + H0*q*Z; y0 = top - H0*Z; y0 = max(y0, -16); x = s*(w0/2 + .22); S.quad(tex("bar"), x, (y1 + y0)/2, .1, w=w0, h=y1 - y0, tint=col, shadow=(.12, -.16, 14, .35))
        base = 1 - ez(t, ln, .7); S.quad(tex("bar"), 0, top - H0 - .1, .12, w=9.6*h, h=.14, tint=INK, op=base) if base > 0 else None
        lab(S, "WITHOUT", -2.0, -1.4, .4, 2.9, t, dn - .4, ln, c=CREAM, h=.95); lab(S, "STAMPS", -2.0, -2.5, .4, 2.9, t, dn - .3, ln, c=CREAM, h=.95); lab(S, "ADDED", 2.0, -1.4, .4, 2.9, t, ad - .3, ln, c=CREAM, h=.95); lab(S, "STAMPS", 2.0, -2.5, .4, 2.9, t, ad - .2, ln, c=CREAM, h=.95)
        lab(S, "FOOD PRICES, 1953 TO 1957", 0, 5.4, .4, 9.4, t, cp + .5, ln - .1, h=1.0); lab(S, "PRICES ROSE A LITTLE MORE", 0, 5.4, .4, 9.4, t, ln + .1, h=1.0) if False else None
    d = ez(t, ln + 1.5, .5)
    if d > 0: hero(S, "+0.6%", 0, 6.0, .5, 8.4, t, L(73) + .05, c=RED); ya, yb = top, top + H0*.006*Z; S.quad(tex("bar"), -.55 - w0 + .9, yb, .5, w=3.0*d, h=.07, tint=INK, op=.7, anchor=(.5, .5)); S.quad(tex("bar"), -2.0, (ya + yb)/2, .5, w=.09, h=(yb - ya)*d, tint=INK); lab(S, "THE WHOLE DIFFERENCE", 0, 3.95, .5, 8.0, t, W(73, "one") - .1, h=.92)

def pile72(S, x, y, z, t, t0, w=1.0, M=None, st=.12, sh=(.12, -.16, 14, .45)):                # 72 cents: 50 + 10 + 10 + 1 + 1
    for i, (v, dx, dy, ww) in enumerate(((50, -1.75, .1, 2.5), (10, .35, .85, 1.55), (10, 1.75, -.25, 1.55), (1, .15, -.95, 1.5), (1, -.0 + 3.1, .95, 1.5))): a = SNAP((t - t0 - i*st)/.65); S.quad(tex(f"coin{v}"), x + dx*w, y + dy*w + 7*(1 - a), z + .06*i, w=ww*w, r=(0, 0, rng(i, -16, 16) + 160*(1 - a)), op=min(1, 4*max(0, a)), shadow=sh, M=M)

def s3(S, t):                                                                         # on our book: seventy-two cents more, three dollars back
    pb = W(74, "put") - .4; hu = W(75, "hundred") - .4; s72 = W(75, "seventytwo") - .4; pay = L(76) - .35; get = W(76, "get") - .5; Y2 = -20.
    S.camera(rig(t, dict(x=0, y=.4, d=16, az=-7, el=-7, ro=-2), (286.9, 2.5, dict(d=18.2, az=4, el=-3, ro=0)), (pb, 1.8, dict(d=16.6, y=.9, az=-3)), (s72 - .5, 1.9, dict(d=18.4, y=-.2, az=3)), (pay, 1.9, dict(y=Y2 + .3, d=18.4, az=-3)), (get, 1.8, dict(d=17.4, y=Y2 - .3, az=3)), seed=75, ap=.24, add=dict(x=-17*T_[1].inn(t), y=17*T_[2].out(t))))
    tiles(S, "ledger", (0, -30), -2.0, shade=.92)
    hero(S, "0.6%", 0, 6.6, .4, 6.4, t, 287.5, pb - .1, c=RED); u = SNAP((t - pb + .1)/.85); k = ez(t, hu - .2, 1.2)
    if u > 0: S.quad(tex("bk_cover"), -2.55*k, 1.2 + 14*(1 - u) + 2.2*k, .1, w=6.0 - 1.9*k, r=(0, 0, -4 - 14*(1 - u) + 1*k), shadow=(.3, -.4, 30, .5))
    lab(S, "OUR BOOK", 2.45, 7.2, .3, 4.4, t, hu - .1, pay, h=1.05); hero(S, "$120", 2.45, 5.3, .3, 4.7, t, hu, pay, c=INK); lab(S, "OF SHOPPING", 2.45, 3.6, .3, 4.2, t, hu + .25, pay, h=.85); lab(S, "× 0.6%", 2.45, 2.0, .3, 3.6, t, W(75, "comes") - .2, pay, c=RED, h=1.2)
    b = ez(t, W(75, "comes") - .1, .8); S.quad(tex("bar"), 0, -.75, .1, w=9.2*b, h=.09, tint=INK); hero(S, "72¢", 0, -2.9, .3, 5.0, t, s72, pay, c=RED); pile72(S, -.6, -6.75, .3, t, s72 + .1, .95)
    # you pay / you get
    lab(S, "YOU PAY", -2.55, Y2 + 7.0, .3, 4.2, t, pay + .35, h=1.2); hero(S, "72¢", -2.55, Y2 + 4.9, .3, 3.9, t, W(76, "seventytwo") - .2, c=INK); lab(S, "MORE", -2.55, Y2 + 2.6, .3, 3, t, W(76, "more") - .2, h=.95); pile72(S, -3.0, Y2 - .8, .3, t, W(76, "seventytwo") - .1, .66)
    v = ez(t, pay + .5, .9); S.quad(tex("bar"), 0, Y2 + .8, .1, w=.09, h=14*v, tint=INK, op=.7)
    lab(S, "YOU GET", 2.6, Y2 + 7.0, .3, 4.2, t, get + .1, h=1.2, c=RED); hero(S, "$3", 2.6, Y2 + 4.9, .3, 3.0, t, W(76, "three") - .2, c=RED); lab(S, "BACK", 2.6, Y2 + 2.6, .3, 3, t, W(76, "back") - .2, h=.95, c=RED)
    for i in range(3): a = SNAP((t - W(76, "three") + .15 - i*.14)/.65); note(S, 2.65 + .12*i, Y2 + .3 - 1.55*i + 9*(1 - a), .2 + .1*i, 4.5, (-4, 3, -2)[i] + 24*(1 - a), op=min(1, 4*max(0, a)))

def s4(S, t):                                                                         # the scale favours the saver; then something knocks it
    w_ = W(77, "winning") - 1.5; nk = L(78) - .2; FY = -6.6; h = 11.0; py = FY + h*.93; arm = 3.55
    ang = 12*ez(t, w_, 1.4, e=SOFT) + swing(t, w_ + .9, 2.4, 2.4, .9) - 15*ez(t, nk, .8, e=SNAP) + swing(t, nk + .4, 7, 1.5, .8) + drift(t, 2, .5, 5)
    S.camera(rig(t, dict(x=.6, y=.2, d=16, az=9, el=5), (298.9, 2.4, dict(x=0, y=.0, d=19.4, az=-4, el=3)), (w_ - .2, 1.9, dict(d=18.8, x=0, y=.5, az=4)), (nk - .5, 1.6, dict(d=19.4, x=0, az=-4)), seed=77, ap=.24, add=dict(y=-17*T_[2].inn(t), x=17*T_[3].out(t))))
    wall(S, "cream", -14, 24, 22, y=2); S.quad(tex("winlight"), 2, 4, -13.8, w=24, op=.25, blend=1); floor(S, "wood", FY, z=-3, w=80, d=30, shade=1.0, haze=0)
    stand(S, "scale_post", 0, FY, -.4, h, sh=.5); r = math.radians(-ang)
    for s in (-1, 1):
        px, pyy = s*arm*math.cos(r), py + s*arm*math.sin(r); M = G(px, pyy, .1, (0, 0, -swing(t, (w_ if s > 0 else nk) + .2, 4, 1.7, .9))); S.quad(tex("scale_pan"), 0, 0, 0, h=4.55, anchor=(.5, 0), M=M, shadow=(.2, -.2, 18, .3))
        if s < 0: pile72(S, -.25, -3.1, .1, t, 290, .62, M=M, sh=(.06, -.08, 8, .35))
        else:
            for i in range(3): S.quad(tex("dollar"), .04*i, -3.75 + .30*i, .1 + .05*i, w=3.1, r=(0, 0, (-4, 3, -2)[i]), M=M, shadow=(.06, -.08, 8, .35))
    S.quad(tex("scale_beam"), 0, py, .2, w=arm*2*1.068, r=(0, 0, -ang), shadow=(.15, -.2, 16, .35)); ly = lambda s: py + s*arm*math.sin(r) - 5.55
    lab(S, "72¢", -arm, ly(-1), .6, 3, t, 299.5, role="hero", h=1.35); lab(S, "$3", arm, ly(1), .6, 2.4, t, 299.6, c=RED, role="hero", h=1.7)
    lab(S, "ON AVERAGE", 0, 7.7, .3, 6.4, t, W(77, "average") - .3, nk, h=1.0); voice(S, "the saver was winning", 0, 6.2, .3, 9.2, t, W(77, "saver") - .4, nk, c=RED)
    lab(S, "NOT EVERY STUDY AGREED", 0, 7.0, .3, 9.4, t, nk + .15, h=1.25)

def s5(S, t):                                                                         # out West: four percent
    un = W(79, "university") - .5; f4 = W(79, "four") - .3; at_ = L(80) - .4; th = W(80, "three") - .3; f8 = W(80, "four") - .3; Y2 = -20.
    S.camera(rig(t, dict(x=-.4, y=.8, d=14, az=-8, el=-8, ro=3), (304.4, 2.5, dict(x=0, d=18.2, y=.4, az=4, el=-4, ro=0)), (un, 2.0, dict(d=16.8, y=1.0, az=-3)), (f4 - .5, 1.9, dict(d=18.2, y=-.3, az=3)), (at_, 1.9, dict(y=Y2 + .3, d=18.4, az=-3)), (f8 - .3, 1.8, dict(d=17.2, y=Y2 - .2, az=3)), seed=79, ap=.24, add=dict(x=-17*T_[3].inn(t), d=-1.2*T_[4].out(t))))
    S.quad(tex("kraft"), 0, -10, -2.0, w=80, h=64, dof=False)
    m = ez(t, f4 - .35, 1.2); mx = ez(t, un - .1, 1.3); S.quad(tex("map_west"), 5.0*mix(1, .62, mx) - 1.2 + 1.2*mx, mix(.0, 1.4, mx) + 1.6*m, -.6, h=mix(14.5, 12.0, mx) - 2.6*m, r=(0, 0, -2 + drift(t, 3, 1)), shadow=(.25, -.35, 28, .45))
    lab(S, "OUT WEST", 0, 7.7, .2, 7.2, t, W(79, "out") - .2, un - .1, h=1.7)
    u = SNAP((t - un)/.9); S.quad(tex("repnm"), -.6 - 1.2*m - 11*(1 - u), .3 + 3.0*m, .3, w=6.6 - 1.6*m, r=(0, 0, 3 - 16*(1 - u) + 1.5*m), op=min(1, 3*max(0, u)), shadow=(.3, -.4, 30, .5))
    hero(S, "+4%", 0, -4.3, .5, 7.6, t, f4, c=RED); lab(S, "IN MOST OF THE STORES IT STUDIED", 0, -7.0, .4, 9.4, t, W(79, "most") - .3, h=.92)
    lab(S, "THE GIFT", -2.55, Y2 + 7.0, .3, 4.2, t, th - .2, h=1.2, c=RED); hero(S, "$3", -2.55, Y2 + 4.7, .3, 3.0, t, th, c=RED); lab(S, "IT COST YOU", 2.6, Y2 + 7.0, .3, 4.6, t, W(80, "cost") - .3, h=1.2); hero(S, "$4.80", 2.6, Y2 + 4.7, .3, 4.7, t, f8, c=RED); S.quad(tex("bar"), 0, Y2 + .3, .1, w=.09, h=15*ez(t, at_ + .5, .9), tint=INK, op=.7)
    for i in range(3): a = SNAP((t - th - i*.12)/.65); note(S, -2.65 + .1*i, Y2 + 1.7 - 1.55*i + 9*(1 - a), .2 + .1*i, 4.3, (-4, 3, -2)[i] + 24*(1 - a), op=min(1, 4*max(0, a)))
    for i in range(4): a = SNAP((t - f8 - .05 - i*.12)/.65); note(S, 2.65 + .1*(i % 2), Y2 + 1.7 - 1.35*i + 9*(1 - a), .2 + .1*i, 4.3, (3, -3, 4, -2)[i] + 24*(1 - a), op=min(1, 4*max(0, a)))
    for i, (v, x, w) in enumerate(((50, 1.2, 1.5), (10, 2.35, .95), (10, 3.3, .95), (10, 4.2, .95))): a = SNAP((t - f8 - .55 - i*.1)/.6); coin(S, v, x, Y2 - 5.1 + 7*(1 - a), .8, w, rng(i, -14, 14), op=min(1, 4*max(0, a)))

def s6(S, t):                                                                         # never settled; take the kind version; who falls behind
    nv = W(81, "never") - .3; kd = L(82) - .3; sv = W(82, "saver") - .4; q = L(83) - .55; X2 = 20.
    S.camera(rig(t, dict(x=0, y=.8, d=16, az=6, el=-8, ro=-2), (315.5, 2.5, dict(d=19.4, az=-4, el=-4, ro=0)), (kd, 1.9, dict(x=-1.7, y=1.6, d=14.6, az=3)), (sv - .3, 1.8, dict(x=-.4, y=.2, d=18.0, az=-3)), (q, 2.0, dict(x=X2, y=0, d=19, az=-6, el=3)), seed=81, ap=.26, add=dict(d=-.55*T_[4].inn(t), x=17*OUT.out(t))))
    S.quad(tex("desk"), 10, 0, -14, w=120, h=90, dof=False, shade=.9); glow(S, 0, 2, -13.5, 40, .16); f = ez(t, kd + .1, 1.2)
    S.quad(tex("repnm"), 2.7 + 1.2*f, 1.6 - 1.0*f, -.2, w=5.2, r=(0, 0, 5 + 6*f), shadow=(.3, -.4, 30, .5), shade=1 - .55*f, sat=1 - .6*f); S.quad(tex("rep295"), -2.5 + .3*f, 1.8, .1 + .8*f, w=5.2*(1 + .06*f), r=(0, 0, -3 + 2*f), shadow=(.3 + .2*f, -.4 - .2*f, 30 + 10*f, .5))
    hero(S, "0.6%", -2.5, -3.3, .4, 4.4, t, 316.1, c=REDL); o2 = 1; hero(S, "4%", 2.6, -3.3, .4, 3.0, t, 316.3, kd + .3, c=REDL)
    lab(S, "NEVER SETTLED", 0, 7.4, .4, 8.4, t, nv, kd - .1, c=CREAM, h=1.45); voice(S, "the kind version", -1.6, 7.2, .4, 7.4, t, W(82, "kind") - .3, sv, c=CREAM); lab(S, "THE SAVER COMES OUT AHEAD", 0, 7.3, .4, 9.2, t, sv + .1, c=CREAM, h=1.2)
    b = ez(t, sv + .1, .9); S.quad(tex("bar"), -.4, -5.5, .4, w=7.6*b, h=1.35, tint=INK, op=b, shadow=(.1, -.14, 12, .4)) if b > 0 else None; lab(S, "72¢ PAID, $3 BACK", -.4, -5.5, .5, 6.8, t, sv + .3, c=CREAM, h=1.0)
    FY = -6.2; floor(S, "desk", FY, z=-4, w=60, d=30, shade=.9, haze=.4) if False else None; glow(S, X2, 1, -13, 26, .20, "gglow")
    for i in range(4): e = ez(t, q + .2 + i*.12, 1.3); person(S, "gcea"[i], X2 + 1.6 + (i - 1)*2.5 + 3*(1 - e), FY + .2*i, 1.5 - 2.6*i, 8.6, (CREAM if i == 1 else hexc("#57565a")), sh=.5, flip=i % 2 == 1)
    lab(S, "WHO FALLS", X2, 7.6, 0, 7.0, t, W(83, "who") - .3, c=CREAM, h=1.5); hero(S, "BEHIND?", X2, 5.6, 0, 7.8, t, W(83, "behind") - .35, c=CREAM)

SCENES = [(266.2, s1)] + list(zip(C, (s2, s3, s4, s5, s6)))
