"""Chapter 4, The store across the street. Daylight: two stores, the rush for stamps, forty-seven shops in a hundred, a profit of one cent, and the price tag."""
from cast import *
from film_ch3 import OUT as A0
C = (187.6, 196.0, 205.0, 209.95, 217.5, 227.05, 237.45, 248.2, 257.75); T_ = [Through(c, 1.1 if c == 209.95 else 1.3) for c in C]; OUT = Through(266.2, 1.4); LG = REDL
def shopfront(S, n, x, y, z, h, ry=0, op=1., **k): S.quad(tex("blob"), x, y + .02, z + .5, w=h*1.5, h=h*.45, r=(-90, 0, 0), op=.45*op); return S.quad(tex(n), x, y, z, h=h, anchor=(.5, 1), r=(0, ry, 0), op=op, **k)
def drape(S, n, x, y, z, w, u, ry=0, rz=0, **k):                                         # a banner lets itself down from its top edge
    if u > .005: S.quad(tex(n), x, y, z, w=w, r=(-70*(1 - u), ry, rz), anchor=(.5, 0), op=min(1, u*3), shadow=(.12, -.2, 14, .4), shade=.7 + .3*u, **k)

def s1(S, t):                                                                         # one road, two stores
    FY = -5.0; ac = W(46, "across"); de = W(47, "detroit"); bb = W(47, "big"); st = W(47, "stamps"); LX, RX, Z = -4.7, 4.7, -5.0
    S.camera(rig(t, dict(x=LX, y=-.6, z=Z, d=14.5, az=24, el=3), (177.5, 2.5, dict(d=13.0, az=30)), (ac - .75, 2.0, dict(x=RX, d=13.5, az=-28)), (L(47) - .5, 2.2, dict(x=0, y=1.6, d=26, az=0, el=5)), (bb - .8, 2.1, dict(x=LX + .3, y=.9, d=17.2, az=20, el=2)), seed=51, ap=.18, add=dict(y=17*A0.inn(t), d=-1.3*T_[0].out(t))))
    street(S, t, FY)
    for i in range(3, 0, -1):
        for s in (-1, 1): shopfront(S, "shop", s*(5.2 + .3*i), FY, Z - 9*i, 5.6, ry=-s*46, shade=.9, op=1)
    shopfront(S, "store_a_on", RX, FY, Z, 7.6, ry=-46); shopfront(S, "store_b_on", LX, FY, Z, 7.6, ry=46)
    u = ez(t, st - .75, .95); drape(S, "banner2", LX + .5, FY + 9.0, Z + .5, 7.2, u, ry=46, rz=swing(t, st + .1, 2.4, 1.6))
    lab(S, "DETROIT, 1955", 0, 8.4, Z + 2, 10.5, t, L(47) + .1, bb - .6, h=2.1, c=INK); hero(S, "BIG BEAR", LX + .9, 6.1, Z + 2.5, 6.7, t, bb - .15, c=INK, r=(0, 20, 0))
    for i in range(2): person(S, "gc"[i], (-.9, 1.2)[i] + .25*(t - 180), FY + .1, (4.2, 1.5)[i], 3.4, hexc("#3a3a3e"), flip=i == 1, sh=.4)

