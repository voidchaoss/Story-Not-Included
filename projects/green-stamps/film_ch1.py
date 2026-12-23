"""Chapter 1, The gift. A dark bottle-green void: the book, the word 'gifts', the coffeepot, eight books."""
from cast import *
A1, A2, A3 = Through(8.15, 1.35), Through(12.62, 1.25), Through(23.0, 1.4)
OUT = Through(37.88, 1.4)
RAIN = [("can1", 2.0), ("milk", 2.7), ("bread", 1.5), ("cereal", 2.8), ("can2", 2.0), ("soap", 2.3), ("can3", 2.0)]

def s1(S, t):
    S.camera(rig(t, dict(x=1.15, y=-1.2, d=5.6, az=-20, el=8, ro=12), (-.55, 3.2, dict(x=0, y=.9, d=19, az=5, el=2, ro=-1.5)), (5.0, 1.5, dict(y=.2, az=-7, ro=1.5, d=18)), seed=2, ap=.34, add=dict(y=17*A1.out(t))))
    wall(S, "night", travel=6); glow(S, 0, 1, -12, 34, .16, "gglow"); glow(S, -3, 5, -11, 20, .10)
    # $120 climbs behind the book while a cart's worth of groceries falls past
    u = ez(t, 1.75, W(1, "twenty") - 1.55, e=GLIDE); n = int(round(120*u)); y = add_(t, 5.2, (.6, 1.6, .9)); o = ez(t, 1.55, .6)
    if o: digits(S, f"${n}", 0, y + .2, -3.4, 4.0, CREAM, o, blur=(1 - o)*20)
    lab(S, "OF SHOPPING", 0, y - 2.35, -3.3, 7, t, W(1, "shopping") - .25, c=MANILA, h=.95)
    def rain(front):
        for i in range(22):
            nm, h = RAIN[i % 7]; z = rng(i, -7, -4.4) if i % 3 else rng(i, 3.4, 6.2)
            if (z > 0) != front: continue
            t0 = 1.75 + i*.135; q = (t - t0)/1.75
            if 0 < q < 1: x = rng(i, -5.6, 5.6, 1)*(1 - z/18); u2 = q*q*.62 + q*.38; S.quad(tex(nm), x, (13 - 27*u2)*(1 - z/24), z, h=h, r=(0, 0, rng(i, -40, 40, 2) + q*rng(i, -110, 110, 3)), shadow=(.2, -.3, 20, .25, -.5), sat=.8)
    rain(False)
    # the book: stamps first, then it shuts and turns on 'three dollars'
    op = add_(t, 176, (5.15, 1.15, -176)); bx = add_(t, -1.15, (5.15, 1.2, -1.0)); w = 4.4; by = add_(t, -1.4, (5.3, 1.4, 1.15)); rz = add_(t, 4, (-.5, 3, -7), (5.2, 1.5, 9)); q = ez(t, W(2, "three") - .45, .75, e=HERO)
    for i in range(3): a = ez(t, W(2, "three") - .5 + i*.13, .8, e=HERO); note(S, -.1 + (i - 1)*.5*a, by - .4 - 3.35*a - i*.35*a, -.7 + .15*i, 5.6, (i - 1)*7*a + 2, shade=1 - .45*q)
    book(S, G(bx, by, 0, (0, 0, rz)), w, "bk_full", op)
    if q > 0: S.word(textw("$3", "hero", 3.0), 0, by - 5.35, 1.2, tint=CREAM, fn=rise(t, W(2, "three") - .28, 2.2), shadow=(.1, -.14, 16, .7)); lab(S, "OF GOODS", 0, by - 6.3, 1.2, 6, t, W(2, "goods") - .3, c=MANILA, h=.8, shadow=(.06, -.08, 12, .7))
    rain(True)

