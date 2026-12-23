"""Chapter 7, Down go prices. Kraft and dusk: a chain gives up its stamps, the boycotts, the stamp burning, the empty books, and one word in quotation marks."""
from cast import *
from film_ch6 import OUT as A0
C = (405.65, 410.95, 417.25, 430.55, 434.75, 445.3, 451.0, 462.35, 467.05, 475.95); T_ = [Through(c, 1.25) for c in C]; OUT = Through(480.0, 1.3); LG = hexc("#35c47f"); MAN = hexc("#d9b27a"); DK = hexc("#24382e"); PAP = hexc("#d9d0bb"); SHD = (.05, -.07, 16, .6)
def shopfront(S, n, x, y, z, h, ry=0, op=1., **k): S.quad(tex("blob"), x, y + .02, z + .5, w=h*1.5, h=h*.45, r=(-90, 0, 0), op=.45*op); return S.quad(tex(n), x, y, z, h=h, anchor=(.5, 1), r=(0, ry, 0), op=op, **k)
def dropban(S, n, x, y, z, w, t, t0, hold=.65):                                        # a banner loses one corner, swings, and falls
    if t < t0: S.quad(tex(n), x, y, z, w=w, r=(0, 0, 0), anchor=(.5, 0), shadow=(.12, -.2, 14, .4)); return
    f = max(0, t - t0 - hold)**2*14
    if f < 40: S.quad(tex(n), x - w/2, y - f, z, w=w, r=(0, 0, -64*SNAP((t - t0)/.7) + swing(t, t0 + .5, 9, .9, 1.2)), anchor=(0, 0), shadow=(.12, -.2, 14, .4))

def s1(S, t):                                                                         # had enough; the chain asks; four in a hundred
    en = W(100, "enough") - .7; wb = L(101) - .45; q4 = L(102) - .85; f4 = W(102, "four") - .3; X1, X2 = 26., 64.; FY = -5.2
    S.camera(rig(t, dict(x=0, y=1.0, d=16, az=-9, el=3), (393.6, 2.5, dict(d=19.6, az=4, y=1.2)), (wb, 2.0, dict(x=X1 - 6.2, y=.3, d=15.5, az=-3)), (wb + 1.5, 2.6, dict(x=X1 + 7.2, d=13.5, az=3)), (q4, 2.0, dict(x=X2, y=0, d=18.6, az=-4)), (f4 - .1, 1.8, dict(d=17.4, y=.5, az=3)), seed=101, ap=.24, add=dict(x=-17*A0.inn(t), y=-17*T_[0].out(t))))
    S.quad(tex("kraft"), 30, 2, -16, w=190, h=80, dof=False, shade=.95); S.quad(tex("winlight"), 4, 5, -15.8, w=22, op=.16, blend=1)
    floor(S, "cream", FY, z=-3, w=160, d=36, shade=.72, haze=0) if t < wb + 1.6 else None
    shopfront(S, "store_a_on", 0, FY, 0, 7.6, sat=.9) if t < wb + 1.6 else None
    if t < wb + 1.6: dropban(S, "banner2", 0, FY + 8.9, .5, 7.2, t, en); lab(S, "1965", 0, 7.4, .4, 5.0, t, W(100, "1965") - .2, h=2.4, role="hero")
    if wb - .3 < t < q4 + 1.8: S.quad(tex("ph_wald"), X1, .3, 0, w=31, r=(0, 0, 1), shadow=(.4, -.5, 40, .5, -1)); dateline(S, "A WALDBAUM'S BANNER, 1964", X1 + 7.2, -5.7, 1.2, t, W(101, "waldbaums") - .1, w=7.6)
    if t > q4 - .3:
        S.quad(tex("ledger"), X2, 0, -1.2, w=30, h=40, dof=False, shade=.9); sel = (12, 37, 58, 83)
        for i in range(100):
            c, r = i % 10, i // 10; a = SNAP((t - q4 - .15 - (c + r)*.035)/.6); k = sel.index(i) if i in sel else -1; g = ez(t, f4 + k*.12, .5) if k >= 0 else 0; x = X2 + (c - 4.5)*.98; y = 1.7 - r*.86
            if a > 0: S.quad(tex("survey"), x, y + 6*(1 - a), .05 + .5*g, w=.90*(1 + .28*g), r=(0, 0, rng(i, -3, 3)), op=min(1, 3*a), tint=mix((1, 1, 1), (.12, .85, .45), g), shadow=(.04, -.06, 6, .35))
        hero(S, "ONLY 4%", X2, 6.6, .3, 8.8, t, f4 - .1, c=GREEN); lab(S, "DEFINITELY WANTED STAMPS", X2, 4.35, .3, 9.0, t, W(102, "definitely") - .3, h=1.05); lab(S, "BY THE CHAIN'S OWN COUNT", X2, -7.8, .3, 7.6, t, W(102, "said") - .1, c=hexc("#4c5c53"), h=.75)

