"""Chapter 2, At the checkout. Cream and manila: the 1965 photos, stamps into a book, the shops multiply, a receipt with nothing on it."""
from cast import *
from film_ch1 import OUT as A0
A1, A2, A3, A4, A5, A6 = (Through(c, 1.35) for c in (43.92, 58.45, 67.42, 72.55, 77.82, 84.15)); OUT = Through(89.8, 1.4)
SK = PAPER
def photo(S, n, box, H, z, cx=0, cy=0, asp=1640/2400, **k):
    """A cutout put back exactly where it was in its photo. H: height of the whole photo in world units."""
    x0, y0, x1, y1 = box; Wd = H*asp; return S.quad(tex("ph_" + n), cx + ((x0 + x1)/2 - .5)*Wd, cy + (.5 - (y0 + y1)/2)*H, z, h=(y1 - y0)*H, **k)

def s1(S, t):                                                                         # the checkout, 1965
    S.camera(rig(t, dict(x=.6, y=.6, d=15, az=-9, el=2), (37.3, 2.6, dict(x=0, y=.4, d=17.5, az=4, el=1)), (L(13) - .4, 1.9, dict(x=-.6, y=.9, d=15.5, az=-3)), (W(13, "cashier") - .5, 1.9, dict(x=1.5, y=-2.6, d=9.2, az=3, el=3, ro=1.5)), seed=11, ap=.30, add=dict(x=17*A0.inn(t), y=-17*A1.out(t))))
    wall(S, "cream", -10, 17, 18); photo(S, "checkout_bg", (0, 0, 1, 1), 30.5, -6, 0, 0, sat=1); g = ez(t, W(13, "handed") - .5, 1.1); sh = (.3, -.25, 34, .42, -1.2)
    photo(S, "pair", (0, .1567, .8427, .9996), 21, 0, shadow=sh); photo(S, "stamps", (0, .1567, .8427, .9996), 21, .04, op=g); glow(S, 2.6, -4.2, .3, 7, .20*g, "gglow")
    stand(S, "bag", -3.6, -9.3, 4.2, 5.4, rz=-3, sh=0, blur=4, shade=.72); stand(S, "can2", 4.7, -9.6, 4.6, 3.2, rz=4, sh=0, blur=4, shade=.8); dateline(S, "CHECKOUT, 1965", 0, 6.2, 2.2, t, L(12) + .35, 41.6)
    for i in range(4): u = ez(t, W(13, "handed") - .35 + i*.12, 1.3); stamp(S, 2.4 + rng(i, -3.2, 2.0)*u, -4.0 + rng(i, 1.6, 4.4, 1)*u, .5 + rng(i, 1, 4.5, 2)*u, 1.0 + .2*i, rng(i, -40, 40, 3)*u, ry=140*(1 - u), op=ez(t, W(13, "handed") - .3 + i*.12, .3))

