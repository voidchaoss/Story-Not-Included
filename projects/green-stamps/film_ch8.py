"""Chapter 8, The bill did not. Cool and modern: a card, a fee, a price tag that still cannot see, thirty billion dollars."""
from cast import *
from film_ch7 import OUT as A0
C = (485.75, 494.4, 503.5); T_ = [Through(c, 1.3) for c in C]; OUT = Through(516.85, 1.4); LG = hexc("#35c47f"); MAN = hexc("#c99a57"); DK = hexc("#24382e"); SAV = hexc("#12a65e")
def cool(S, x=0, y=0, sh=1.): S.quad(tex("cool"), x, y, -9, w=110, h=70, dof=False, shade=sh)

def s1(S, t):                                                                         # the old bill beside the reader; a tap
    nb = L(120) - .4; tp = W(120, "tap") - .15; FY = -6.2; dn = W(119, "not") - .3
    S.camera(rig(t, dict(x=0, y=1.6, d=17, az=9, el=5), (479.3, 2.6, dict(x=-.3, d=20.0, y=.3, az=-4, el=3)), (nb, 1.9, dict(x=1.2, d=17.6, y=.0, az=4)), (tp - .8, 1.6, dict(d=15.4, y=.7, x=1.6, az=-3)), seed=131, ap=.30, add=dict(d=.6*A0.inn(t)*-1, x=17*T_[0].out(t))))
    cool(S); floor(S, "cream", FY, z=-2, w=120, d=30, shade=.86, haze=0); pool(S, 0, FY + .03, 0, 18, 12, .18)
    p = pulse(t, dn, .3, .6); bx = -2.9; S.quad(tex("blob"), bx + .3, FY + .03, -.9, w=5.5, h=2.4, r=(-90, 0, 0), op=.5); S.quad(tex("bill"), bx, FY, -1.0 + .5*p, h=8.8*(1 + .03*p), anchor=(.5, 1), r=(-4, 14, -1.5), shadow=(.2, -.2, 20, .4))
    on = ez(t, tp + .12, .35); rx = 2.5; stand(S, "reader", rx, FY, 0, 8.4, sh=.55); S.quad(tex("reader_on"), rx, FY, .02, h=8.4, anchor=(.5, 1), op=on) if on else None; glow(S, rx, FY + 6, .4, 9*on + .01, .5*on, "gglow") if on > .02 else None
    q = ez(t, nb + .5, 1.5); d_ = pulse(t, tp - .25, .38, .7); S.quad(tex("card"), mix(12, 3.6, q) - .5*d_, mix(5.5, 3.6, q) - 1.35*d_, 1.6 - .7*d_, w=5.0, r=(-10 + 8*d_, -16 + 14*d_, 14 - 12*q + 3*d_), shadow=(.25, -.35, 24, .4, -.8)) if q > 0 else None
    if on > .3: lab(S, "APPROVED", rx, FY + 5.55, .1, 2.6, t, tp + .3, c=DGREEN, h=.62)
    hero(S, "THE BILL DID NOT", -.3, 7.4, -1, 9.6, t, W(119, "bill") - .35, nb, c=INK); lab(S, "TODAY", 1.4, 7.0, -1, 5.0, t, W(120, "today") - .15, h=1.7)

