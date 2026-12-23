"""Chapter 3, Follow the book. A slate-green desk: the stamps are bought, $2.65 against $3, the crates, the lost stamps, the notice, the folders, the till."""
from cast import *
from film_ch2 import OUT as A0
C = (99.0, 106.1, 115.2, 122.1, 132.5, 139.62, 145.55, 162.0, 169.2); T_ = [Through(c, 1.35) for c in C]; OUT = Through(178.1, 1.4)
def desk(S, y=0, tr=16, d=18, op=.16): S.quad(tex("desk"), 0, y, -2.2, w=60, h=60, dof=False); S.quad(tex("vfade"), 0, y, -2.19, w=60, h=40, op=0); glow(S, 0, y + 2, -2.1, 26, op)

def s1(S, t):                                                                         # nobody prints them here: they are bought by the crate
    b = W(26, "bought"); sh_ = W(26, "s"); FY = -5.6
    S.camera(rig(t, dict(x=0, y=.6, d=14.5, az=-9, el=6), (89.2, 2.4, dict(d=16.5, az=4, el=3)), (b - .6, 1.7, dict(x=.2, y=.2, d=18, az=-5, el=6)), (sh_ - 2.3, 2.0, dict(y=1.2, d=16.8, az=3, el=3)), seed=31, ap=.28, add=dict(y=-17*A0.inn(t), x=17*T_[0].out(t))))
    wall(S, "dim", -16, 18, 20); glow(S, 0, 4, -15, 32, .16, "gglow"); floor(S, "desk", FY, z=-2, w=70, d=36, shade=.85); pool(S, 0, FY + .03, 1, 22, 15, .15)
    # the sheet: green ink drains out on 'did not print'
    n = W(25, "not"); g = 1 - ez(t, n - .15, .8); q = ez(t, b - .35, 1.4); y0 = 1.0 + 11*q
    if q < 1: S.quad(tex("st_sheet"), 0, y0, 0, w=6.4, r=(-6, drift(t, 2, 7), -4 + drift(t, 1, 2)), sat=g, tint=mix((.80, .80, .74), (1, 1, 1), g), shadow=(.3, -.4, 34, .5, -1.5))
    if t > n - .3 and q < 1: a = ez(t, n - .2, .7); S.quad(tex("bar"), 0, y0, .3, w=7.6*a, h=.34, r=(0, 0, 38), tint=CREAM, shadow=(.1, -.12, 10, .4))
    # the crate arrives, sheets fan out of it
    u = SNAP((t - b + .45)/.9); stand(S, "crate", 0, FY, -.6, 6.0, lift=17*(1 - u), sh=.6)
    for i in range(7):
        e = ez(t, b + .25 + i*.16, 1.2); x = (-3.6, 3.7, -2.3, 2.4, -4.3, 4.2, .2)[i]*e; yy = FY + 5.0 + e*(1.7 + rng(i, 0, 2.0))*math.sin(min(1, e)*math.pi*.62); S.quad(tex("st_sheet"), x, yy - .3, -1.4 + .12*i, w=2.5, r=(0, 0, rng(i, -32, 32, 1)*e), op=min(1, e*6), shadow=(.12, -.16, 14, .4)) if e > 0 else None
    lab(S, "SPERRY & HUTCHINSON", 0, 4.35, .8, 9.3, t, W(26, "sperry") - .25, c=CREAM, h=1.15, shadow=(.05, -.07, 16, .8)); hero(S, "S&H", 0, 6.75, .8, 6.8, t, sh_ - .35, c=MANILA, h=3.1, shadow=(.08, -.1, 20, .7))