def s2(S, t):                                                                         # ten cents, one stamp; the page fills; five weeks
    BY, CY, wP = -17.5, -36.0, 6.6; t12 = W(16, "twelve"); t17 = W(17, "typical"); five = W(17, "five")
    S.camera(rig(t, dict(x=0, y=1.0, d=15.5, ro=-3, el=-2), (43.4, 2.3, dict(d=17.2, ro=1, az=4)), (L(15) - .65, 1.6, dict(y=BY, d=17, az=-4, ro=-1.5)), (48.6, 2.6, dict(d=15.2, az=3, ro=1)), (t12 - .5, 1.5, dict(d=18.6, y=BY + 1.0, az=-3, ro=0)), (t17 - .55, 1.6, dict(y=CY, d=18, az=3)), (five - 1.0, 1.8, dict(d=16.6, az=-3, y=CY - .2)), seed=13, ap=.34, add=dict(y=-17*A1.inn(t), x=17*A2.out(t))))
    tiles(S, "cream", (30, 0, -30, -60), -1.2)
    for i in range(3): S.quad(tex("winlight"), 1.5 - .06*(t - 44), (1, -18, -36)[i], -1.1, w=13, op=.16, blend=1, dof=False)
    # one dime, one stamp
    k = SNAP((t - L(14) + .25)/.7); r = ez(t, L(14) - .25, 1.0); coin(S, 10, -2.3, 3.4 + 9*(1 - k), .4 + 2*(1 - k), 3.9, ry=360*(1 - r), rz=-8*(1 - r) - 4); a = W(14, "one") - .15; q = SNAP((t - a)/.6)
    hero(S, "10¢", 2.45, 3.4, .2, 3.5, t, W(14, "ten") - .35, h=3.0)
    if q > 0: stamp(S, -2.3, -2.2, .4 + 5*(1 - q), 3.3, 6 - 40*(1 - q), op=min(1, q*3), sh=(.12, -.16, 16, .4))
    hero(S, "1", 2.0, -1.6, .2, 2.2, t, a + .15, h=3.0, c=RED); lab(S, "STAMP", 2.5, -4.1, .2, 3.4, t, W(14, "stamp") - .2, h=1.05); S.quad(tex("bar"), 0, .75, .0, w=8.8*ez(t, a - .1, .9), h=.06, tint=INK, op=.5)
    # pasted, one after another, faster and faster
    full = ez(t, t12 - .1, .3); ts = [L(15) + .55 + 3.6*(1 - (1 - i/50)**1.6) for i in range(50)]
    def page(M):
        for i, x in enumerate(ts):
            u = (t - x)/.55
            if u <= 0 or full >= 1: continue
            p = HERO(u); cx, cy = cell(i, wP); s = rng(i, -1, 1, 5); q = at(M, (cx + s*3.5*(1 - p), cy - (6 + rng(i, 0, 3, 6))*(1 - p), .02 + 3.2*math.sin(math.pi*p)*(1 - p*.4))); stamp(S, *q, CELLW*wP*(1 + .9*(1 - p)), s*70*(1 - p), rx=-50*(1 - p), sh=(.02 + .3*(1 - p), -.03 - .4*(1 - p), 4 + 14*(1 - p), .35))
        if full: pass
    book(S, G(0, BY + .1, 0, (0, 0, -1)), wP, "blank" if full < 1 else "full", 180, draw=page, sh=(.3, -.4, 30, .4))
    if t > t12 - .2:                                                                  # the pages turn while the count runs
        for i in range(7):
            u = ez(t, t12 - .25 + i*.13, .6, e=SOFT)
            if 0 < u < 1: rx = -180*u; S.quad(tex("bk_full_b" if u < .5 else "bk_full_a"), 0, BY + .1, .06 + .02*i, w=wP*.99, h=wP*.99*(BA if u < .5 else BU), anchor=(.5, 0 if u < .5 else 1), r=(rx if u < .5 else 180 + rx, 0, -1), shade=1 - .35*math.sin(math.pi*u))
    c = ez(t, t12 - .2, 1.25, 50, 1200, GLIDE); o = ez(t, t12 - .3, .35)
    if o and t < 56: digits(S, f"{int(round(c)):,}", 0, BY + 7.35, 1.4, 2.9, INK, o); lab(S, "STAMPS FILL ONE BOOK", 0, BY + 5.55, 1.3, 7.6, t, W(16, "filled") - .3, c=RED, h=.9)
    # five weeks of food
    P = [(-3.1, 3.5), (0.1, 3.9), (3.3, 3.4), (-1.65, -.6), (1.75, -.4)]
    for i, (x, y) in enumerate(P):
        u = SNAP((t - (t17 + .75 + i*(five - t17 - .85)/4))/.65)
        if u > 0: S.quad(tex(f"week{i+1}"), x, CY + y, .1 + i*.04 + 4*(1 - u), w=2.95, r=(40*(1 - u), 0, rng(i, -5, 5) + 25*(1 - u)), op=min(1, u*3), shadow=(.14, -.2, 16, .4))
    lab(S, "A CITY FAMILY IN THE 1950s", 0, CY + 6.6, .1, 9.0, t, W(17, "city") - .3, h=.95); voice(S, "of food", 0, CY - 3.25, .8, 4.6, t, W(17, "food") - .45, c=RED)
    for i, (n, h, x) in enumerate((("cereal", 3.0, -3.2), ("milk", 2.8, -1.45), ("bread", 1.45, 2.6), ("can1", 1.9, .35), ("can3", 1.9, 4.05))):
        u = ez(t, t17 - .75 + i*.12, .95); S.quad(tex(n), x, CY - 10.1 + 3.0*u + (0 if n != "bread" else -.2), 1.8 + .3*(i % 2), h=h, anchor=(.5, 1), shadow=(.2, -.2, 18, .35))