def s2(S, t):                                                                         # sales up forty percent; but nobody eats that much more
    j = W(48, "jumped") - .25; X2 = 17.; FY = -5.4; mv_ = L(49) - .45; st = W(49, "stamp") - .35
    S.camera(rig(t, dict(x=0, y=.2, d=16.2, az=7, el=2), (187.0, 2.4, dict(d=18.6, y=.6, az=-4)), (j - .1, 2.0, dict(d=17.0, y=1.4, az=4)), (mv_, 2.0, dict(x=X2, y=-.2, d=15.6, az=-4, el=4)), (W(49, "forty") - .3, 2.2, dict(d=17.4, y=.9, az=3)), seed=53, ap=.26, add=dict(d=.62*T_[0].inn(t)*-1, x=17*T_[1].out(t))))
    wall(S, "cream", -10, 32, 34, x=8); S.quad(tex("winlight"), 3, 3 - .1*(t - 188), -9.8, w=20, op=.25, blend=1); g = ez(t, j, .8)
    for r, y in enumerate((-6.2, -2.7, .8)): S.quad(tex("blob"), 0, y - .7, -1.6, w=13, h=2.4, op=.30*(1 if r < 2 else g)); S.quad(tex("plank"), 0, y - .22, -.6, w=11.4, h=.5, op=1 if r < 2 else g)
    for i in range(14):
        r, c = i // 5, i % 5; a = SNAP((t - (187.15 + i*.05 if i < 10 else j + (i - 10)*.13))/.7); x = (c - 2)*2.12 + (1.06 if r == 2 else 0); stand(S, "bag", x, (-6.2, -2.7, .8)[r], -.5, 2.85, lift=8*(1 - a), sh=.35*a, op=min(1, 3*max(0, a)), tint=(1, 1, 1) if i < 10 else (1.25, .40, .32), rz=(1 - a)*rng(i, -20, 20))
    hero(S, "+40%", 0, 6.3, .2, 7.8, t, W(48, "forty") - .45, c=RED); dateline(S, "TIME MAGAZINE, 1955", 0, 8.95, .8, t, W(48, "time") - .1, w=7.4)
    # the plate: food falls on it, a stamp on top
    S.quad(tex("plank"), X2, FY - .25, -.4, w=13, h=.6); S.quad(tex("blob"), X2, FY - .02, .2, w=8.5, h=2.2, r=(-90, 0, 0), op=.55); S.quad(tex("blob"), X2, FY - .9, -1.4, w=13, h=2.4, op=.35); wob = swing(t, st + .35, 3.2, 1.0, 1.1); M = G(X2, FY, 0, (0, 0, wob))
    items = (("cereal", -1.95, 0, 3.7, 2), ("can2", .75, 0, 2.7, -1), ("catsup", 2.75, 0, 4.6, 1), ("milk", -.9, 3.62, 2.3, -2), ("can1", 1.15, 2.6, 3.2, 3), ("bread", -.55, 5.75, 1.15, 5), ("nut", 1.5, 5.65, 2.0, -5), ("deal", -.15, 6.6, 1.6, 6))
    for i, (n, x, y, h, rz) in enumerate(items): a = SNAP((t - mv_ - .15 - i*.30)/.6); S.quad(tex(n), x, y + 12*(1 - a), .1 + .04*i, h=h, anchor=(.5, 1), r=(0, 0, rz + 25*(1 - a)), M=M, op=min(1, 3*max(0, a)), shadow=(.1, -.14, 12, .35))
    a = SNAP((t - st + .1)/.6); stamp(S, X2 + .75, FY + 8.55 + 7*(1 - a), .6, 1.5, 8 + wob*2 + 60*(1 - a), op=min(1, 3*max(0, a))); voice(S, "because of a stamp?", X2, 5.0 + 0, .9, 8.4, t, W(49, "because") - .3, c=RED) if False else None
    hero(S, "40% MORE FOOD?", X2, 6.6, .2, 8.8, t, W(49, "forty") - .3)

