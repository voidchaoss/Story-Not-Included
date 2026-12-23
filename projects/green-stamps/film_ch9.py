"""Chapter 9, The price. The coffeepot alone; the three who paid; and then every other shelf, with a sliver of green on every tag."""
from cast import *
from film_ch8 import OUT as A0
C = (527.05, 533.75); T_ = [Through(c, 1.5) for c in C]; MAN = CREAM; SHD = (.05, -.07, 18, .6)

def s1(S, t):                                                                         # who paid: the store, then the store across the street
    q1 = L(128) - .5; st = L(129) - .55; ac = L(130) - .45; ls = W(130, "lost") - .4; FY = -5.6; lx, rx, Z = -6.2, 6.2, -15.
    cam = rig(t, dict(x=0, y=1.0, d=13.0, az=-9, el=2), (516.2, 2.8, dict(d=18.4, az=3, y=1.0)), (st, 2.0, dict(x=-4.0, z=-4, d=20.5, az=-5, y=1.6)), (ac, 2.1, dict(x=4.0, az=5)), (ls + .5, 1.8, dict(d=19.4)), seed=141, ap=.34, add=dict(y=-17*A0.inn(t), x=17*T_[0].out(t))); f = ez(t, st + .1, 1.6); cam.focus = mix(0, Z, f); S.camera(cam)
    S.quad(tex("night"), 0, 4, -40, w=160, h=110, dof=False); floor(S, "desk", FY, z=-14, w=150, d=70, shade=.5, haze=.3); a = ez(t, st + .2, 1.1); b = ez(t, st + .4, 1.2); off = ez(t, ls + .1, 1.6)
    for x, n, u, o in ((lx, "store_b", a, 0), (rx, "store_a", b, off)): S.quad(tex(n + "_off"), x, FY, Z, h=9.4, anchor=(.5, 1), shade=.75); S.quad(tex(n + "_on"), x, FY, Z + .02, h=9.4, anchor=(.5, 1), op=u*(1 - o)); glow(S, x, FY + 3, Z + 1, 15, .20*u*(1 - o))
    for i in range(6): s = 1 if i % 2 else -1; q = ez(t, ls - .1 + i*.13, 2.2, e=SOFT); person(S, "ecgdce"[i], rx + (i - 2.5)*1.25 - 13*q, FY + .08*abs(math.sin(t*6 + i))*(0 < q < 1), Z + 3 + (i % 2)*1.2, 4.6, INK, op=b*(1 - ez(q, .8, .2)), sh=.4, flip=q > .02)
    p = ez(t, W(129, "paid") - .5, 1.0); drape_y = FY + 11.2; S.quad(tex("bill"), lx + .2, FY + 5.0 + 9*(1 - p), Z + 1.6, h=6.6, r=(0, 0, -4 + swing(t, W(129, "paid") + .1, 6, 1.4, 1.2)), op=min(1, 3*p), shadow=(.2, -.3, 22, .5)) if p > 0 else None
    pool(S, 0, FY + .04, 0, 13, 9, .34*(1 - .6*f)); glow(S, -.3, .6, -3, 17, .15*(1 - .5*f)); stand(S, "pot", 0, FY, 0, 8.4, sh=.7, shade=1 - .45*f)
    hero(S, "WHO PAID?", 0, 7.4, 0, 8.6, t, W(128, "paid") - .4, st, c=CREAM, shadow=SHD); lab(S, "THE STORE PAID FIRST", -4.0, 9.0, -4, 9.6, t, W(129, "store") - .4, ac, c=CREAM, h=1.3, shadow=SHD); lab(S, "THE STORE ACROSS THE STREET", 4.0, 9.0, -4, 10.2, t, W(130, "store") - .4, c=CREAM, h=1.3, shadow=SHD); lab(S, "LOST CUSTOMERS", 4.0, 7.6, -4, 7.4, t, ls + .1, c=MAN, h=1.3, shadow=SHD)