def s2(S, t):                                                                         # out go the stamps; the newspaper
    th = W(103, "threw") - .3; nw = W(103, "newspaper") - .55; dn = W(103, "down") - .5
    S.camera(rig(t, dict(x=0, y=0, d=17, az=6, el=-8, ro=-2), (405.1, 2.3, dict(d=18.4, az=-4, ro=0)), (nw - .1, 1.9, dict(d=17.4, az=3, el=-4)), (dn, 1.8, dict(d=14.0, y=2.6, az=-2)), seed=103, ap=.28, add=dict(y=17*T_[0].inn(t), x=17*T_[1].out(t))))
    S.quad(tex("wood"), 0, 0, -1.6, w=50, h=50, dof=False, shade=.62)
    for i in range(38):
        q = ez(t, th + rng(i, 0, .55), .95); x = rng(i, -5.2, 5.2, 1); y = rng(i, -8.4, 8.4, 2)
        if q < 1: stamp(S, x - 17*q, y + rng(i, -1, 1, 3)*3*q, .1 + .02*i + 2*math.sin(math.pi*q), 1.9, rng(i, -40, 40, 4) - 160*q, sat=1)
    q = ez(t, th + .15, 1.0); S.quad(tex("bk_cover"), -.4 - 18*q, -.3, 1.0, w=5.4, r=(0, 0, 6 - 40*q), shadow=(.3, -.4, 30, .5)) if q < 1 else None
    u = SNAP((t - nw)/1.0); S.quad(tex("news"), .1 + 15*(1 - u), .2, .3 + 2*(1 - u), w=9.2, r=(0, 0, -2.5 + 26*(1 - u)), op=min(1, 3*max(0, u)), shadow=(.35, -.45, 36, .55)) if u > 0 else None

def picket(S, n, x, y, z, w, u, t, k, op=1.):                                          # a sign on a stick, bobbing
    b = .22*math.sin(t*4.2 + k*1.9); rz = 3.5*math.sin(t*2.1 + k*2.3); M = G(x, y - 9*(1 - u) + b, z, (0, 0, rz)); S.quad(tex("plank"), 0, -1.0, -.05, w=.34, h=6.6, M=M, shade=.8, op=op); S.quad(tex(n), 0, 2.6, 0, w=w, M=M, shadow=(.15, -.2, 16, .45), op=op)
