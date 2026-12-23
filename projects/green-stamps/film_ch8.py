"""Chapter 8, The bill did not. Cool and modern: a card, a fee, a price tag that still cannot see, thirty billion dollars."""
from cast import *
from film_ch7 import OUT as A0
C = (485.75, 494.4, 503.5); T_ = [Through(c, 1.3) for c in C]; OUT = Through(516.85, 1.4); LG = REDL; MAN = PAPER; DK = INK; SAV = RED
def cool(S, x=0, y=0, sh=1.): S.quad(tex("cool"), x, y, -9, w=110, h=70, dof=False, shade=sh)

def print_(S, n, x, y, z, w, u, rz=0., side=1, op=1., **k):                                 # a photograph laid down: it slides in turning, and settles
    if u <= 0: return
    q = tex(n); h = w*q.ch/q.cw; M = dict(r=(0, 0, rz + side*16*(1 - u))); X = x + side*13*(1 - u); Z = z + 1.2*math.sin(math.pi*min(1, u)); o = min(1, 3*u)*op
    S.quad(tex("bar"), X, y, Z - .02, w=w + .34, h=h + .34, tint=CREAM, op=o, shadow=(.25, -.35, 28, .45), **M); return S.quad(q, X, y, Z, w=w, op=o, **M, **k)
def s1(S, t):                                                                         # the old bill; then a card and its reader
    nb = L(120) - .4; td = W(120, "today") - .3; tp = W(120, "tap") - .15; dn = W(119, "not") - .3; p = pulse(t, dn, .3, .6); k = pulse(t, tp, .28, .6)
    S.camera(rig(t, dict(x=-.4, y=.6, d=16.4, az=7, el=-6, ro=-2), (479.3, 2.6, dict(x=0, d=19.4, y=.3, az=-4, el=-3, ro=0)), (nb, 1.9, dict(d=18.4, y=-.2, az=4)), (tp - .9, 1.8, dict(d=14.6, y=-1.5, x=.7, az=-3)), seed=131, ap=.30, add=dict(d=.6*A0.inn(t)*-1, x=17*T_[0].out(t))))
    S.quad(tex("cool"), 0, 0, -2, w=70, h=60, dof=False); out = ez(t, nb + .1, 1.3)
    S.quad(tex("bill"), -3.4*out, -1.0 + 3.6*out, 0, h=(10.6 - 2.4*out)*(1 + .03*p), r=(0, 0, -3 - 5*out), shadow=(.3, -.4, 30, .5))
    hero(S, "THE BILL DID NOT", 0, 7.0, .3, 9.6, t, W(119, "bill") - .35, nb, c=INK); lab(S, "TODAY", 2.5, 5.3, .3, 4.6, t, td, h=1.7, role="hero")
    print_(S, "m_card", 0, -2.6, .8, 10.0*(1 + .02*k), ez(t, td - .05, 1.15), 1.5 - 2.5*k, 1)