def h2_(t, gs): return 2.2*3.15*ez(t, gs + .3, 1.2)
def s2(S, t):                                                                         # the fee, then and now
    fe = W(121, "fee") - .5; n19 = W(121, "one") - .35; ms = W(121, "most") - .4; gs = L(122) - .45; tw = W(122, "little") - .3; k = ez(t, gs, 1.3); U = 3.15; Y0 = -7.0; xa = mix(0, -2.6, k); w = 3.7
    S.camera(rig(t, dict(x=0, y=.6, d=15.6, az=-7, el=-3), (485.2, 2.5, dict(d=18.6, az=4, y=.2, el=-1)), (n19 - .3, 1.9, dict(d=17.2, az=-3)), (ms, 1.9, dict(d=17.0, y=-.5, az=3)), (gs, 2.0, dict(d=18.6, y=.2, az=-2)), seed=133, ap=.22, add=dict(x=-17*T_[0].inn(t), y=-17*T_[1].out(t))))
    S.quad(tex("cool"), 0, 0, -1.6, w=60, h=60, dof=False); S.quad(tex("bar"), 0, Y0 - .06, .1, w=10*ez(t, 485.6, 1.1), h=.12, tint=INK)
    h = 1.9*U*ez(t, fe, 1.2); S.quad(tex("bar"), xa, Y0 + h/2, .1, w=w, h=h, tint=hexc("#33463c"), shadow=(.2, -.28, 20, .4)); m = ez(t, ms, 1.1)
    if m: S.quad(tex("bar"), xa, Y0 + 1.9*U*.72*m/2, .14, w=w, h=1.9*U*.72*m, tint=SAV)
    lab(S, "MOST OF IT", xa, Y0 + 2.9, .3, 3.1, t, ms + .2, c=CREAM, h=.95); lab(S, "FUNDS", xa, Y0 + 1.9, .3, 3.1, t, W(121, "funds") - .25, c=CREAM, h=.95); lab(S, "REWARDS", xa, Y0 + .9, .3, 3.1, t, W(121, "rewards") - .4, c=CREAM, h=.95)
    lab(S, "CARD FEE", xa, Y0 + 1.9*U + 2.65, .3, 4.3, t, fe - .1, h=1.15); hero(S, "~1.9%", xa, Y0 + 1.9*U + 1.1, .3, 4.5, t, n19, c=INK)
    h2 = h2_(t, gs); S.quad(tex("bar"), 2.6 + 6*(1 - k), Y0 + h2/2, .1, w=w, h=h2, tint=GREEN, shadow=(.2, -.28, 20, .4)) if h2 > 0 else None
    if k: stamp(S, 2.6 + 6*(1 - k), Y0 + 2.6, .3, 2.2, -5 + drift(t, 1, 3), op=k); lab(S, "GREEN STAMPS", 2.6, Y0 + 2.2*U + 2.65, .3, 4.5, t, gs + .5, h=1.05); hero(S, "2%+", 2.6, Y0 + 2.2*U + 1.1, .3, 3.9, t, tw + .1, c=DGREEN)
    lab(S, "WHAT THE STORE PAYS", 0, 7.3, .3, 8.4, t, 485.65, h=1.15)
    kk = pulse(t, fe, .3, .8); S.quad(tex("store_b_on"), 0, 3.35, 0, h=3.3*(1 + .03*kk), anchor=(.5, 1), shadow=(.15, -.2, 18, .45))
    for i in range(16):                                                               # the store's money drops into the fee, then into the stamps
        a = fe - .25 + i*.09 if i < 8 else gs + .25 + (i - 8)*.09; q = (t - a)/.95; xe = xa if i < 8 else 2.6; ye = Y0 + (h if i < 8 else h2_(t, gs)) - .3
        if 0 < q < 1: e = q*q*(3 - 2*q); coin(S, (25, 10, 50, 5)[i % 4], mix(rng(i, -1.6, 1.6), xe + rng(i, -1.2, 1.2, 2), e), mix(4.2, ye, q*q), .05 + .9*math.sin(math.pi*q), .95, 220*q*(-1)**i, ry=160*q, op=min(1, q*8)*(1 - ez(q, .9, .1)))

def s3(S, t):                                                                         # the price tag still can't see
    bl = W(123, "cant") - .3; sh_ = L(124) - .4; cs = W(124, "cash") - .5; sm = W(124, "same") - .4; no = W(124, "no") - .35; FY = -7.0
    S.camera(rig(t, dict(x=0, y=1.4, d=15.4, az=7, el=2), (493.8, 2.5, dict(d=19.0, az=-4, y=.4)), (bl - .5, 1.9, dict(d=17.4, y=1.0, az=3)), (sh_, 2.0, dict(d=17.0, x=.6, y=-.4, az=-4)), (sm - .2, 1.9, dict(d=18.8, x=0, y=0, az=3)), seed=135, ap=.28, add=dict(y=17*T_[1].inn(t), x=17*T_[2].out(t))))
    cool(S); floor(S, "cream", FY, z=-2, w=120, d=30, shade=.86, haze=0); bk = pulse(t, bl, .2, .5) + pulse(t, sm + .2, .2, .5)
    S.quad(tex("eshelf"), 0, 5.75, -1.0, w=7.2*(1 + .03*bk), r=(0, 0, drift(t, 5, 1)), shadow=(.3, -.4, 30, .4), shade=1 + .25*bk)
    for i, (x, n, c) in enumerate(((-2.7, "e", SAV), (2.5, "c", MAN))): person(S, n, x, FY, 0, 6.8, c, sh=.5, flip=n == "e")
    a = ez(t, sh_ - 3.2, 1.0); S.quad(tex("card"), -3.75, FY + 4.1 + 2*(1 - a), .8, w=2.4, r=(0, 0, 9 + drift(t, 2, 4)), op=a, shadow=(.12, -.16, 14, .4)); c_ = SNAP((t - cs)/.75); note(S, 3.55, FY + 3.9 + 4*(1 - c_), .8, 2.7, -8 + 25*(1 - c_), op=min(1, 3*max(0, c_)))
    lab(S, "IN MOST STORES", 0, 2.25, .3, 6.0, t, W(123, "most") - .2, bl - .25, h=1.0); lab(S, "CAN'T SEE HOW YOU PAY", 0, 2.25, .3, 8.4, t, bl + .1, sm - .35, h=1.05); lab(S, "SAME PRICE", 0, 2.25, .3, 5.8, t, sm, h=1.15); lab(S, "+ POINTS", -2.7, .72, .4, 3.8, t, W(124, "gets") - .5, c=DGREEN, h=1.0); lab(S, "NO POINTS", 2.5, .72, .4, 3.9, t, no, c=hexc("#8a5a1c"), h=1.0)
    for i in range(3): u = ez(t, W(124, "gets") - .4 + i*.12, 1.2); stamp(S, -2.4 + (i - 1)*.9, FY + 7.0 + 3.4*u, .6, .62, 20*(i - 1), kind="blank", op=math.sin(math.pi*min(1, u))*.9) if 0 < u < 1 else None