def s3(S, t):                                                                         # prices climb; pickets everywhere
    cl = W(104, "climbing") - .75; hw = W(104, "housewives") - .55; al = W(104, "all") - .45; FY = -7.6
    S.camera(rig(t, dict(x=0, y=1.4, d=15.5, az=-7, el=-2), (410.4, 2.4, dict(d=18.2, az=4)), (hw - .2, 2.0, dict(d=20, y=.2, z=0, az=-4, el=0)), (al - .2, 2.2, dict(d=33, y=3.4, z=-4, az=3, el=8)), seed=105, ap=.22, add=dict(x=-17*T_[1].inn(t), d=-1.2*T_[2].out(t))))
    S.quad(tex("sky"), 0, 12, -72, w=300, h=130, dof=False, tint=(1.0, .88, .74)); floor(S, "cream", FY, z=-20, w=140, d=90, shade=.66, haze=0)
    up = ez(t, hw - .1, 1.0)
    for i, (n, x) in enumerate((("shelf5", -3.0), ("shelf0", 2.7), ("shelf3", -2.6), ("shelf1", 2.9))):
        a = SNAP((t - 410.3 - i*.13)/.7); c = ez(t, cl + i*.12, 1.3); y = (4.6, 3.4, -.7, -1.9)[i] + 1.9*c + 14*up - 7*(1 - a); S.quad(tex(n), x, y, -.5 + .2*i, w=4.9, r=(0, 0, rng(i, -4, 4) + 3*math.sin(t*1.6 + i)), op=min(1, 3*max(0, a)), shadow=(.2, -.3, 22, .4)) if up < 1 else None
        s = SNAP((t - cl - .15 - i*.16)/.5)
        if s > 0 and up < 1: S.quad(tex("sticker"), x + 1.9, y + 1.2, .2 + .2*i + 2*(1 - s), w=2.1, r=(0, 0, 12 - 60*(1 - s)), op=min(1, 4*s), shadow=(.1, -.14, 12, .4))
    for r in range(4, -1, -1):
        for i in range(-3 - r, 4 + r):
            if r == 0 and abs(i) > 1: continue
            z = -1.0 - 5.2*r; x = i*3.5 + (1.7 if r % 2 else 0); k = i*3 + r*7; a = SNAP((t - (hw + .1 + .12*abs(i) if r < 1 else al - .7 + .16*r + .05*abs(i)))/.85)
            if a > 0: picket(S, f"sign{(i + r) % 3}", x + .5, FY + 6.3, z - .1, 3.5, a, t, k); person(S, "ecdaeg"[(i*2 + r*3) % 6], x - .5, FY - 7*(1 - a) + .1*abs(math.sin(t*4.2 + k)), z, 5.6, mix(DK, hexc("#6f7c70"), r/5), sh=.4, flip=(i + r) % 2 == 0)
    lab(S, "ALL OVER THE COUNTRY", 0, 12.6, -4, 15.0, t, al, h=2.4) if True else None
    lab(S, "1966", 0, 7.5, -.4, 5, t, W(104, "year") - .2, hw - .2, role="hero", h=2.1)

def s4(S, t):                                                                         # one jar of olives
    jar = W(106, "one") - .45; f4 = W(106, "four") - .35; qt = W(107, "stick") - .5; FY = -5.4
    S.camera(rig(t, dict(x=0, y=.2, d=15, az=8, el=3), (416.7, 2.4, dict(d=18.4, az=-4)), (jar - .1, 1.9, dict(d=14.2, y=-.9, az=4)), (f4 + .9, 1.8, dict(d=16.6, y=.2, az=-3)), (qt - .1, 1.9, dict(d=18.0, y=.6, az=3)), (W(107, "let") - .4, 1.8, dict(d=15.6, y=1.6, az=-2)), seed=107, ap=.26, add=dict(d=.6*T_[2].inn(t)*-1, x=17*T_[3].out(t))))
    wall(S, "cream", -9, 26, 20); S.quad(tex("winlight"), 2.5 - .06*(t - 417), 3, -8.8, w=20, op=.3, blend=1); S.quad(tex("blob"), 0, FY - .8, -2, w=15, h=3, op=.4); S.quad(tex("plank"), 0, FY - .3, 0, w=15, h=.75)
    for n, x, hh in (("can2", -4.4, 3.5), ("cereal", 4.6, 6.0)): stand(S, n, x, FY, -2.2, hh, sh=.35, shade=.9)
    stand(S, "olives", 0, FY, 0, 6.6, sh=.55)
    lab(S, "DENVER, 1966", 0, 5.6, .2, 7.4, t, W(105, "denver") - .5, f4 - .2, h=1.5); dateline(S, "AS TOLD BY LIFE MAGAZINE", 0, 4.1, .2, t, W(105, "life"), f4 - .2, w=7.8)
    for i in range(4): s = SNAP((t - f4 - i*.24)/.45); S.quad(tex("sticker"), (-1.0, .95, -.75, .9)[i], FY + (3.7, 3.0, 1.75, 1.15)[i], .3 + .1*i + 3*(1 - s), w=1.75, r=(0, 0, (-10, 9, 6, -8)[i] - 50*(1 - s)), op=min(1, 4*max(0, s)), shadow=(.08, -.12, 10, .45)) if s > 0 else None
    hero(S, "4 TIMES", 0, 4.75, .3, 6.8, t, f4 + .1, qt - .2, c=GREEN); lab(S, "IN ONE MONTH", 0, 3.0, .3, 5.2, t, W(106, "month") - .45, qt - .2, h=.95)
    u = SNAP((t - qt)/.95); S.quad(tex("quote"), 0, 4.3 + 12*(1 - u), 1.2, w=8.9, r=(0, 0, -2 + 14*(1 - u)), op=min(1, 3*max(0, u)), shadow=(.35, -.45, 36, .5)) if u > 0 else None