def h2_(t, gs): return 2.2*3.15*ez(t, gs + .3, 1.2)
def s2(S, t):                                                                         # the fee, then and now
    fe = W(121, "fee") - .5; n19 = W(121, "one") - .35; ms = W(121, "most") - .4; gs = L(122) - .45; tw = W(122, "little") - .3; k = ez(t, gs, 1.3); U = 3.15; Y0 = -7.0; xa = mix(0, -2.6, k); w = 3.7
    S.camera(rig(t, dict(x=0, y=.6, d=15.6, az=-7, el=-3), (485.2, 2.5, dict(d=18.6, az=4, y=.2, el=-1)), (n19 - .3, 1.9, dict(d=17.2, az=-3)), (ms, 1.9, dict(d=17.0, y=-.5, az=3)), (gs, 2.0, dict(d=18.6, y=.2, az=-2)), seed=133, ap=.22, add=dict(x=-17*T_[0].inn(t), y=-17*T_[1].out(t))))
    S.quad(tex("cool"), 0, 0, -1.6, w=60, h=60, dof=False); S.quad(tex("bar"), 0, Y0 - .06, .1, w=10*ez(t, 485.6, 1.1), h=.12, tint=INK)
    h = 1.9*U*ez(t, fe, 1.2); S.quad(tex("bar"), xa, Y0 + h/2, .1, w=w, h=h, tint=hexc("#3a3a3e"), shadow=(.2, -.28, 20, .4)); m = ez(t, ms, 1.1)
    if m: S.quad(tex("bar"), xa, Y0 + 1.9*U*.72*m/2, .14, w=w, h=1.9*U*.72*m, tint=SAV)
    lab(S, "MOST OF IT", xa, Y0 + 2.9, .3, 3.1, t, ms + .2, c=CREAM, h=.95); lab(S, "FUNDS", xa, Y0 + 1.9, .3, 3.1, t, W(121, "funds") - .25, c=CREAM, h=.95); lab(S, "REWARDS", xa, Y0 + .9, .3, 3.1, t, W(121, "rewards") - .4, c=CREAM, h=.95)
    lab(S, "CARD FEE", xa, Y0 + 1.9*U + 2.65, .3, 4.3, t, fe - .1, h=1.15); hero(S, "~1.9%", xa, Y0 + 1.9*U + 1.1, .3, 4.5, t, n19, c=INK)
    h2 = h2_(t, gs); S.quad(tex("bar"), 2.6 + 6*(1 - k), Y0 + h2/2, .1, w=w, h=h2, tint=RED, shadow=(.2, -.28, 20, .4)) if h2 > 0 else None
    if k: stamp(S, 2.6 + 6*(1 - k), Y0 + 2.6, .3, 2.2, -5 + drift(t, 1, 3), op=k); lab(S, "GREEN STAMPS", 2.6, Y0 + 2.2*U + 2.65, .3, 4.5, t, gs + .5, h=1.05); hero(S, "2%+", 2.6, Y0 + 2.2*U + 1.1, .3, 3.9, t, tw + .1, c=RED)
    lab(S, "WHAT THE STORE PAYS", 0, 7.3, .3, 8.4, t, 485.65, h=1.15)
    kk = pulse(t, fe, .3, .8); S.quad(tex("store_b_on"), 0, 3.35, 0, h=3.3*(1 + .03*kk), anchor=(.5, 1), shadow=(.15, -.2, 18, .45))
    for i in range(16):                                                               # the store's money drops into the fee, then into the stamps
        a = fe - .25 + i*.09 if i < 8 else gs + .25 + (i - 8)*.09; q = (t - a)/.95; xe = xa if i < 8 else 2.6; ye = Y0 + (h if i < 8 else h2_(t, gs)) - .3
        if 0 < q < 1: e = q*q*(3 - 2*q); coin(S, (1, 10, 50, 5)[i % 4], mix(rng(i, -1.6, 1.6), xe + rng(i, -1.2, 1.2, 2), e), mix(4.2, ye, q*q), .05 + .9*math.sin(math.pi*q), .95, 220*q*(-1)**i, ry=160*q, op=min(1, q*8)*(1 - ez(q, .9, .1)))

def s3(S, t):                                                                         # the price tag still can't see
    bl = W(123, "cant") - .3; sh_ = L(124) - .4; bh = W(124, "behind") - .35; cs = W(124, "cash") - .5; sm = W(124, "same") - .4; gt = W(124, "gets") - .5; no = W(124, "no") - .35
    S.camera(rig(t, dict(x=0, y=5.4, d=11.8, az=7, el=-3), (493.8, 2.5, dict(d=16.8, az=-4, y=3.6)), (bl - .5, 1.9, dict(d=15.0, y=4.6, az=3)), (sh_, 2.1, dict(d=19.0, y=-.1, az=-3)), (sm - .2, 1.9, dict(d=18.4, x=0, y=.1, az=3)), seed=135, ap=.28, add=dict(y=17*T_[1].inn(t), x=17*T_[2].out(t))))
    S.quad(tex("cool"), 0, 0, -3, w=70, h=60, dof=False); bk = pulse(t, bl, .2, .5) + pulse(t, sm + .2, .2, .5)
    print_(S, "m_tag", 0, 5.2, -.6, 9.6*(1 + .02*bk), 1., -1 + drift(t, .6, 1), shade=1 + .12*bk)
    lab(S, "IN MOST STORES", 0, .75, .3, 6.4, t, W(123, "most") - .2, bl - .25, h=1.1); lab(S, "CAN'T SEE HOW YOU PAY", 0, .75, .3, 8.3, t, bl + .1, sm - .35, h=1.15); lab(S, "SAME PRICE", 0, .75, .3, 7.4, t, sm, h=1.5)
    a, b = ez(t, sh_, 1.1), ez(t, bh, 1.1); S.quad(tex("m_man"), -2.7 - 6*(1 - a), -8.0, -.5, h=7.8, anchor=(.5, 1), op=min(1, 2*a), shadow=(.25, -.2, 24, .4)); S.quad(tex("m_shopper"), 3.0 + 7*(1 - b), -8.0, -.5, h=7.6, anchor=(.5, 1), op=min(1, 2*b), shadow=(.25, -.2, 24, .4))
    print_(S, "m_card2", -2.75, -6.6, .6, 4.3, ez(t, sh_ + .35, 1.0), 3, -1); print_(S, "m_cash2", 2.75, -6.6, .6, 4.3, ez(t, cs, 1.0), -3, 1)
    slip(S, "NO POINTS", 2.6, -4.6, 1.1, t, no, w=3.8, rz=2, seed=4); slip(S, "+ POINTS", -2.75, -4.6, 1.1, t, gt - .1, w=3.6, rz=-2, seed=5)