def s3(S, t):                                                                         # shoppers cross over; then the other stores answer
    FY = -5.0; mn = W(50, "mainly"); an = W(51, "answered"); AX, AZ, BX, BZ = -5.2, -21., 3.9, -3.0
    S.camera(rig(t, dict(x=0, y=.8, z=-3, d=17, az=-9, el=5), (195.5, 2.5, dict(d=20.0, az=5, y=1.6)), (W(50, "came") - .6, 2.0, dict(x=-.2, y=1.0, z=-6, d=19.5, az=-3, el=8)), (an - 1.5, 2.2, dict(x=AX + .4, y=.4, z=AZ, d=15.5, az=6, el=3)), (W(51, "stamps") + .1, 1.9, dict(x=-1, y=3.0, z=AZ, d=27, az=-4, el=6)), seed=55, ap=.20, add=dict(x=-17*T_[1].inn(t), d=-1.3*T_[2].out(t))))
    street(S, t, FY, road=False); dim = 1 - .42*ez(t, W(50, "came") - .3, 1.4) + .42*ez(t, an - .6, .8)
    for i, (x, z) in enumerate(((9.5, -28), (-13.5, -30), (2.5, -34), (13, -38))): n = ("store_a_on", "store_b_on")[i % 2]; shopfront(S, n, x, FY, z, 7.6, shade=.95); drape(S, "banner2", x, FY + 8.9, z + .4, 7.0, ez(t, W(51, "stamps") - .5 + i*.18, .8), rz=swing(t, W(51, "stamps") + .3 + i*.18, 2, 1.7))
    shopfront(S, "store_a_on", AX, FY, AZ, 7.6, shade=dim); drape(S, "banner2", AX, FY + 8.9, AZ + .4, 7.0, ez(t, an - .35, .8), rz=swing(t, an + .4, 2.6, 1.7))
    shopfront(S, "store_b_on", BX, FY, BZ, 6.6); drape(S, "banner2", BX, FY + 7.8, BZ + .4, 6.2, 1, rz=swing(t, 196.2, 1.4, 2.0, .5))
    for i in range(9):                                                               # from the far store to the near one
        t0 = L(50) - .5 + i*.40; q = ez(t, t0, 2.6, e=SOFT)
        if t > t0 - .4 and q < 1:
            a_ = SOFT(min(1, q/.74)); b_ = SOFT(max(0, (q - .66)/.34)); x = mix(AX + 1.0 + rng(i, -1.2, 1.2), -2.5 + rng(i, -.6, .6, 2), a_) + 4.6*b_; z = mix(AZ + 1.2, BZ + 1.5 + .25*(i % 4), a_); person(S, "abcdegabc"[i], x, FY + .05 + .09*abs(math.sin(t*7 + i)), z, 3.6, INK, flip=i % 2 == 0, sh=.45, op=min(1, (t - t0 + .4)*3)*(1 - ez(q, .90, .1)))
    hero(S, "FROM OTHER STORES", -.3, 6.0, BZ + 1.5, 8.6, t, mn - .1, an - 1.3, c=INK); lab(S, "NEW SALES CAME MAINLY", -.3, 7.75, BZ + 1.5, 7.9, t, mn - .4, an - 1.35, h=.95, c=INK)

ST4 = (("gold", 52, "gold"), ("top", 52, "top"), ("blue", 52, "blue"), ("plaid", 52, "plaid"))
def s4(S, t):                                                                         # four rivals on four beats
    w = [W(52, k) for k in ("gold", "top", "blue", "plaid")]; g = 11.5; P = ((-g/2, g*.62), (g/2, g*.62), (g/2, -g*.62), (-g/2, -g*.62)); M = [(w[i] - .62, .85, dict(x=P[i][0], y=P[i][1], d=14.5, az=(-1)**i*5, ro=(-1)**i*1.5)) for i in range(1, 4)]
    S.camera(rig(t, dict(x=P[0][0], y=P[0][1], d=16, az=-6, ro=-2), (204.6, 1.3, dict(d=14.0, az=3)), *M, (w[3] - .05, 1.1, dict(x=0, y=0, d=44, az=0, ro=0)), seed=57, ap=.22, add=dict(d=-.9*T_[2].inn(t), y=30*T_[3].out(t))))
    wall(S, "cool", -14, 40, 34); [S.quad(tex("bar"), 0, 0, -13.5, w=.12, h=90, tint=GREY, op=.4) for _ in (0,)]
    for i, k in enumerate(("gold", "top", "blue", "plaid")): u = SNAP((t - w[i] + .42)/.55); pp = SNAP((t - w[3] - .3 - i*.07)/.6); stamp(S, P[i][0], P[i][1], .1 + 9*(1 - u), 9.4, (-5, 4, -3, 5)[i] + 26*(1 - u) + 1.5*pp, kind=k, op=min(1, 4*max(0, u)), sh=(.35, -.5, 30, .45))