def s5(S, t):                                                                         # five chains
    five = W(108, "five") - 1.0; FY = -6.0; P = [(0, -2), (-5.6, -11), (5.6, -11), (-9.5, -22), (9.5, -22)]
    S.camera(rig(t, dict(x=0, y=1.0, d=17, az=-7, el=3), (430.0, 2.6, dict(d=27, y=2.4, z=-5, az=4, el=6)), (five + .8, 2.0, dict(d=24.5, az=-3)), seed=109, ap=.20, add=dict(x=-17*T_[3].inn(t), y=17*T_[4].out(t))))
    S.quad(tex("dusk"), 0, 16, -72, w=220, h=110, dof=False); floor(S, "desk", FY, z=-24, w=160, d=100, shade=.55, haze=.2)
    for i in (4, 3, 2, 1, 0):
        x, z = P[i]; a, b = (("store_a", "store_b")[i % 2]) + "_on", (("store_a", "store_b")[i % 2]) + "_off"; o = ez(t, five + i*.26, .45); shopfront(S, a, x, FY, z, 7.4, shade=.88); S.quad(tex(b), x, FY, z + .01, h=7.4, anchor=(.5, 1), op=o); glow(S, x, FY + 2.4, z + .6, 9, .13*(1 - o))
        if o > .4: q = SNAP((t - five - i*.26 - .2)/.6); S.quad(tex("sign1"), x, FY + 3.0 + 6*(1 - q), z + .8, w=4.0, r=(0, 0, rng(i, -6, 6)), op=min(1, 3*q), shadow=(.15, -.2, 16, .5))
    hero(S, "5 CHAINS", 0, 8.0, -3, 9.6, t, W(108, "five") - .3, c=CREAM, shadow=SHD)

def s6(S, t):                                                                         # the stamp burning
    bi = W(110, "bingo") - .7; gm = W(110, "game") - .6; bk = W(110, "books") - .7; FY = -6.0; fl = .85 + .15*math.sin(t*9.1) + .10*math.sin(t*14.3 + 1); X = [(-3.9, 3.2, 6.2, "e", 0), (3.7, 3.4, 6.6, "d", 1), (-5.0, 1.0, 5.6, "c", 0), (5.2, .6, 5.4, "g", 1), (-2.5, 4.6, 3.5, "c", 0), (2.2, 5.0, 3.2, "e", 1), (-6.4, -1.5, 5.6, "g", 0), (6.6, -1.8, 5.4, "e", 1), (.4, 5.6, 2.9, "e", 0)]
    S.camera(rig(t, dict(x=0, y=1.6, d=17, az=8, el=4), (434.2, 2.6, dict(d=21.5, az=-4, y=.6)), (L(110) - .4, 2.2, dict(d=18.2, az=4, y=.4)), (gm + .2, 2.4, dict(d=16.4, az=-3, y=.2)), seed=111, ap=.24, add=dict(y=-17*T_[4].inn(t), d=-1.1*T_[5].out(t))))
    S.quad(tex("dusk"), 0, 12, -72, w=220, h=110, dof=False, shade=.75); floor(S, "desk", FY, z=-20, w=160, d=90, shade=.45, haze=.3); pool(S, 0, FY + .04, 0, 24, 16, .55*fl, "eglow"); glow(S, 0, -1.5, -.8, 22, .42*fl, "eglow")
    for i in range(16): S.quad(tex(("bk_cover", "bingo", "game", "bk_back")[i % 4]), rng(i, -2.6, 2.6, 1)*(1 - .05*i), FY + .25 + .13*i, -.6 + .05*i, w=(2.0, 2.4, 2.6, 2.0)[i % 4], r=(-66 + rng(i, -8, 8), 0, rng(i, -50, 50, 2)), tint=(.62, .40, .26), shade=.8)
    for j, (x, h, s) in enumerate(((-1.4, 6.4, 1), (1.5, 6.8, 2), (0, 9.8, 3))): fire(S, t, x, FY + .4, -.3 + .15*j, h, seed=s, flip=j == 1)
    items = [("bingo", bi + i*.17) for i in range(4)] + [("game", gm + i*.17) for i in range(4)] + [("bk_cover", bk + i*.15) for i in range(6)]
    for i, (n, a) in enumerate(items):
        q = (t - a)/1.15
        if 0 < q < 1: e = SOFT(q); s = -1 if i % 2 else 1; x0 = s*rng(i, 4.5, 7.5); S.quad(tex(n), mix(x0, rng(i, -1, 1, 4), e), mix(-3.5, -1.8, e) + 7.4*math.sin(math.pi*e)*rng(i, .8, 1.15, 5), mix(5.5, -.2, e), w=(3.0 if n != "bk_cover" else 2.4), r=(rng(i, -40, 40, 6)*e, 160*e*s, s*200*e), tint=mix((1, .92, .82), (1.0, .55, .28), max(0, e*2 - 1)), op=min(1, q*8)*(1 - ez(e, .9, .1)), shadow=(.1, -.14, 12, .3))
    for i in range(34):                                                              # embers
        q = ((t*.42 + rng(i, 0, 1)) % 1); S.quad(tex("dot"), rng(i, -2.6, 2.6, 1) + 1.6*math.sin(q*6 + i), FY + 2 + 15*q, rng(i, -2, 3, 2), w=.09 + .07*rng(i, 0, 1, 3), tint=(1.0, .55, .18), blend=1, op=(1 - q)*min(1, q*6))
    for i, (x, z, h, n, f) in enumerate(X): person(S, n, x + .12*math.sin(t*1.3 + i), FY + .05*math.sin(t*2.6 + i), z, h, mix(hexc("#0b1511"), hexc("#2a1c12"), .5*fl), flip=bool(f), sh=.4)
    lab(S, "ANAHEIM, CALIFORNIA", 0, 7.6, -1, 9.4, t, W(109, "anaheim") - .3, L(110) - .2, c=CREAM, h=1.3, shadow=SHD); hero(S, "STAMP BURNING", 0, 6.0, -1, 9.4, t, W(109, "stamp") - .35, L(110) + .6, c=hexc("#ffb56b"), shadow=SHD)