def s3(S, t):                                                                         # the redemption center, then a shelf: one lamp, or six glasses
    X2 = 15.5; tl = W(19, "lamp"); six = W(19, "six")
    S.camera(rig(t, dict(x=.3, y=1.2, d=17.5, az=6), (58.2, 2.4, dict(x=0, y=.2, d=16.2, az=-4)), (W(18, "traded") - 1.2, 1.9, dict(x=1.0, y=-.6, d=12.8, az=2)), (L(19) - .75, 1.8, dict(x=X2, y=2.6, d=15.5, az=-4)), (six - .75, 1.6, dict(x=X2, y=-2.6, d=16.2, az=3)), (66.0, 1.6, dict(d=17.6, y=-.6)), seed=15, ap=.30, add=dict(x=17*A2.inn(t), y=17*A3.out(t))))
    S.quad(tex("cream"), -4, 0, -5.4, w=60, h=44, dof=False); S.quad(tex("cream"), X2 + 6, 0, -3.2, w=30, h=44, dof=False, shade=.34); photo(S, "counter_bg", (0, 0, 1, 1), 27.5, -5.2, 0, 0, 1591/2400); S.quad(tex("blob"), 9.0, 0, -3.1, w=5, h=44, op=.55)
    sh = (.3, -.3, 30, .4, -1); photo(S, "clerk", (.4758, .2554, .8479, .625), 21.5, -.8, asp=1591/2400, shadow=sh); u = ez(t, W(18, "book") - .5, 1.7); p = (add_(t, -3.6, (W(18, "carried") - .3, 2.6, 5.4)), add_(t, -8.5, (W(18, "carried") - .3, 2.6, 6.9)), add_(t, 3.4, (W(18, "carried") - .3, 2.6, -2.9)))
    S.quad(tex("bk_cover"), *p, w=2.7, r=(-46, 0, -14 + 10*u), shadow=(.2, -.3, 18, .5)); photo(S, "head", (0, .4212, .3539, .9996), 22, 2.6, -1.2 + add_(t, 0, (58.0, 6, .7)), -1.6, 1591/2400, blur=5, shade=.8); dateline(S, "REDEMPTION CENTER, 1965", 0, 6.5, 2.0, t, L(18) + .4, 61.6, w=8)
    # the shelf
    on = ez(t, tl - .02, .16, e=SOFT); wl = SNAP((t - L(19) + .5)/.9)
    for y in (-.55, -6.1): S.quad(tex("blob"), X2 + .4, y - 1.0, -2.6, w=13, h=2.6, op=.35); S.quad(tex("plank"), X2, y - .28, -1.0, w=12.4, h=.62)
    glow(S, X2, 4.3, -2.4, 17, .20*on, "glow"); lx = X2 + 1.6
    stand(S, "lamp", lx, -.3, -.9, 5.6, lift=9*(1 - wl), sh=.4); S.quad(tex("lamp_on"), lx, -.3 + 9*(1 - wl), -.88, h=5.6, anchor=(.5, 1), op=on) if on else None; glow(S, lx, 3.6, -.7, 6.5, .16*on)
    S.quad(tex("bk_cover"), X2 - 2.75, .75, -.8, w=2.8, r=(0, 0, 4), shadow=(.1, -.15, 12, .4)); hero(S, "1 BOOK", X2 - 2.75, 3.1, -.7, 2.9, t, W(19, "one") - .2, c=CREAM)
    for i in range(6): u = clamp((t - six + .35 - i*.13)/.5); stand(S, "glass", X2 - 3.9 + i*1.56, -5.85, -.9 + .02*i, 2.55, lift=6.5*(1 - SNAP(u)), sh=.35, op=min(1, u*4), rz=(1 - SNAP(u))*rng(i, -20, 20))
    voice(S, "or six glasses", X2, -1.95, -.7, 6.8, t, six - .25, c=CREAM)
    for i in range(2): stamp(S, X2 + (-5.4, 5.7)[i], (7, -7.6)[i], 4.5, 2.6, (18, -15)[i] + drift(t, i, 5), shade=.7)