def s5(S, t):                                                                         # the shell game
    FY = -4.6; sh_ = W(53, "shell"); X = [-3.35, 0, 3.35]; t1 = 210.2; sw = [(t1 + i*.62, .60, a) for i, a in enumerate(((0, 1), (1, 2), (0, 2), (1, 2), (0, 1)))]; lf = W(54, "giving") - .25
    S.camera(rig(t, dict(x=0, y=.2, d=15.5, az=8, el=12), (209.2, 2.4, dict(d=17.6, az=-4, el=9)), (sh_ - .7, 1.9, dict(d=16.2, y=.9, az=4, el=7)), (L(54) - .3, 2.2, dict(d=17.4, y=1.2, az=-3)), seed=59, ap=.26, add=dict(y=-22*T_[3].inn(t), x=17*T_[4].out(t))))
    wall(S, "kraft", -12, 17, 18, shade=.62); glow(S, 0, 4, -11, 26, .20); floor(S, "wood", FY, z=-1, w=60, d=26, shade=.8); pool(S, 0, FY + .03, 0, 18, 11, .2)
    pos = [0, 1, 2]; xx = {c: X[c] for c in range(3)}; zz = {c: 0. for c in range(3)}; slot = {0: 0, 1: 1, 2: 2}
    for (a0, d0, (p, q)) in sw:
        u = ez(t, a0, d0, e=SOFT); cp = [c for c in slot if slot[c] == p][0]; cq = [c for c in slot if slot[c] == q][0]
        if u <= 0: break
        xx[cp] = mix(X[p], X[q], u); xx[cq] = mix(X[q], X[p], u); zz[cp] = 2.4*math.sin(math.pi*u); zz[cq] = -2.2*math.sin(math.pi*u)
        if u >= 1: slot[cp], slot[cq] = q, p; xx[cp], xx[cq] = X[q], X[p]; zz[cp] = zz[cq] = 0.
        else: break
    for c in sorted(range(3), key=lambda c: zz[c]):
        l = 3.4*SNAP((t - lf - c*.14)/.7); up = 4.6*(1 - SNAP((t - 208.9 - c*.12)/.7)); s = SNAP((t - lf - c*.14 - .05)/.6)
        if l > 0: [stamp(S, xx[c] + (k - 1)*.42, FY + 1.05 + .28*k + .1*s, zz[c] - .3 + .1*k, 1.75*s, (k - 1)*-13, kind=("blue", "gold", "top")[(c + k) % 3] if False else "blank") for k in range(0)]; stamp(S, xx[c], FY + 1.25, zz[c] - .2, 2.0*s, (-7, 4, 9)[c], kind=("gold", "blue", "top")[c])
        S.quad(tex("blob"), xx[c] + .2, FY + .02, zz[c] + .1, w=4.2 + .5*l, h=2.0, r=(-90, 0, 0), op=.6*max(0, 1 - (l + up)/4)); S.quad(tex("beaker"), xx[c], FY + l + up, zz[c], h=3.4, anchor=(.5, 0), r=(0, 0, 180 + 10*l/3.4*(-1)**c))
    ai = ez(t, L(53) + .15, 1.0); af = max(0, t - L(54) + .15); ax = -11*(1 - ai)
    if af < 1.4: S.quad(tex("ad_head"), .1 + ax, 6.15 - 11*af*af, -.4, w=8.7, r=(0, 0, -1.6 - 9*(1 - ai) + swing(t, L(53) + 1.0, 1.4, 1.5) - 16*af*af), shadow=(.2, -.28, 22, .5))
    voice(S, "“a shell game”", 0, 3.35, .4, 8.8, t, W(53, "a") - .15, L(54) - .1, c=CREAM, shadow=(.05, -.08, 14, .6)); dateline(S, "SAFEWAY AD, 1955", 0, 8.35, .5, t, L(53) + .3, L(54) - .3, w=5.6)
    lab(S, "A FEW YEARS LATER", 0, 7.4, .4, 8.4, t, L(54) + .05, c=CREAM, h=1.05, shadow=(.05, -.07, 14, .6)); hero(S, "STAMPS TOO", 0, 5.0, .4, 9.2, t, W(54, "stamps") - .3, c=CREAM, shadow=(.05, -.08, 14, .6))