def s7(S, t):                                                                         # most of the books were empty
    op_ = W(111, "one") - .2; em = W(112, "empty") - .35; FY = -7; fl = .85 + .15*math.sin(t*9.1) + .10*math.sin(t*14.3 + 1); o = 176*ez(t, op_, 1.5); w = 4.85; k = ez(t, op_, 1.5)
    S.camera(rig(t, dict(x=.3, y=-.4, d=14.5, az=-7, el=-6, ro=3), (444.8, 2.4, dict(d=16.6, az=4, ro=0)), (op_ - .1, 1.9, dict(d=18.6, x=0, y=.3, az=-3)), (W(112, "books") - .5, 1.9, dict(d=16.8, y=.2, az=3)), seed=113, ap=.28, add=dict(d=.6*T_[5].inn(t)*-1, x=17*T_[6].out(t))))
    S.quad(tex("desk"), 0, 0, -2, w=70, h=60, dof=False, shade=.42); glow(S, 5.5, -7, -1.8, 30, .5*fl, "eglow"); glow(S, -6, 8, -1.8, 20, .16*fl, "eglow")
    book(S, G(-3.0*(1 - k) + .05, .4, 0, (0, 0, -4 + 3*k)), w, "bk_blank", o if o < 176 else 176, inside="bk_blank", sh=(.35, -.45, 36, .6))
    for i in range(5):
        a = SNAP((t - em + .1 - i*.07)/.5)
    hero(S, "EMPTY", 0, 6.7, .8, 7.6, t, em, c=CREAM, shadow=SHD); dateline(S, "TIME MAGAZINE, 1966", 0, -6.6, .8, t, W(111, "time"), w=7.4)
    for i in range(22): q = ((t*.35 + rng(i, 0, 1)) % 1); S.quad(tex("dot"), rng(i, -5, 6, 1) + 1.2*math.sin(q*6 + i), -10 + 20*q, 1 + 4*rng(i, 0, 1, 2), w=.10 + .08*rng(i, 0, 1, 3), tint=(1.0, .55, .18), blend=1, op=.9*(1 - q)*min(1, q*6))