def s2(S, t):                                                                         # a few cents at a time
    fc = W(131, "few") - .5; gi = W(131, "for") - .4; nv = W(131, "never") - .5; FY = -6.2; w_ = ez(t, nv, 2.6, e=SOFT); r_ = ez(t, gi, 1.2)
    S.camera(rig(t, dict(x=-1.6, y=1.0, d=15.4, az=8, el=2), (526.5, 2.6, dict(x=-.8, d=18.4, az=-4, y=.6)), (gi - .1, 2.1, dict(x=1.0, d=18.8, az=4)), (nv + .6, 1.9, dict(x=.8, d=17.8, az=1)), seed=143, ap=.28, add=dict(x=17*T_[0].inn(t) + 16*T_[1].out(t))))
    S.quad(tex("night"), 0, 4, -30, w=130, h=90, dof=False); floor(S, "desk", FY, z=-10, w=130, d=60, shade=.5, haze=.3); glow(S, -3, 2, -8, 20, .16*(1 - w_), "gglow"); pool(S, 2.8, FY + .04, 0, 12, 8, .32*r_); glow(S, 2.8, 0, -3, 15, .17*r_)
    stand(S, "pot", 2.9, FY, -.6, 6.8, sh=.6*r_, op=r_)
    person(S, "c", -2.5 - 7.0*w_, FY + .07*abs(math.sin(t*5.5))*(0 < w_ < 1), 0, 10.4, MAN, ry=180*ez(t, nv - .3, .9, e=SOFT), sh=.55)
    for i in range(22):                                                              # cents fall from her hand, a few at a time
        q = (t - fc - i*.17)/1.05; x = -1.1 + rng(i, -.3, .9); land = FY + .16
        if q > 0: e = min(1, q); y = mix(1.4, land, e*e); lay = min(1, max(0, (q - 1)*5)); coin(S, 1, x + .9*e*rng(i, .2, 1.6, 2), y + .35*math.sin(math.pi*min(1, max(0, (q - 1)*3))), .8 + rng(i, -.4, 1.6, 3), .82, 360*e*rng(i, .5, 1.5, 4), rx=-76*max(lay, e*.4), op=min(1, q*8), sh=(.05, -.05, 8, .4))
    lab(S, "THE SHOPPER BEHIND YOU", -.6, 7.8, 0, 8.6, t, W(131, "shopper") - .4, gi + .3, c=CREAM, h=1.3, shadow=SHD); voice(S, "a few cents at a time", -.6, 6.1, 0, 7.8, t, fc, gi + .4, c=MAN, shadow=SHD); lab(S, "A GIFT SHE NEVER TOOK HOME", .4, 6.2, 0, 9.0, t, W(131, "gift") - .15, c=MAN, h=1.05, shadow=SHD)

GOODS = ("cereal", "milk", "can1", "bread", "can2", "soap", "olives", "can3", "glass"); GH = dict(cereal=3.1, milk=2.9, can1=2.1, can2=2.1, can3=2.1, bread=1.45, soap=1.9, olives=2.3, glass=2.0)
def s3(S, t):                                                                         # the pot has no price; everything else has
    nt = W(132, "never") - .4; pt = W(132, "price") - .4; out = L(133) - 1.15; ev = W(133, "everything") - .55; fd = 1 - ez(t, 545.9, 1.8, e=SOFT); GX, GY = 4.25, 4.9
    S.camera(rig(t, dict(x=0, y=.4, d=11.5, az=8, el=2), (533.1, 2.5, dict(d=13.8, az=-4)), (pt - .4, 1.7, dict(d=10.6, y=-1.3, az=2)), (out, 4.2, dict(d=31, y=.2, az=0, el=0)), (541.0, 5.8, dict(d=36, az=0), SOFT), seed=145, amp=.07, ap=.16, add=dict(x=16*T_[1].inn(t))))
    S.quad(tex("night"), 0, 0, -3.2, w=110, h=110, dof=False); far = ez(t, out, 2.6); dm = 1 - .52*ez(t, 541.2, 3.0, e=SOFT); g0 = .10 + .0*far; glow(S, 0, .3, -3.0, 13 + 6*far, .24, "glow")
    lit = ez(t, out + .2, 2.4)
    for r in range(6, -7, -1):
        y = r*GY - 2.35; S.quad(tex("blob"), 0, y - .9, -2.6, w=50, h=2.2, op=.5); S.quad(tex("plank"), -14.0, y - .3, -.3, w=28.05, h=.55, shade=(.30 + .34*lit)*dm); S.quad(tex("plank"), 14.0, y - .3, -.3, w=28.05, h=.55, shade=(.30 + .34*lit)*dm, flip=True)
        for c in range(-5, 6):
            if r == 0 and c == 0: continue
            x = c*GX; k = abs(c*5 + r*3 + (r*r) % 4) % 9; n = GOODS[k]; hh = GH[n]; dd = math.hypot(c, r); sh = (.24 + .66*ez(t, out + .15 + .12*dd, 1.6))*dm
            S.quad(tex(n), x, y, -.6, h=hh, anchor=(.5, 1), shade=sh, shadow=(.12, -.10, 12, .45))
            j = (c*3 + r*5) % 8; S.quad(tex(f"shelf{j}"), x, y - .62, .1, w=1.9, shade=sh*1.02, shadow=(.05, -.07, 8, .4)); tt = ev + .10*dd; g = ez(t, tt, .7); hp = pulse(t, tt, .3, .7)
            if g > .01: S.quad(tex("bar"), x + .95 - .17, y - .62, .13, w=.34, h=1.10*g, tint=mix(RED, REDL, .45 + .5*hp)); glow(S, x + .78, y - .62, .2, 3.0, .42*hp + .20*g, "gglow")
    S.quad(tex("blob"), .2, -2.33, .1, w=4.4, h=1.6, r=(-90, 0, 0), op=.6); S.quad(tex("pot"), 0, -2.35, 0, h=3.45, anchor=(.5, 1), shadow=(.15, -.12, 14, .5))
    e = ez(t, pt, .8)*(1 - ez(t, out + .5, .8)); S.quad(tex("dash"), 0, -2.97, .12, w=1.95, h=1.12, tint=MAN, op=e) if e > .01 else None; lab(S, "NO PRICE TAG", 0, -4.15, .2, 4.4, t, nt + .1, out + .3, c=CREAM, h=.85, shadow=SHD)
    if fd < 1: S.fx = dict(exposure=1.14*max(fd, 0)**1.4 + .0001)

SCENES = [(516.85, s1)] + list(zip(C, (s2, s3)))