def s6(S, t):                                                                         # a hundred shops: one, then forty-seven
    one = W(55, "one") - .15; f = W(56, "fortyseven") - .55; W0 = 9.7; c = W0/10; ch = 1.13; Y0 = 2.9; order = sorted(range(100), key=lambda i: (rng(i, 0, 1, 5) if i != 44 else -1))
    S.camera(rig(t, dict(x=0, y=-.2, d=15, az=-8, el=-8, ro=2), (217.0, 2.5, dict(d=18.2, az=3, el=-4, ro=0)), (one - .9, 1.8, dict(x=0, y=1.2, d=16.0, az=-3)), (L(56) - .5, 2.0, dict(x=0, y=.2, d=18.6, az=4)), (f + .8, 2.0, dict(d=17.4, az=-2)), seed=61, ap=.22, add=dict(x=-17*T_[4].inn(t))))
    S.quad(tex("ledger"), 0, 0, -1.4, w=52, h=52, dof=False); S.quad(tex("vfade"), 0, 0, -1.3, w=30, h=40, op=0)
    for i in range(100):
        cx, r = i % 10, i // 10; a = SNAP((t - 216.75 - (cx + r)*.04)/.6); k = order.index(i); g = 1. if False else (ez(t, one + .1, .5) if k == 0 else ez(t, f + (k - 1)*.022, .45) if k < 47 else 0.); x = (cx - 4.5)*c; y = Y0 - r*ch; hp = pulse(t, one + .1, .25, .5) if k == 0 else pulse(t, f + (k - 1)*.022, .15, .35) if k < 47 else 0
        if a > 0: S.quad(tex("shop"), x, y + 6*(1 - a), .05 + .5*hp, w=.90*(1 + .18*hp), op=min(1, 3*a), sat=1 - .0*g, tint=mix((.62, .62, .62), (1.35, .30, .22), g), shadow=(.04, -.06, 6, .3))
    o = ez(t, L(56) - .15, .5)
    hero(S, "1950", -2.5, 7.35, .3, 4.4, t, W(55, "1950") - .3, L(56) - .3, c=INK, h=2.1); hero(S, "1%", 2.8, 7.35, .3, 4, t, one - .05, L(56) - .3, c=RED, h=2.1)
    hero(S, "1962", -3.0, 7.35, .3, 3.9, t, W(56, "1962") - .1, c=INK, h=2.1); n = 1 + 46*ez(t, f, 1.35, e=SOFT); oo = ez(t, f - .1, .3); digits(S, f"{int(round(n))}%", 2.3, 7.35, .3, 2.1, RED, oo) if oo else None
    lab(S, "OF GROCERY SALES WENT", 0, 5.65, .3, 8.6, t, W(55, "stores") - .2, h=.92); lab(S, "TO STORES WITH STAMPS", 0, 4.6, .3, 8.6, t, W(55, "stores") + .1, h=.92, c=RED); lab(S, "ONE SHOP = 1% OF U.S. GROCERY SALES", 0, -8.35 + .3, .3, 9.0, t, W(55, "grocery") - .6, c=hexc("#4a4a4e"), h=.62)

def curtain(S, t, tc, n="banner2", d=1.5):                                             # a banner falls past the lens and hides the cut
    u = (t - tc)/d; M = hud(S)
    if -.5 < u < .5: S.quad(tex(n), 0, 34*(-1 if u > 0 else -1)*(HERO(u + .5) - HERO(.5)) , 0, w=60, h=25, M=M, r=(0, 0, -3), dof=False, blur=2)