def s2(S, t):
    t3 = W(3, "gifts"); z = zoom(1, 1/30., P0(A2, t))
    fl = add_(t, 0, (W(4, "who") - .5, 1.25, 180)); sw = swing(t, 8.45, 11, 2.3, .75); X, Y = 0, 3.6
    S.camera(rig(t, dict(x=0, y=.2, d=17), (8.1, 2.2, dict(d=16, az=5)), (10.2, 2.0, dict(d=14.5, az=-5, y=0)), seed=4, ap=.3, add=dict(y=17*A1.inn(t) + Y*P0(A2, t), d=math.log(z)))); wall(S, "night", travel=6); glow(S, 0, 2, -12, 30, .16, "gglow")
    for i in range(9): stamp(S, rng(i, -6.5, 6.5), 9 - (t - 8)*rng(i, .5, 1.1, 1) - rng(i, 0, 15, 2), rng(i, -8, -4, 3), rng(i, 1.2, 2.2, 4), rng(i, -30, 30, 5) + 8*math.sin(t*.8 + i), ry=30*math.sin(t*.9 + i*2), shade=.55)
    tag(S, "tag_gift", X, Y, 0, 9.2, rz=sw + drift(t, 3, 1.2), ry=fl, string=(.4, 14, -.6)); hole = P0(A2, t)
    q = lab(S, "THE COMPANY CALLED THEM", 0, 5.9, 1, 7.6, t, 8.55, 10.4, MANILA, h=.9)
    voice(S, "who paid?", 0, -.7, .3, 5.0, t, W(4, "who") + .22, 12.0, INK)
    if hole > .2: glow(S, X, Y, -1.5, 3.2, .7*ez(t, 12.0, .6), "gglow")
    for i in range(3): stamp(S, (-5.4, 5.3, -4.6)[i], (5.5, -5.5, -8)[i] - (t - 8.2)*.5, 5.5 + i*.4, 2.6, (20, -25, 12)[i] + drift(t, i, 6), ry=20*math.sin(t + i), shade=.6)

def s3(S, t):
    t8 = W(8, "eight"); z = math.log(2.6)*-P1(A2, t); FY = -4.6; r = ez(t, 12.45, 1.9)
    S.camera(rig(t, dict(x=0, y=.4, d=15.5, az=-10, el=1), (12.3, 2.6, dict(d=17.5, az=6, el=5, y=.6)), (L(6) - .3, 1.7, dict(d=21, az=-4, y=1.2, el=4)), (L(7) - .35, 1.5, dict(x=2.7, y=-2.6, d=11.8, az=3, el=2)), (t8 - .5, 1.2, dict(d=12.6, x=2.3, y=-2.3, az=-3)), seed=6, ap=.32, add=dict(d=z, y=17*A3.out(t))))
    wall(S, "night", travel=6); pg = ez(t, L(6) - .35, 1.5); glow(S, 0, 2, -12, 28, .22*r, "gglow")
    PX, PY = add_(t, -14, (L(6) - .4, 1.4, 14.6)), 1.4
    if pg > 0:                                                                        # our own catalog page slides in behind
        S.quad(tex("cream"), PX, PY, -2.2, w=12.4, h=17.6, r=(0, 0, 0), shadow=(.4, -.5, 40, .6, -.8)); S.quad(tex("bar"), PX, PY + 5.35, -2.15, w=11.2, h=.05, tint=INK); w_ = lambda s, y, ww, t0, c=INK, role="hero", h=99: S.word(textw(s, role, ww, height=h), PX, y, -2.1, tint=c, fn=rise(t, t0, 1))
        w_("1966", PY + 6.0, 6.8, W(6, "1966") - .35); w_("CATALOG", PY + 4.35, 6.4, W(6, "catalog") - .25, DGREEN, "info", 1.35)
        for i, (n, h, x) in enumerate((("lamp", 2.6, -4.3), ("cup", 1.5, -4.2), ("glass", 1.7, 4.3))): S.quad(tex(n), PX + x, PY + (2.2, -1.2, 1.9)[i], -2.12, h=h, sat=.2, op=.42)
        lab(S, "STAINLESS STEEL COFFEEPOT", PX, -5.55, -1.0, 7.2, t, W(6, "steel") - .2, L(7) - .35, c=INK, h=.72)
    pool(S, 0, FY + .02, 1, 12, 7, .10*r, "gglow"); lf = add_(t, -10.5, (12.35, 1.9, 10.5)); px = add_(t, 0, (L(6) - .2, 1.5, -.75)); o = ez(t, 12.4, .8)
    stand(S, "pot", px, FY, 0, add_(t, 7.4, (L(6) - .3, 1.5, -.4)), lift=lf if lf < 0 else 0, sh=.6*pg, shade=add_(t, .25, (12.5, 1.6, .85)), op=o)
    sx = add_(t, -6, (13.2, 1.7, 13, GLIDE)); glow(S, sx, 0, .6, 5, .12*pulse(t, 13.2, .8, .9))
    # the place where the price should be
    e = ez(t, L(7) - .1, .8); e2 = ez(t, t8 - .3, .5)
    if e: S.quad(tex("dash"), 3.75, -2.75, -.4, w=3.5*(1.06 - .06*e), tint=INK, op=e*(1 - e2)); lab(S, "PRICE", 3.75, -1.25, -.4, 2.2, t, W(7, "price") - .3, t8 - .35, c=INK, h=.66)
    if e2: S.word(textw("8", "hero", 1.9), 3.75, -2.5, -.2, tint=DGREEN, fn=rise(t, t8 - .3, 2.4)); S.word(textw("BOOKS", "hero", 3.3), 3.75, -3.75, -.2, tint=INK, fn=rise(t, W(8, "books") - .3, .9))