def s2(S, t):                                                                         # $2.65 on the desk
    tw = W(27, "two"); s6 = W(27, "sixtyfive"); bk = L(28)
    S.camera(rig(t, dict(x=0, y=.6, d=16.5, el=-14, az=-5, ro=2), (98.6, 2.6, dict(d=17.6, el=-8, az=4, ro=-1)), (tw - .6, 1.8, dict(y=.2, d=16.2, az=-3)), (bk - .3, 1.9, dict(d=18.2, y=-.4, az=3, el=-5)), seed=33, ap=.3, add=dict(x=17*T_[0].inn(t), y=17*T_[1].out(t))))
    desk(S); k = ez(t, bk - .2, 1.2); y = 2.0 + 2.6*k; lab(S, "1,200 STAMPS COST THE STORE", 0, 7.0, .2, 9.2, t, W(27, "twelve") - .2, bk - .2, c=MANILA, h=.95)
    for i in range(12):                                                              # twelve sheets of a hundred
        a = SNAP((t - 98.75 - i*.075)/.7); g = ez(t, tw - .75 + i*.035, .9)
        if a > 0 and g < 1: S.quad(tex("st_sheet"), (i % 4 - 1.5)*2.3 + rng(i, -.1, .1), 3.6 - (i // 4)*2.75 - 15*g + 8*(1 - a), .05 + .01*i, w=2.05, r=(0, 0, rng(i, -5, 5, 1) + 30*(1 - a)), op=min(1, 3*a), shadow=(.08, -.12, 12, .4))
    for i in range(2): u = SNAP((t - tw + .5 - i*.18)/.7); note(S, -.3 + .7*i, y + 1.6 - .9*i, .1 + .1*i + 6*(1 - u), 7.0, -5 + 9*i + 25*(1 - u), op=min(1, 3*max(u, 0)))
    for i, (v, x, w) in enumerate(((50, -2.7, 2.5), (10, .1, 1.75), (5, 2.5, 2.0))): u = SNAP((t - s6 + .45 - i*.16)/.65); coin(S, v, x, y - 2.3, .35 + 7*(1 - u), w, rng(i, -20, 20)*u + 200*(1 - u), op=min(1, 3*max(u, 0)))
    c = 2.0*ez(t, tw - .35, .8) + .65*ez(t, s6 - .35, .8); o = ez(t, tw - .4, .4); digits(S, f"${c:.2f}", 0, add_(t, -3.7, (bk - .2, 1.2, 2.5)), .8, 2.7, CREAM, o, blur=14*(1 - o), shadow=(.08, -.1, 18, .6)) if o else None
    if k: S.quad(tex("bk_cover"), 0, -14.0 + 8.0*ez(t, bk - .1, 1.3), .7, w=3.9, r=(0, 0, 6 - 8*ez(t, bk, 1.6)), shadow=(.25, -.3, 26, .5))
    for i in range(3): stamp(S, (-5.2, 5.5, 5.0)[i], (-6.4, 4.8, -8.5)[i] + drift(t, i, .3), (4.2, 5, 5.4)[i], 2.1, (22, -14, 30)[i] + drift(t, i + 2, 5), shade=.75)

def s3(S, t):                                                                         # the scale tips the wrong way
    a = W(29, "sixtyfive") - 1.0; b = W(29, "three") - .5; FY = -6.4; ang = -11*ez(t, a + .35, 1.2, e=SOFT) + 21*ez(t, b + .4, 1.5, e=SOFT) + swing(t, b + 1.2, 2.2, 2.6, .7) + drift(t, 2, .5, 5)
    S.camera(rig(t, dict(x=0, y=-1.4, d=16, az=9, el=4), (105.7, 2.4, dict(y=.2, d=20.0, az=-5)), (b - .4, 2.0, dict(d=19.0, x=.25, az=3)), (L(30) - .3, 2.4, dict(d=18.4, y=.9, x=0, az=-3, el=2)), seed=35, ap=.26, add=dict(y=17*T_[1].inn(t), x=-17*T_[2].out(t))))
    wall(S, "dim", -16, 18, 20); glow(S, 0, 3, -15, 32, .20, "gglow"); floor(S, "desk", FY, z=-2, w=70, d=36, shade=.85); pool(S, 0, FY + .03, 1, 20, 14, .18); h = 11.0; py = FY + h*.93
    stand(S, "scale_post", 0, FY, -.4, h, sh=.5); r = math.radians(-ang); arm = 3.55
    for s in (-1, 1):
        px, pyy = s*arm*math.cos(r), py + s*arm*math.sin(r)*1; ph = 4.55; sw = -swing(t, (a if s < 0 else b) + .5, 3.2, 1.7, .9)
        M = G(px, pyy, .1, (0, 0, sw)); S.quad(tex("scale_pan"), 0, 0, 0, h=ph, anchor=(.5, 0), M=M, shadow=(.2, -.2, 18, .3))
        if s < 0:
            for i, (n, x, y, w) in enumerate((("dollar", -.1, -3.55, 3.2), ("dollar", .15, -3.3, 3.2), ("coin50", -.75, -3.0, 1.25), ("coin10", .35, -2.95, .9), ("coin5", 1.05, -3.0, 1.0))): u = SNAP((t - a - i*.10)/.7); S.quad(tex(n), x, y + 9*(1 - u), .1 + .04*i, w=w, r=(0, 0, rng(i, -7, 7)), M=M, op=min(1, 4*max(0, u)), shadow=(.06, -.08, 8, .35))
        else:
            for i, (n, x, hh) in enumerate((("lamp", -.55, 3.3), ("glass", .75, 1.6))): u = SNAP((t - b - i*.14)/.75); S.quad(tex(n), x, -3.75 + 10*(1 - u), .1 + .05*i, h=hh, anchor=(.5, 1), M=M, op=min(1, 4*max(0, u)), shadow=(.06, -.08, 8, .35))
    S.quad(tex("scale_beam"), 0, py, .2, w=arm*2*1.068, r=(0, 0, -ang), shadow=(.15, -.2, 16, .35))
    ly = lambda s: py + s*arm*math.sin(r) - 5.55
    lab(S, "$2.65", -arm, ly(-1), .6, 3.2, t, a + .1, c=CREAM, role="hero", h=1.35, shadow=(.05, -.07, 14, .7)); lab(S, "$3", arm, ly(1), .6, 2.4, t, b + .1, c=hexc("#35c47f"), role="hero", h=1.75, shadow=(.05, -.07, 14, .7))
    lab(S, "STORE PAYS", -2.75, 7.0, .3, 4.3, t, W(29, "store") - .2, c=CREAM, h=.95); lab(S, "YOU GET", 2.95, 7.0, .3, 3.4, t, W(29, "you") - .2, c=hexc("#35c47f"), h=.95)
    voice(S, "how does it stay alive?", 0, 5.55, .8, 9.0, t, W(30, "stay") - .5, c=MANILA, shadow=(.05, -.07, 14, .6))

def s4(S, t):                                                                         # shop price; then the warehouse
    w = W(32, "wholesale"); FY = -5.0; pb = ez(t, L(32) - .45, 2.0)
    S.camera(rig(t, dict(x=.7, y=-.4, d=10.5, az=9, el=2), (114.8, 2.4, dict(d=13.5, az=-4, x=.5, y=-.2)), (L(32) - .45, 2.1, dict(x=0, y=5.2, z=-6, d=33, az=4, el=8, f=-3)), seed=37, ap=.26, add=dict(x=-17*T_[2].inn(t), y=17*T_[3].out(t))))
    wall(S, "wood", -26, 24, 26, shade=.42, y=6); floor(S, "wood", FY, z=-8, w=90, d=60, shade=.55); pool(S, 0, FY + .04, 0, 14, 10, .3*(1 - .5*pb)); glow(S, 0, 10, -25, 44, .14*pb)
    for r in range(3, -1, -1):
        for c in range(-3, 4):
            for lv in range(5 - (abs(c) + r) % 2):
                if r == 0 and abs(c) < 1: continue
                x, z = c*5.4 + (r % 2)*1.4 + (1.9 if c > 0 and r == 0 else -1.9 if c < 0 and r == 0 else 0), -5.6*r - 3.4; S.quad(tex("crate"), x + rng(r*31 + c*7 + lv, -.14, .14), FY + lv*4.05, z, h=4.7, anchor=(.5, 1), shade=(.92 - .09*r)*mix(.13, 1, pb), sat=.85)
    stand(S, "lamp", -.4, FY, 0, 7.2, sh=.6); u = ez(t, W(31, "three") - .9, .9); tag(S, "tag_3", 2.35, -.2 + 9*(1 - u), .5, 4.0, rz=-3 + swing(t, W(31, "three") - .15, 10, 1.7, 1.0), string=(.5, 1.0 + 9*(1 - u), .1))
    hero(S, "WHOLESALE", 0, 14.4, -5.0, 17.5, t, w - .45, c=CREAM, shadow=(.1, -.14, 26, .7)); lab(S, "S&H PAID", 0, 17.0, -5.0, 6.4, t, L(32) + .1, c=MANILA, h=1.7, shadow=(.1, -.14, 26, .7))

def s5(S, t):                                                                         # the 1957 report; a row of coins, half to two thirds of it
    rp = L(33) - .5; co = W(34, "spent") - .5; hf = W(34, "half"); tt = W(34, "two"); mv_ = ez(t, L(34) - .35, 1.6)
    S.camera(rig(t, dict(x=0, y=.4, d=15, el=-14, az=6, ro=-3), (121.6, 2.4, dict(d=16.8, el=-7, az=-4, ro=1)), (W(33, "government") - .3, 1.9, dict(y=1.6, d=13.4, az=2)), (L(34) - .45, 1.9, dict(y=-.4, d=18.0, az=3, ro=0)), (hf - .3, 2.2, dict(d=16.6, y=-1.0, az=-3)), seed=39, ap=.28, add=dict(y=17*T_[3].inn(t), x=17*T_[4].out(t))))
    desk(S, op=.2); u = SNAP((t - rp)/.9); S.quad(tex("rep147"), 0 - 2.95*mv_, .3 + 5.2*mv_, .1 + 5*(1 - u), w=8.2 - 4.7*mv_, r=(0, 0, 20*(1 - u) - 2 - 3*mv_), op=min(1, 3*max(0, u)), shadow=(.3, -.4, 34, .5))
    lab(S, "STAMP COMPANIES", 2.35, 6.4, .4, 5.0, t, L(34) - .1, c=CREAM, h=.95); lab(S, "SPENT ON GOODS", 2.35, 5.2, .4, 5.0, t, W(34, "spent") - .2, c=MANILA, h=.95)
    for i in range(12):
        c, r = i % 4, i // 4; a = SNAP((t - co - i*.05)/.6); go = (ez(t, hf - .35 + i*.05, .7) if i < 6 else ez(t, tt - .2 + (i - 6)*.09, .7) if i < 8 else 0); lit = go; x = (c - 1.5)*2.35; y = 1.5 - r*2.35; coin(S, 50, x, y + 12*(1 - a), .2 + .8*pulse(t, (hf - .3 + i*.05) if i < 6 else (tt - .2), .25, .45)*(i < 8), 2.1, rng(i, -14, 14), op=min(1, 3*max(0, a)), tint=mix((1, 1, 1), (.42, 1.02, .66), lit), shade=1 - .45*(1 - lit)*ez(t, hf - .4, .8))
    voice(S, "half", -2.6, -5.3, .5, 3.0, t, hf - .3, c=hexc("#5fdc9c"), h=1.9); lab(S, "TO", -.35, -5.2, .5, 1.2, t, W(34, "to") - .1, c=CREAM, h=.95); voice(S, "two thirds", 2.55, -5.3, .5, 4.6, t, tt - .25, c=hexc("#5fdc9c"), h=1.9)

def s6(S, t):                                                                         # stamps blow away; a trillion
    tr = W(36, "trillion"); S.camera(rig(t, dict(x=0, y=.2, d=16, az=-7, el=2), (132.1, 2.4, dict(d=17.8, az=4)), (L(36) - .5, 2.0, dict(d=16.6, y=.7, az=-4)), (tr - .3, 2.0, dict(d=18.4, y=.4, az=3)), seed=41, ap=.3, add=dict(x=17*T_[4].inn(t), y=-17*T_[5].out(t))))
    wall(S, "dim", -16, 18, 20); glow(S, 0, 1, -15, 34, .2, "gglow"); k = ez(t, L(36) - .5, 1.5); w = 4.6
    book(S, G(-2.4, -1.0 - 14*k, 0, (0, 8*math.sin(t*.7), -5 + drift(t, 4, 3))), w, "bk_full", 172 - 10*math.sin(t*1.2), sh=(.3, -.4, 30, .4))
    for i in range(46):
        t0 = 131.9 + i*.115; q = (t - t0)/rng(i, 2.6, 3.8)
        if 0 < q < 1: e = q*q*(3 - 2*q); s = rng(i, -1, 1, 1); x = -1.2 + rng(i, -1, 3, 2) + (4 + 9*rng(i, 0, 1, 3))*e*(.4 + .6*(s > -.5)) + .9*math.sin(q*7 + i); y = -1 + rng(i, -2.6, 2.6, 4) + 13*e*rng(i, .5, 1.1, 5); z = .5 + rng(i, -6, 8, 6)*e; stamp(S, x, y, z, .95, rng(i, -20, 20, 7) + 260*e*s, rx=160*e*rng(i, .4, 1, 8), ry=220*e*s, op=min(1, q*7)*(1 - ez(q, .8, .2)), sat=1 - .35*e)
    lab(S, "MORE THAN", 0, 7.35, .5, 5.4, t, W(36, "more") - .2, c=MANILA, h=1.0)
    for i, s in enumerate(("1,", "000,", "000,", "000,", "000")): S.word(textw(s, "hero", (2.05, 7.2, 7.2, 7.2, 6.3)[i]), (-2.57, 0, 0, 0, -.42)[i], 4.55 - i*2.42 - .8, .4, tint=CREAM if i else hexc("#5fdc9c"), fn=rise(t, tr - 1.1 + i*.17, 2.2), shadow=(.08, -.1, 18, .5))

def s7(S, t):                                                                         # a sheet of a hundred: fourteen go grey
    ft_ = W(37, "fourteen"); S.camera(rig(t, dict(x=0, y=.4, d=15, el=-12, az=7, ro=3), (139.2, 2.6, dict(d=18.0, el=-5, az=-3, ro=-1)), (ft_ - .6, 2.0, dict(d=16.2, y=-.4, az=3, ro=0)), (143.4, 2.2, dict(d=17.4, az=-2, y=.1)), seed=43, ap=.26, add=dict(y=-17*T_[5].inn(t), x=17*T_[6].out(t))))
    desk(S, op=.2); W0 = 8.6; c = W0/10; ch = c*1.18; sel = [3, 11, 18, 24, 37, 42, 46, 59, 63, 65, 78, 82, 90, 97]
    for i in range(100):
        cx, r = i % 10, i // 10; a = SNAP((t - 138.75 - (cx + r)*.045)/.65); q = sel.index(i) if i in sel else -1; g = ez(t, ft_ - .2 + q*.07, .5) if q >= 0 else 0; f = ez(t, ft_ + .9 + q*.05, 1.6)*(q >= 0); x = (cx - 4.5)*c; y = 3.7 - (r + .5)*ch + 9*(1 - a)
        stamp(S, x + rng(i, -.3, .3)*f, y - .22*f, .05 + 1.2*f, c*1.02, rng(i, -24, 24)*f, sat=1 - g, tint=mix((1, 1, 1), (.62, .62, .60), g), op=min(1, 3*max(0, a)), sh=(.03 + .12*f, -.04 - .16*f, 5 + 8*f, .3))
    hero(S, "14 IN 100", 0, 6.45, .5, 9.0, t, ft_ - .15, c=CREAM); lab(S, "NOT REDEEMED", 0, 4.75, .5, 6.0, t, W(37, "redeemed") - .5, c=MANILA, h=1.0); dateline(S, "U.S. SUPREME COURT, 1972", 0, -7.15, .6, t, W(37, "supreme") - .2, w=8.0)

def s8(S, t):                                                                         # one empty square; the notice inside the cover
    cv = L(39) - .3; wB = 6.9; n1 = L(40); own = W(40, "belonged"); pst = W(41, "paste"); bk = W(41, "bring"); mv_ = ez(t, cv, 1.7); kN = wB/1290; ly = lambda i: (920 - (500 + i*150))*kN + .2
    S.camera(rig(t, dict(x=.2, y=.2, d=15.5, az=-7, el=-6, ro=2), (145.1, 2.4, dict(d=17.4, az=4, ro=0)), (W(38, "wasnt") - .4, 1.9, dict(x=1.7, y=-1.0, d=12.2, az=-3)), (cv - .1, 1.9, dict(x=-3.45, y=.4, d=15.4, az=5, el=-3)), (n1 - .2, 2.0, dict(x=-3.4, y=1.2, d=13.8, az=-3)), (L(41) - .4, 2.0, dict(x=-3.4, y=1.0, d=12.4, az=3)), (pst - .4, 2.2, dict(y=-.9, d=12.4, az=-2)), seed=45, ap=.26, add=dict(x=17*T_[6].inn(t), y=17*T_[7].out(t))))
    desk(S, op=.2); X = -3.35 + 3.3*mv_
    def pg(M):
        cx, cy = cell(23, wB); p = pulse(t, W(38, "full") - .2, .4, .6) + pulse(t, W(38, "value") - .3, .4, .8); S.quad(tex("dash"), cx, cy, .04, w=1.12, h=1.32, M=M, tint=AMBER, op=.25 + .75*min(1, p))
    op = 178.0; book(S, G(X, .2, 0, (0, 0, -1)), wB, "bk_one", op, inside="notice", draw=pg, sh=(.3, -.4, 34, .5))
    v = ez(t, W(38, "no") - .3, .6)*(1 - ez(t, cv + .1, .5))
    if v > 0: S.quad(tex("bar"), 1.9, -5.25, .9, w=5.9*v, h=1.15, tint=INK, shadow=(.12, -.16, 16, .4)); lab(S, "NO REDEMPTION VALUE", 1.9, -5.25, 1.0, 5.2, t, W(38, "no") - .15, cv, c=CREAM, h=.82)
    # a green light runs over the line that is being read
    for (i0, i1, ta, te) in ((0, 1, L(41) - .1, pst - .15), (3, 4, pst - .25, bk - .1), (5, 6, bk - .2, 200)):
        for i in range(i0, i1 + 1):
            e = ez(t, ta + (i - i0)*.25, .7)*(1 - ez(t, te, .5)); 
            if e > 0: wl = (3.9, 4.45, 4.7, 4.45, 5.25, 5.0, 4.15)[i]; S.quad(tex("bar"), X - wB + .62 + wl*e/2, ly(i) - .02, .30, w=wl*e, h=.62, tint=GREEN, op=.30)
    u = ez(t, W(40, "not") - .4, .7)*(1 - ez(t, L(41) - .5, .5))
    if u > 0: S.quad(tex("bar"), X - wB/2, 6.35, .5, w=7.2*u, h=1.35, tint=INK, shadow=(.12, -.16, 16, .4)); lab(S, "THE STAMPS ARE NOT YOURS", X - wB/2, 6.35, .6, 6.5, t, W(40, "not") - .3, L(41) - .5, c=CREAM, h=.85)

def s9(S, t):                                                                         # forty-three court orders
    f0 = 162.25; f1 = W(42, "fortythree"); n = 43; ts = [f0 + (f1 + .25 - f0)*(i/42)**.60 for i in range(n)]
    S.camera(rig(t, dict(x=0, y=-1.0, d=15.5, az=-8, el=4), (161.6, 2.4, dict(d=17.0, az=4, y=-.6)), (f0 - .3, 2.6, dict(d=19.5, y=.6, az=-4)), (f1 - .4, 2.0, dict(d=18.0, az=3, y=.8)), (W(42, "traded") - .8, 1.9, dict(d=16.8, az=-3)), seed=47, ap=.24, add=dict(y=17*T_[7].inn(t), x=-17*T_[8].out(t))))
    wall(S, "dim", -16, 18, 20); glow(S, 0, 4, -15, 34, .2, "gglow"); FY = -8.2; floor(S, "desk", FY, z=-2, w=70, d=36, shade=.85)
    S.quad(tex("blob"), 0, FY + .03, .5, w=11, h=5, r=(-90, 0, 0), op=.6); c = 0
    for i, a in enumerate(ts):
        u = (t - a)/.5
        if u <= 0: continue
        e = SNAP(u); c = i + 1; y = FY + 2.7 + i*.105; S.quad(tex("folder"), rng(i, -.75, .75), y + 11*(1 - e), -1.2 + i*.06, w=7.2, r=(0, 0, rng(i, -7, 7, 1) + 30*(1 - e)*rng(i, -1, 1, 2)), op=min(1, 4*u), shade=.80 + .20*(i/42), shadow=(.08, -.1, 10, .35))
    cc = sum(ez(t, a + .1, .3, e=SOFT) for a in ts); o = ez(t, f0 - .1, .4); digits(S, str(int(round(cc))), 0, 5.6, 1.4, 4.2, CREAM, o, blur=14*(1 - o), shadow=(.1, -.13, 20, .6)) if o else None
    lab(S, "COURT ORDERS SOUGHT", 0, 3.15, 1.5, 8.6, t, W(42, "court") - .3, c=MANILA, h=1.05, shadow=(.05, -.07, 14, .7)); lab(S, "IN NINE YEARS", 0, 7.65, 1.4, 5.6, t, W(42, "nine") - .1, c=CREAM, h=.8)

def s10(S, t):                                                                        # the tag comes off the pot and goes to the store; the till is empty
    g = W(43, "gift"); st = L(44); wh = L(45); X2 = 15.0; cu = ez(t, g - .1, 1.0); fly = ez(t, st - .75, 1.5); FY = -4.9
    S.camera(rig(t, dict(x=0, y=.8, d=15, az=-7, el=2), (168.8, 2.4, dict(d=16.6, az=4, y=.4)), (st - .85, 1.8, dict(x=X2, y=.6, d=17.8, az=-4)), (wh - .45, 1.9, dict(x=X2, y=-2.6, z=4.5, d=12.8, az=3, el=8, f=5)), seed=49, ap=.26, add=dict(x=-17*T_[8].inn(t), y=-17*OUT.out(t))))
    wall(S, "dim", -16, 18, 40, y=2); glow(S, 0, 3, -13, 26, .22, "gglow"); glow(S, X2, 3, -13, 30, .22); floor(S, "desk", FY, z=-2, w=110, d=36, shade=.9); pool(S, 0, FY + .03, 0, 14, 9, .2)
    stand(S, "pot", -.9, FY, 0, 7.4); tx = mix(3.0, X2 + .3, fly); ty = mix(2.6, 2.05, fly) + 3.2*math.sin(math.pi*fly) - .6*math.sin(math.pi*cu)*(1 - fly); fl = 180*ez(t, st - .5, 1.1)
    stand(S, "store_b_on", X2, FY, -1.0, 8.6, sh=.5)
    nm = "tag_gift" if fl < 90 else "tag_store"; S.quad(tex(nm), tx, ty, .8 + 2.2*math.sin(math.pi*fly), h=mix(5.2, 4.8, fly), anchor=(.5, 144/1180), r=(0, fl if fl < 90 else fl - 180, -4 + swing(t, 169.5, 7, 2.0, .6) - 14*cu*(1 - fly) + swing(t, st + .75, 9, 1.6, 1.2)), shadow=(.2, -.25, 20, .4, -.4), shade=1 - .3*math.sin(math.radians(fl)))
    if cu < 1: S.ribbon(tex("string"), curve([(.55, 1.75, .1), (1.6, 1.4 - cu, .6), (3.0, 2.62, .82)], 30), .06, b=1 - cu) 
    if fly > .9: S.quad(tex("dot"), tx, ty + .02, .95, w=.34, tint=AMBER, shadow=(.05, -.07, 6, .5))
    e = ez(t, wh - .5, 1.2); op_ = ez(t, W(45, "money") - .5, .55)
    if e > 0: S.quad(tex("blob"), X2 + .3, -8.2, 5, w=10, h=5, r=(-90, 0, 0), op=.5*e); S.quad(tex("till"), X2, -8.1 - 9*(1 - e), 5, h=6.8, anchor=(.5, 1), op=1 - op_, shadow=(.2, -.2, 20, .4)) if op_ < 1 else None; S.quad(tex("till_open"), X2, -8.1 - 9*(1 - e) - .3*op_, 5.02, h=6.8*1.02, anchor=(.5, 1), op=op_) if op_ > 0 else None

SCENES = [(89.8, s1)] + list(zip(C, (s2, s3, s4, s5, s6, s7, s8, s9, s10)))