def s7(S, t):                                                                         # both have them: no reason to switch. The bill stays
    FY = -5.0; nr = W(58, "no"); ad = W(59, "advantage"); ds = W(59, "disappears"); bl = W(59, "bill"); X, Z = 4.75, -7.
    S.camera(rig(t, dict(x=0, y=1.0, z=-3, d=22, az=-6, el=5), (226.6, 2.5, dict(d=25.5, az=4, y=1.6)), (L(58) - .4, 2.2, dict(x=0, y=1.0, d=22.5, az=-5)), (ad - .6, 1.9, dict(y=2.2, d=19, az=3)), (bl - .8, 1.9, dict(y=.6, z=0, d=17.6, az=-3)), seed=63, ap=.20, add=dict(y=-17*T_[6].out(t))))
    street(S, t, FY); lose = ez(t, ds - .25, 1.1)
    for i in range(3, 0, -1):
        for s in (-1, 1): shopfront(S, "shop", s*(5.4 + .3*i), FY, Z - 9*i, 5.6, ry=-s*44, shade=.9); drape(S, "banner2", s*(5.0 + .3*i), FY + 6.5, Z - 9*i + .5, 4.6, 1, ry=-s*44)
    for s, n in ((-1, "store_b_on"), (1, "store_a_on")): shopfront(S, n, s*X, FY, Z, 7.6, ry=-s*44); drape(S, "banner2", s*(X - .5), FY + 9.0, Z + .5, 7.2, 1, ry=-s*44, rz=swing(t, L(57) + .2, 2, 1.8, .6), sat=1 - lose*.9, tint=mix((1, 1, 1), (.62, .62, .60), lose))
    for i in range(7):                                                               # shoppers step out, stop, look left and right
        a = ez(t, 226.9 + i*.18, 1.6); x = (i - 3)*1.05*a + rng(i, -.2, .2); z = -1.5 + 2.6*(i % 3) - 3*(1 - a); fl = math.sin(t*1.7 + i*2.1) > 0; person(S, "abcdegb"[i], x, FY + .08*abs(math.sin(t*6 + i))*(1 - a), z, 3.4, INK, flip=fl, sh=.45, op=min(1, a*3))
    hero(S, "NO REASON TO SWITCH", 0, 7.9, -3, 11.4, t, nr - .3, L(59) - .3)
    o = ez(t, ad - .35, .5); q = ez(t, ds - .1, 1.2)
    if o > 0 and q < 1: hero(S, "ADVANTAGE", 0, 7.7, -3, 9.6, t, ad - .4, ds + .05, c=RED)
    u = SNAP((t - bl + .35)/.75); S.quad(tex("bill"), 0, 1.4 + 15*(1 - u), 3.2, h=9.6, r=(0, 0, -3 + 14*(1 - u) + swing(t, bl + .3, 1.6, 1.2, 1.4)), op=min(1, 4*max(0, u)), shadow=(.4, -.5, 34, .5)) if u > 0 else None
    if u > 0: S.quad(tex("bar"), 0, 0, 0, w=.01, h=.01, op=0)

def s8(S, t):                                                                         # a dollar in pennies
    kp = W(61, "kept"); on = W(61, "one", 1) - .1 if False else W(61, "over") - .15; tw = W(62, "more") - .25; c = .93; Y0 = -.3
    S.camera(rig(t, dict(x=0, y=1.4, d=13, az=7, el=-14, ro=-3), (236.9, 2.5, dict(d=17.4, y=.6, az=-4, el=-6, ro=0)), (W(61, "out") - .3, 2.2, dict(d=18.4, y=-.2, az=3)), (kp - .5, 2.0, dict(d=17.8, y=.7, az=-3)), (L(62) - .3, 2.0, dict(d=17.8, y=.3, az=2)), seed=65, ap=.24, add=dict(y=17*T_[6].inn(t), x=17*T_[7].out(t))))
    S.quad(tex("ledger"), 0, 0, -1.4, w=52, h=52, dof=False)
    b = 1 - ez(t, L(61) - .5, .9)
    if b > 0: a = ez(t, 237.2, .9); S.quad(tex("bill"), 0, .8 - 18*(1 - b), .4, h=10.4, r=(0, 0, 3 - 12*(1 - b)), shadow=(.3, -.4, 30, .45))
    n1 = ez(t, W(61, "dollar") - .8, .8); b2 = 1 - ez(t, W(61, "the") - .1, .7)
    if n1 > 0 and b2 > 0: note(S, 0, 1.0 + 6*(1 - n1), .5, 9.0*(.7 + .3*b2), -3, op=min(1, n1*3)*b2)
    spend = {4: on, 5: tw, 6: tw + .15}
    for i in range(100):
        cx, r = i % 10, i // 10; a = SNAP((t - W(61, "the") - .02 - (cx + r)*.03)/.55)
        if a <= 0: continue
        x, y = (cx - 4.5)*c, Y0 + 1.9 - r*c; g = 0; z = .05; w = .88
        if i in spend: g = ez(t, spend[i], .95); tx, ty = {4: (-2.75, 4.6), 5: (1.75, 4.6), 6: (3.55, 4.6)}[i]; x, y = mix(x, tx, g), mix(y, ty, g) + 1.0*math.sin(math.pi*g); z = .1 + 2.4*math.sin(math.pi*g); w = mix(.88, 1.7, g)
        coin(S, 1, x, y + 5*(1 - a), z, w, rng(i, -25, 25)*(1 - g), op=min(1, 3*a), sh=(.05, -.07, 6, .4), shade=1 - .28*(1 - g)*ez(t, on, .8))
    lab(S, "KEPT AS PROFIT", -2.75, 7.55, .3, 4.7, t, kp - .15, h=.85); lab(S, "A LITTLE OVER 1¢", -2.75, 6.35, .3, 4.7, t, on + .1, h=.85, c=RED); lab(S, "STAMPS COST", 2.65, 7.55, .3, 4.4, t, W(62, "stamps") - .15, h=.85); lab(S, "MORE THAN 2¢", 2.65, 6.35, .3, 4.4, t, tw + .1, h=.85, c=RED)
    k = ez(t, kp - .3, .8); S.quad(tex("bar"), 0, 5.9, .02, w=.07, h=4.6*k, tint=INK, op=.5); lab(S, "OF EVERY DOLLAR, IN FIVE CHAINS THAT GAVE STAMPS", 0, -7.85, .3, 9.0, t, W(61, "chains") - .4, c=hexc("#4a4a4e"), h=.62)