def s4(S, t):                                                                         # an old idea: Puck, 1907; the company, 1896
    y6 = W(20, "1896") if True else 0; S.camera(rig(t, dict(x=-1.0, y=3.3, d=7.4, az=5, ro=3), (67.1, 2.9, dict(x=.4, y=2.6, d=9.4, az=-3, ro=1)), (W(20, "company") - .7, 1.9, dict(x=0, y=-.2, d=18.2, az=3, ro=-1)), seed=17, ap=.28, add=dict(y=17*A3.inn(t), x=-17*A4.out(t))))
    wall(S, "wood", -9, 18, 10, shade=.62); glow(S, 0, 3, -8, 24, .16); S.quad(tex("ph_puck"), 0, .9, 0, h=14.6, r=(0, 0, 1.5), shadow=(.4, -.55, 40, .6, -.8))
    a = y6 - .85; u = ez(t, a, .9)
    if u: S.quad(tex("bar"), 0, -3.95, 1.4, w=9.2*ez(t, a, .7), h=.12 + 4.15*ez(t, a + .15, .75), tint=INK, shadow=(.2, -.25, 22, .5)); hero(S, "1896", 0, -4.42, 1.5, 6.2, t, a + .2, c=CREAM); lab(S, "THE COMPANY IS FOUNDED", 0, -2.5, 1.6, 7.6, t, a + .1, c=CREAM, h=.82, shadow=(.04, -.06, 14, .95))
    dateline(S, "PUCK MAGAZINE, 1907", 0, 7.0, 1.4, t, W(20, "old") - .1, w=7.2)
    for i, k in enumerate(("lion", "eagle", "crown")): e = ez(t, 67.3 + i*.2, 2.2); S.quad(tex("doc_" + k), (-4.5, 4.6, 4.7)[i] + (1 - e)*(-6, 6, 6)[i], (2.2, 5.4, .6)[i] + drift(t, i, .3), (2.6, 3.4, 4.0)[i], w=(3.4, 3.0, 3.0)[i], r=(0, 0, (-12, 10, -15)[i] + drift(t, i + 3, 4)), shadow=(.2, -.3, 20, .45), shade=.95)