def s4(S, t):
    FY, HH, Wb = -7.0, .86, 5.4; tb = [W(9, "eight") - .45 + i*.33 for i in range(8)]; cnt = sum(ez(t, x + .30, .30, e=SOFT) for x in tb); pull = ez(t, L(11) - .1, 1.6); up = ez(t, W(11, "follow") - .7, 1.9); far = ez(t, W(11, "way") - .5, 1.6)
    S.camera(rig(t, dict(x=0, y=-3.5, d=15, az=-8, el=7), (22.7, 1.4, dict(y=-1.2, d=16.5)), (23.2, 2.4, dict(y=.1, d=18.8, az=4, el=5)), (L(10) + .1, 1.6, dict(y=1.1, d=18.5, az=-5, el=4)), (W(10, "twentyfour") - .8, 1.2, dict(y=1.9, x=.4, d=16, az=2)), (L(11) - .3, 1.9, dict(x=1.0, y=-2.9, z=3.0, d=17, az=9, el=14, f=4)), (W(11, "follow") - .7, 2.0, dict(x=1.2, y=-6.3, z=6.0, d=15, az=0, el=56, f=5)), (W(11, "all") - .5, 2.2, dict(d=10.5, ro=-9, y=-6.4, z=5.2, f=5)), seed=8, ap=.30, add=dict(y=17*A3.inn(t), x=17*OUT.out(t))))
    wall(S, "night", travel=17, y=4); glow(S, 0, 3, -13, 36, .18, "gglow"); floor(S, "desk", FY, z=2, w=70, d=40, shade=.42); pool(S, 0, FY + .03, 2, 26, 20, .14)
    o = ez(t, 23.3, .6)*(1 - ez(t, L(11) - .2, .7)); k = ez(t, W(10, "bought") - .3, 1.0)
    digits(S, f"${int(round(cnt*120))}", add_(t, 0, (W(10, "bought") - .3, 1.1, 0)), 6.55, -4.5, 4.0, CREAM, o, blur=(1 - o)*20); lab(S, "OF SHOPPING", 0, 4.35, -4.4, 7, t, W(9, "shopping") - .3, L(11) - .2, MANILA, h=.9)
    out = 7; drop = ez(t, L(11) + .25, .8, e=SOFT)*HH
    def lift(i): u = clamp((t - tb[i])/.42); return 15*(1 - SNAP(u)) if u < 1 else 0
    n = sum(1 for x in tb if t > x)
    if n: S.quad(tex("blob"), .1, FY + .02, .2, w=8.6, h=5.4, r=(-90, 0, 0), op=.6)
    order = 3                                                                         # the fourth book is the one we follow
    for i in range(n):
        if i == order and pull > 0: continue
        y = FY + i*HH + lift(i) - (drop if i > order else 0); x = rng(i, -.14, .14)
        if i == n - 1 or lift(i + 1 if i < 7 else i) > .3: S.quad(tex("bk_cover"), x, y + HH, -Wb*BA/2, w=Wb, h=Wb*BA, r=(-90, 0, 0), dof=False)
        S.quad(tex("bookedge"), x, y + HH/2, 0, w=Wb, h=HH, shadow=(.10, -.10, 10, .4, -.05))
    tp = L(10) + .15; q = clamp((t - tp)/.55); top = FY + 8*HH - drop
    if t > tp:
        stand(S, "pot", -.5, top, -1.4, 3.7, lift=9*(1 - SNAP(q)), sh=.5); a = ez(t, W(10, "twentyfour") - .3, .7)
        if a: tag(S, "tag_blank", 2.35, top + 3.3, -.6, 3.2, rz=swing(t, W(10, "twentyfour") - .1, 9) + 3, string=(.45, top + 2.9, -1.2), op=a); S.word(textw("$24", "hero", 1.55), 2.42, top + 1.55, -.45, tint=INK, fn=rise(t, W(10, "twentyfour") - .15, .8))
    if pull > 0:
        z = 9.4*pull; bx = rng(order, -.14, .14) + 1.1*pull; by = FY + order*HH - (order*HH - .03)*ez(t, L(11) + .55, 1.1); S.quad(tex("blob"), bx + .3, FY + .025, z - 3.4, w=8, h=9.5, r=(-90, 0, 0), op=.5*ez(t, L(11) + .4, .9)); book3(S, bx, by, z, Wb, HH)
    for i in range(4): stamp(S, (-5.2, 5.6, -4.5, 5.0)[i], (6, 1.0, -5, 8)[i] - (t - 23)*.12, 6, 1.7, (14, -20, 30, 8)[i] + drift(t, i, 5), ry=22*math.sin(t*.7 + i), shade=.5, op=1 - up)

SCENES = [(0, s1), (8.15, s2), (12.62, s3), (23.0, s4)]