def s9(S, t):                                                                         # one store stops: eight of ten shoppers leave
    FY = -5.4; sp = W(63, "stop"); al = W(64, "albuquerque"); dd = W(64, "did"); lo = W(65, "lost"); e8 = W(65, "eighty") - .3
    S.camera(rig(t, dict(x=0, y=1.8, d=15.5, az=-9, el=3), (247.7, 2.4, dict(d=18.4, az=4, y=.9)), (W(63, "why") - .3, 1.9, dict(d=16.0, y=2.2, az=-4)), (L(64) - .3, 2.2, dict(d=19.6, y=.8, az=4)), (lo - .9, 2.2, dict(d=18.0, y=.5, az=-4)), seed=67, ap=.22, add=dict(x=-17*T_[7].inn(t), y=17*T_[8].out(t))))
    street(S, t, FY, road=False, sky="dusk" if False else "sky"); off = ez(t, lo - .2, 2.2)
    shopfront(S, "store_a_on", 0, FY, -3, 9.0); S.quad(tex("store_a_off"), 0, FY, -2.99, h=9.0, anchor=(.5, 1), op=.75*off) if off else None
    d1 = ez(t, dd - .35, .5); fall = ez(t, dd + .15, 1.1, e=GLIDE) if False else ((max(0, t - dd - .15))**2)*9; by = FY + 10.4
    if fall < 16: rz = -62*SNAP((t - dd + .35)/.7) + (swing(t, dd + .2, 8, 1.0, .5) if d1 >= 1 else 0); S.quad(tex("banner2"), -3.9, by - fall, -2.4, w=7.8, r=(0, 0, rz), anchor=(0, 0), shadow=(.15, -.25, 16, .4))
    voice(S, "just stop?", 0, 7.4, 0, 7.0, t, W(63, "just") - .3, L(64) - .2, c=RED); lab(S, "ALBUQUERQUE", 0, 8.1, 0, 8.4, t, al - .3, e8 - .1, h=1.6); dateline(S, "TIME MAGAZINE, 1955", 0, 6.35, .1, t, W(64, "time") - .05, e8 - .15, w=7.4)
    for i in range(10):
        q = ez(t, lo - .35 + [0, 5, 2, 7, 9, 1, 4, 9, 3, 6][i]*.16, 1.9, e=SOFT) if i not in (4, 7) else 0; s = -1 if i < 5 else 1; a = SNAP((t - 247.6 - i*.07)/.8); x = (i - 4.5)*1.02 + s*9.5*q; z = (1.6, 3.0)[i % 2]; person(S, "abcdegcabd"[i], x, FY + .02 + .10*abs(math.sin(t*7 + i))*(0 < q < 1), z, 3.7, mix(INK, INK, q), flip=(s < 0) if q else i % 2 == 0, sh=.45, lift=9*(1 - a))
    hero(S, "−80%", 0, 6.7, .3, 8.2, t, e8, c=INK, h=3.6); lab(S, "OF ITS BUSINESS, IN TWO WEEKS", 0, 4.3, .3, 8.8, t, W(65, "its") - .3, h=.95)