def s4(S, t):                                                                         # thirty billion a year
    rp = 503.15; fv = W(125, "five") - .3; mn = W(125, "money") - .5; ab = L(126) - .5; thr = W(126, "thirty") - .35; fl = L(127) - .45; cr = W(127, "to", 0) - .35; Y2 = -24.; Y3 = -48.
    S.camera(rig(t, dict(x=0, y=.4, d=15.4, az=-7, el=-7, ro=2), (502.9, 2.5, dict(d=18.4, az=4, el=-3, ro=0)), (mn, 2.2, dict(d=16.8, y=.0, az=-3)), (ab, 1.7, dict(y=Y2, d=18.6, az=3)), (fl, 1.7, dict(y=Y3, d=18.8, az=-3)), (cr, 1.8, dict(d=19.6, az=2)), seed=137, ap=.22, add=dict(x=-17*T_[2].inn(t), y=-17*OUT.out(t))))
    S.quad(tex("cool"), 0, -22, -2.4, w=90, h=120, dof=False); u = SNAP((t - rp + .1)/.9); S.quad(tex("repnber"), 0, .2 + 14*(1 - u), .1, w=9.0, r=(0, 0, 1.5 - 12*(1 - u)), op=min(1, 3*max(0, u)), shadow=(.35, -.45, 36, .5))
    dateline(S, "FIVE ECONOMISTS, 2026", 0, -6.6, .6, t, fv, w=8.0)
    lab(S, "ABOUT", 0, Y2 + 6.9, .3, 3.8, t, ab + .3, h=1.05)
    hero(S, "$30", 0, Y2 + 3.2, .3, 8.2, t, thr, c=RED); hero(S, "BILLION", 0, Y2 - 1.7, .3, 9.2, t, W(126, "billion") - .35, c=INK)
    lab(S, "A YEAR, BY THEIR ESTIMATE", 0, Y2 - 4.9, .3, 8.8, t, W(126, "a") + .0, h=.95)
    # from cash and debit to credit
    print_(S, "m_cash", 0, Y3 - 4.3, 0, 8.6, ez(t, fl + .2, 1.1), -1.5, -1); print_(S, "m_card", 0, Y3 + 3.5, 0, 8.6*(1 + .025*pulse(t, W(127, "credit"), .3, .7)), ez(t, cr - .1, 1.1), 1.5, 1)
    slip(S, "CASH AND DEBIT", 0, Y3 - 7.5, .7, t, W(127, "cash") - .3, w=7.2, rz=-1.5, seed=6, top=1.4); lab(S, "CREDIT", 0, Y3 + 7.4, .6, 5.2, t, W(127, "credit") - .5, c=RED, role="hero", h=1.7)
    for i in range(46):
        q = (t - (W(127, "cash") - .1) - i*.072)/1.25
        if 0 < q < 1: e = SOFT(q); x0 = (i*7 % 5 - 2)*1.6; x1 = (i*3 % 5 - 2)*1.6; coin(S, (10, 50, 1, 25, 5)[i % 5] if (i % 5) != 3 else 10, mix(x0, x1, e) + .6*math.sin(q*5 + i), mix(Y3 - 4.4, Y3 + 3.4, e), .6 + 1.6*math.sin(math.pi*e), 1.2, 200*e*(-1)**i, ry=160*e, op=min(1, q*7)*(1 - ez(e, .9, .1)), sh=(.08, -.12, 10, .3))

SCENES = [(480.0, s1)] + list(zip(C, (s2, s3, s4)))