def s5(S, t):                                                                         # after 1950 the shops multiply
    boom = W(21, "exploded") - .75; FY = -5.2; pk = W(21, "supermarkets")
    S.camera(rig(t, dict(x=0, y=1.0, d=15, az=-7, el=1), (72.2, 2.4, dict(d=17.0, az=4)), (pk - .5, 2.0, dict(y=1.6, d=20, az=-4, el=5)), (boom - .8, 2.2, dict(y=4.6, z=-8, d=36, az=3, el=17, f=-8)), seed=19, ap=.20, add=dict(x=-17*A4.inn(t), y=17*A5.out(t))))
    wall(S, "sky", -58, 36, 30, y=8); floor(S, "cream", FY - .1, z=-22, w=110, d=70, shade=.82)
    rows = [(r, c) for r in range(7, -1, -1) for c in range(-(r+1)//2 - (r > 0), (r+1)//2 + 1 + (r > 0))]
    for r, c in rows:
        z = -6.4*r; x = c*9.3 + (4.65 if r % 2 else 0); first = r == 0 and c == 0; t0 = 71.2 if first else (pk - .1 + .22*abs(c) if r == 0 else (pk + .5 + .12*abs(c) if r == 1 else boom - .5 + (r - 2)*.13 + rng(r*9 + c, 0, .12))); u = SNAP((t - t0)/.75)
        if u <= 0 or abs(x) > 7 + 8*r + 5: continue
        n = "store_a_on" if (r + c) % 2 == 0 else "store_b_on"; h = 6.9; S.quad(tex("blob"), x, FY + .02, z + .9, w=11, h=3.2, r=(-90, 0, 0), op=.4*u); S.quad(tex(n), x, FY - h*.35*(1 - u), z, h=h*(.55 + .45*u), anchor=(.5, 1), op=min(1, u*3)); b = SNAP((t - t0 - .3)/.6)
        if b > 0: S.quad(tex("banner"), x, FY + 7.15, z + .3, w=6.4*b, r=(0, 0, rng(r*7 + c, -2, 2)), shadow=(.1, -.2, 12, .4))
    o = 1 - ez(t, boom - .6, .6); hero(S, "1950", 0, 6.4, -.5, 7.4, t, W(21, "1950") - .3, boom - .6, c=INK, shadow=(.08, -.1, 14, .2)); lab(S, "AFTER", 0, 8.9, -.4, 2.6, t, W(21, "after") - .15, boom - .6, h=.9)
    for i in range(30):
        q = (t - boom + .1 - rng(i, 0, .35))/1.5
        if 0 < q < 1: e = 1 - (1 - q)**2.2; a = rng(i, 0, 6.28, 1); R = rng(i, 5, 15, 2)*e; stamp(S, R*math.cos(a), FY + 5 + R*math.sin(a)*.9 + 2*e, -2 + 26*e*rng(i, .3, 1, 3), 1.7, rng(i, 0, 360, 4) + 240*e, ry=200*e, op=min(1, q*8)*(1 - ez(q, .75, .25)))

def s6(S, t):                                                                         # more than six in ten
    FY = -6.0; tsix = W(22, "six"); S.camera(rig(t, dict(x=-1, y=1.2, d=16.5, az=-8, el=5), (77.6, 2.6, dict(x=0, d=18.6, az=5, y=.9)), (tsix - .8, 2.0, dict(d=17.4, az=-3, y=1.2)), (81.6, 2.4, dict(d=18.8, az=4)), seed=21, ap=.24, add=dict(y=17*A5.inn(t), x=17*A6.out(t))))
    wall(S, "dim", -16, 18, 18); glow(S, 0, 3, -15, 34, .15, "gglow"); floor(S, "desk", FY, z=-2, w=60, d=34, shade=.7); pool(S, 0, FY + .03, 0, 20, 14, .16)
    lab(S, "1964", -3.75, 7.6, -3.4, 3.2, t, W(22, "1964") - .25, c=CREAM, h=1.2); hero(S, "6 IN 10", 0, 5.35, -3.4, 9.6, t, tsix - .15, c=CREAM); lab(S, "MORE THAN", 1.55, 7.6, -3.4, 5.6, t, W(22, "more") - .2, c=CREAM, h=1.25)
    for y in (-2.75, -7.05): S.quad(tex("blob"), 0, y - .8, -1.6, w=13, h=2.4, op=.5); S.quad(tex("plank"), 0, y - .2, 0, w=11.6, h=.5, shade=.92)
    for i in range(10):
        r = i // 5; c = i % 5; u = SNAP((t - 77.0 - i*.09)/.9); x = (c - 2)*2.08; y = (-2.55, -6.85)[r]; k = [7, 5, 2, 9, 1, 4, 0, 3, 6, 8].index(i); g = ez(t, tsix - .1 + k*.10, .45) if k < 6 else 0; tint = mix(hexc("#d8cfba"), SAVER, g); hp = pulse(t, tsix - .1 + k*.10, .22, .4) if k < 6 else 0
        person(S, "abcdeabecd"[i], x, y, .1, 3.75, tint, flip=(i % 3 == 1), lift=9*(1 - u) + .3*hp, sh=.35*u)
        if g: a = SNAP((t - tsix + .05 - k*.10)/.5); stamp(S, x, y + 2.05, .3, .72*a, -8 + 5*(i % 4), sh=(.05, -.06, 6, .4))
    lab(S, "AMERICAN CONSUMERS", 0, 3.35, -3.2, 9.0, t, W(22, "american") - .15, c=CREAM, h=.98); lab(S, "SAVED THEM", 0, 2.35, -3.2, 9.0, t, W(22, "american") + .15, c=CREAM, h=.98)

def s7(S, t):                                                                         # the receipt with no line for stamps
    TY = -9.2; w = 6.2; h = w*1955/900; ch = W(23, "charged"); fl = ez(t, W(24, "somebody") - .55, 1.25); up = add_(t, -h - 1, (83.5, 2.2, h*.62), (85.3, 1.2, h*.38 + 1.2)); Y = -6.0 + up + h
    S.camera(rig(t, dict(x=0, y=.4, d=17.2, az=-7, el=3), (83.6, 2.3, dict(d=16.4, az=4)), (W(23, "single") - 1.0, 1.7, dict(y=-2.9, d=10.0, az=-3, ro=1)), (L(24) - .3, 1.5, dict(y=.6, d=16.6, az=4, ro=0)), seed=23, ap=.30, add=dict(x=17*A6.inn(t), y=-17*OUT.out(t))))
    wall(S, "kraft", -10, 17, 18); S.quad(tex("winlight"), 1.5, 2 - .1*(t - 84), -9.8, w=20, op=.18, blend=1); [stand(S, n, x, -8.6, -5, hh, sh=.3, blur=5, shade=.85) for n, x, hh in (("cereal", -5.4, 5.4), ("can1", 5.8, 3.8), ("milk", 3.9, 5.0))]
    k = math.cos(math.radians(180*fl)); n = "receipt" if k > 0 else "receipt_back"; S.quad(tex(n), 0, Y - h/2, 0, w=w, r=(0, 180*fl if k > 0 else 180*fl - 180, -1.5 + drift(t, 4, .8)), shadow=(.35, -.4, 30, .4, -.6), shade=1 - .3*math.sin(math.pi*fl))
    ey = Y - h*(380 + 13*98 + 225)/2350; e = ez(t, W(23, "single") - .45, .8)*(1 - ez(t, L(24) - .4, .4))
    if e: S.quad(tex("bar"), 0, ey, .03, w=w*.94, h=.78, tint=RED, op=.26*e, sx=e, anchor=(.5, .5)); 
    if fl > .5: voice(S, "somebody paid", 0, Y - h*.42, .25, 5.2, t, W(24, "somebody") + .15, c=RED)
    S.quad(tex("till"), 0, TY - 1.6, 2.4, w=11.5, anchor=(.5, .82), op=1, shadow=(.2, .3, 30, .4, -1)); [coin(S, v, x, -7.6, 5, 2.4, rz=10*x, blur=3) for v, x in ((50, -4.6), (10, 4.9))]

SCENES = [(37.88, s1), (43.92, s2), (58.45, s3), (67.42, s4), (72.55, s5), (77.82, s6), (84.15, s7)]