def s10(S, t):                                                                        # squeezed from both sides; the bill goes behind the price tag
    st = L(66); ca = W(66, "carrying"); mv_ = L(67) - .35; pb = W(67, "put"); pt = W(68, "price") - .15; Y2 = -19.; FY = -3.6
    S.camera(rig(t, dict(x=0, y=.6, d=15, az=-7, el=3), (257.2, 2.3, dict(d=18.2, az=4)), (ca - .5, 1.7, dict(d=17.0, az=-3)), (mv_, 2.1, dict(y=Y2 + .3, d=18.4, az=4, el=4)), (pb - .3, 1.9, dict(d=16.6, y=Y2 - .2, az=-3)), (pt - .5, 1.7, dict(y=Y2 - 2.6, x=0, d=11.6, az=2, el=2)), seed=69, ap=.26, add=dict(y=-17*0 - 17*-T_[8].inn(t), x=17*OUT.out(t))))
    wall(S, "cool", -12, 24, 24, y=-9); a = SNAP((t - st + .15)/.7); b = SNAP((t - ca + .15)/.7); sq = 1 - .16*a - .14*b
    S.quad(tex("blob"), 0, FY - .1, 0, w=11, h=2.2, op=.4); S.quad(tex("store_a_on"), 0, FY, 0, h=5.6, anchor=(.5, 1), sx=sq, sy=1 + .10*(a + b), r=(0, 0, .8*math.sin(t*22)*pulse(t, ca + .2, .1, .5)))
    for s, u, big, sm, n in ((-1, a, "−80%", "STOP", 0), (1, b, "−2¢", "CARRY ON", 1)):
        x = s*(2.42 + 8*(1 - u)); y = 5.3; S.quad(tex("bar"), x, y, 1.2, w=4.4, h=4.4, tint=(INK, RED)[n], shadow=(.25, -.35, 24, .45), r=(0, 0, s*-2*u)); 
        if u > .02: S.word(textw(sm, "info", 3.6, height=1.0), x, y + 1.0, 1.3, tint=CREAM); S.word(textw(big, "hero", 3.6, height=1.7), x, y - 1.15, 1.3, tint=CREAM)
        S.quad(tex("bar"), s*(3.55 + 8*(1 - u) + .35), FY + 2.9, .9, w=1.45, h=6.6, tint=(INK, RED)[n], shadow=(.25, -.35, 24, .4))
    # the shelf below
    S.quad(tex("blob"), 0, Y2 - 2.8, -1.0, w=14, h=3, op=.4); 
    for n, x, hh in (("cereal", -3.9, 5.0), ("milk", -1.35, 4.6), ("can1", 1.15, 3.2), ("nut", 3.95, 2.9)): stand(S, n, x, Y2 - 1.55, -.3, hh, sh=.4)
    u = ez(t, pb - .15, 1.35); by = Y2 + 6.9 - 9.75*u; q = ez(t, mv_ + .3, 1.2)
    S.quad(tex("plank"), 0, Y2 - 2.0, 0, w=15, h=.95)
    if u < 1: S.quad(tex("bill"), 0, by + 5*(1 - q), .25, h=6.0*(1 - .55*u), r=(0, 0, 4*(1 - u) + 2*math.sin(t*2)*(1 - u)), shadow=(.2, -.3, 22, .45), op=1)
    for i, x in enumerate((-7.2, -3.7 if False else -7.2, 7.2)): S.quad(tex(f"shelf{i + 1}"), x, Y2 - 3.3, .5, w=4.2, shadow=(.15, -.2, 14, .4))
    p = pulse(t, pb + 1.0, .25, .5); S.quad(tex("shelf0"), 0, Y2 - 3.3 + .1*p, .6, w=5.6*(1 + .05*p), r=(0, 0, 0), shadow=(.18, -.25, 18, .45))

SCENES = [(178.1, s1)] + list(zip(C, (s2, s3, s4, s5, s6, s7, s8, s9, s10)))