def s4(S, t):                                                                         # thirty billion a year
    rp = 503.15; fv = W(125, "five") - .3; mn = W(125, "money") - .5; ab = L(126) - .5; thr = W(126, "thirty") - .35; fl = L(127) - .45; cr = W(127, "to", 0) - .35; Y2 = -24.; Y3 = -48.
    S.camera(rig(t, dict(x=0, y=.4, d=15.4, az=-7, el=-7, ro=2), (502.9, 2.5, dict(d=18.4, az=4, el=-3, ro=0)), (mn, 2.2, dict(d=16.8, y=.0, az=-3)), (ab, 1.7, dict(y=Y2, d=18.6, az=3)), (fl, 1.7, dict(y=Y3, d=18.8, az=-3)), (cr, 1.8, dict(d=19.6, az=2)), seed=137, ap=.22, add=dict(x=-17*T_[2].inn(t), y=-17*OUT.out(t))))
    S.quad(tex("cool"), 0, -22, -2.4, w=90, h=120, dof=False); u = SNAP((t - rp + .1)/.9); S.quad(tex("repnber"), 0, .2 + 14*(1 - u), .1, w=9.0, r=(0, 0, 1.5 - 12*(1 - u)), op=min(1, 3*max(0, u)), shadow=(.35, -.45, 36, .5))
    dateline(S, "FIVE ECONOMISTS, 2026", 0, -6.6, .6, t, fv, w=8.0)
    lab(S, "ABOUT", 0, Y2 + 7.7, .3, 3.8, t, ab + .3, h=1.05)
    for i, s in enumerate(("$30,", "000,", "000,", "000")): S.word(textw(s, "hero", (7.9, 7.6, 7.6, 6.7)[i]), (.25, .1, .1, -.35)[i], Y2 + 4.6 - i*2.75 - .9, .3, tint=DGREEN if i == 0 else INK, fn=rise(t, thr + i*.15, 2.4))
    lab(S, "A YEAR, BY THEIR ESTIMATE", 0, Y2 - 7.3, .3, 8.6, t, W(126, "a") + .0, h=.95)
    # from cash and debit to credit
    FY = Y3 - 7.0; lab(S, "CASH AND DEBIT", 0, Y3 - 7.9, .3, 6.8, t, W(127, "cash") - .35, c=hexc("#8a5a1c"), h=1.05); lab(S, "CREDIT", 0, Y3 + 8.0, .3, 4.6, t, W(127, "credit") - .8, c=DGREEN, h=1.25)
    for y in (Y3 - 6.9, Y3 + 1.9): S.quad(tex("plank"), 0, y - .25, -.4, w=11.6, h=.5)
    for i in range(5): person(S, "cbacb"[i], (i - 2)*2.1, Y3 - 6.9, -.1, 4.2, MAN, sh=.35, flip=i % 2 == 1); b = ez(t, cr + .1 + i*.08, .6); person(S, "eadge"[i], (i - 2)*2.1, Y3 + 1.9, -.1, 4.2, mix(hexc("#8b9a91"), SAV, b), sh=.35, flip=i % 2 == 0)
    for i in range(46):
        q = (t - (W(127, "cash") - .1) - i*.072)/1.25
        if 0 < q < 1: e = SOFT(q); x0 = (i*7 % 5 - 2)*2.1; x1 = (i*3 % 5 - 2)*2.1; coin(S, (10, 50, 1, 25, 5)[i % 5], mix(x0, x1, e) + .6*math.sin(q*5 + i), mix(Y3 - 4.6, Y3 + 4.1, e), .6 + 1.6*math.sin(math.pi*e), .95, 200*e*(-1)**i, ry=160*e, op=min(1, q*7)*(1 - ez(e, .9, .1)), sh=(.08, -.12, 10, .3))

SCENES = [(480.0, s1)] + list(zip(C, (s2, s3, s4)))