def s8(S, t):                                                                         # the company's answer; and the size of the climb
    ir = W(113, "irresponsible") - .45; pm = W(113, "promise") - .3; g = L(114) - .45; six = W(114, "six") - .3; X2 = 24.; FY = -6.4; cl = W(114, "could") - .3
    S.camera(rig(t, dict(x=0, y=.4, d=15.5, az=7, el=-7, ro=-2), (450.4, 2.5, dict(d=18.4, az=-4, el=-3, ro=0)), (ir - .2, 1.9, dict(d=15.8, y=.9, az=3)), (g, 2.0, dict(x=X2, y=0, d=16.0, az=-4)), (six + .8, 2.0, dict(d=19.4, y=.6, az=3)), (cl, 1.9, dict(d=18.4, az=-2)), seed=115, ap=.24, add=dict(x=-17*T_[6].inn(t), y=17*T_[7].out(t))))
    S.quad(tex("kraft"), 12, 0, -2.2, w=120, h=70, dof=False, shade=.86); u = SNAP((t - 450.6)/.9); S.quad(tex("bar"), 0, .2, -.2, w=9.7, h=14.6, r=(0, 0, -1.2 + 12*(1 - u)), tint=PAP, shadow=(.35, -.45, 36, .55))
    lab(S, "S&H", 0, 5.6, .1, 3.4, t, W(113, "s") - .4, role="hero", h=1.9, c=DGREEN); lab(S, "ITS PRESIDENT SAID", 0, 3.75, .1, 7.0, t, W(113, "president") - .2, h=.95); S.quad(tex("bar"), 0, 2.85, .05, w=7.8*ez(t, 451.2, .9), h=.07, tint=INK)
    voice(S, "“irresponsible”", 0, .9, .3, 7.7, t, ir + .1, c=INK); lab(S, "TO PROMISE LOWER PRICES", 0, -2.1, .1, 7.6, t, pm, h=1.0); lab(S, "WITHOUT STAMPS", 0, -3.5, .1, 7.6, t, W(113, "without") - .25, h=1.0); stamp(S, 3.6, -5.6, .2, 1.7, 8 + drift(t, 1, 2))
    H = 12.2*ez(t, g + .6, 2.0); S.quad(tex("bar"), X2 - 2.2, -6.9 + H/2, .1, w=3.5, h=H, tint=hexc("#33463c"), shadow=(.25, -.35, 24, .45)); s_ = ez(t, six - .1, .8); S.quad(tex("bar"), X2 - 2.2, -6.9 + .55*s_, .15, w=3.5 + .5*s_, h=1.1*s_, tint=GREEN, shadow=(.15, -.2, 14, .4))
    hero(S, "0.6%", X2 + 2.4, -5.3, .3, 4.2, t, six, c=DGREEN); lab(S, "THE STAMPS", X2 + 2.4, -7.0, .3, 4.2, t, six + .35, h=.9); lab(S, "THE WHOLE", X2 + 2.4, 3.9, .3, 4.2, t, cl + .2, h=1.15); lab(S, "CLIMB", X2 + 2.4, 2.5, .3, 4.2, t, cl + .4, h=1.15); lab(S, "NOT TO SCALE", X2 - 2.2, -7.75, .3, 3.4, t, six + .5, c=hexc("#5a4a30"), h=.55)

def s9(S, t):                                                                         # several chains drop their stamps
    FY = -5.6; sv = W(115, "several") - .75; P = [(0, -1), (-6.4, -10), (6.4, -10), (0, -20)]
    S.camera(rig(t, dict(x=.8, y=1.4, d=17, az=9, el=3), (461.8, 2.6, dict(x=0, d=21, az=-4, y=2.0)), (sv - .2, 2.2, dict(d=28, y=3.0, z=-4, az=4, el=7)), seed=117, ap=.20, add=dict(y=-17*T_[7].inn(t), x=17*T_[8].out(t))))
    S.quad(tex("dusk"), 0, 16, -72, w=220, h=110, dof=False, shade=1.1); floor(S, "desk", FY, z=-24, w=160, d=100, shade=.65, haze=.2)
    for i in (3, 2, 1, 0): x, z = P[i]; shopfront(S, ("store_a_on", "store_b_on")[i % 2], x, FY + (0 if i < 3 else 0), z, 7.4, shade=.9); glow(S, x, FY + 2.4, z + .6, 9, .10); dropban(S, "banner2" if i % 2 else "banner", x, FY + 8.7, z + .5, 6.8, t, sv + i*.28, .45)
    lab(S, "THE PROTESTS LEFT A MARK", 0, 8.6, -2, 10.6, t, W(115, "protests") - .3, h=1.5, c=CREAM, shadow=SHD)

PW, PH = 10.4, 10.4*1.5056
def s10(S, t):                                                                        # the court's page: "gifts", in quotation marks
    gx, gy = (.4525 - .5)*PW, (.5 - .5349)*PH; wd = W(117, "gifts") - .6; q = W(117, "quotation") - .45; wk = L(117) - .5
    S.camera(rig(t, dict(x=0, y=.6, d=15.5, az=-8, el=-9, ro=3), (466.5, 2.6, dict(d=20.5, y=0, az=4, el=-4, ro=0)), (W(116, "describe") - .5, 2.0, dict(d=15.6, y=1.4, az=-3)), (wk, 2.2, dict(x=gx + .15, y=gy + .1, d=5.4, az=2, el=-2)), (q - .2, 1.6, dict(d=7.0, y=gy + .62, az=-2)), seed=119, ap=.26, add=dict(x=-17*T_[8].inn(t), y=17*T_[9].out(t))))
    S.quad(tex("desk"), 0, 0, -1.6, w=70, h=60, dof=False, shade=.8); S.quad(tex("sc_page"), 0, 0, 0, w=PW, r=(0, 0, 0), shadow=(.35, -.45, 36, .6)); dateline(S, "U.S. SUPREME COURT, 1972", 0, -6.9, .5, t, W(116, "supreme") - .2, w=8.6)
    e = ez(t, wd, .6); x0, x1 = (.4197 - .5)*PW - .03, (.4853 - .5)*PW + .03; S.quad(tex("bar"), x0, gy, .02, w=(x1 - x0)*e, h=.27, tint=GREEN, op=.30, anchor=(0, .5))
    u = SNAP((t - q + .1)/.8)
    if u > 0:
        S.quad(tex("bar"), gx + .15, gy + 1.42 - .5*(1 - u), .3, w=2.95, h=1.15, tint=INK, op=min(1, 2*u), shadow=(.08, -.11, 12, .5)); wd_ = text("gifts", "hero", .74); l, r_ = text("“", "hero", 1.0), text("”", "hero", 1.0); y = gy + 1.24 - .5*(1 - u); S.word(wd_, gx + .15, y, .32, tint=CREAM, op=min(1, 2*u)); p = pulse(t, W(117, "quotation"), .3, .6)
        for w_, s in ((l, -1), (r_, 1)): S.word(w_, gx + .15 + s*(wd_.w/2 + .24), y - .10 + .06*p, .33, tint=LG, op=ez(t, q + .15, .4))

def s11(S, t):                                                                        # the green fades
    fd = W(118, "seventies") - .3; aw = W(118, "faded") - .5
    S.camera(rig(t, dict(x=0, y=.3, d=15.5, az=6, el=-5, ro=-2), (475.4, 2.4, dict(d=17.8, az=-3, ro=0)), (aw - .3, 2.0, dict(d=19.4, y=-.3, az=3)), seed=121, ap=.26, add=dict(y=-17*T_[9].inn(t), d=-1.3*OUT.out(t))))
    S.quad(tex("desk"), 0, 0, -2, w=70, h=60, dof=False, shade=.8); glow(S, 0, 1, -1.9, 26, .16*(1 - ez(t, fd, 2.4)))
    for i in range(56):
        c, r = i % 7, i // 7; a = SNAP((t - 475.0 - (c + r)*.035)/.6); g = ez(t, fd + rng(i, 0, .9), .9); q = max(0, (t - aw - rng(i, 0, 1.3, 2))/1.6); e = q*q*(3 - 2*q) if q < 1 else 1
        if a > 0 and e < 1: stamp(S, (c - 3)*1.42 + 4.5*e*rng(i, .3, 1, 3), 6.7 - r*1.68 + 6*e*rng(i, -.3, 1, 4), .05 + 5*e*rng(i, .2, 1, 5), 1.36, rng(i, -3, 3) + 150*e*rng(i, -1, 1, 6), rx=100*e, op=min(1, 3*a)*(1 - ez(e, .55, .45)), sat=1 - g, tint=mix((1, 1, 1), (.72, .72, .68), g))
    hero(S, "1970s", 0, -7.4 + .2, .5, 5.6, t, fd - .1, c=CREAM, h=2.2, shadow=SHD)

SCENES = [(394.2, s1)] + list(zip(C, (s2, s3, s4, s5, s6, s7, s8, s9, s10, s11)))
