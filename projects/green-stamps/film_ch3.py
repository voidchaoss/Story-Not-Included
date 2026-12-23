"""Chapter 3, 111.4 to 173.6 s: what the Department of Agriculture found, and the first three answers."""
from common import *
C = [120.9, 131.9, 141.2, 149.6, 163.0]
T1, T2, T3, T5 = Through(C[0], 1.3), Through(C[1], 1.3), Through(C[2], 1.3), Through(C[4], 1.4)
def build():
    label("n_dept", "Department of Agriculture", seed=41); [label(f"n_c{k}", f"City {k + 1}", seed=50 + k) for k in range(21)]; label("n_with", "with stamps", stock="red", seed=72); label("n_wo", "without", seed=73); label("n_120", "on $120 of shopping", seed=74)
    label("n_cheap", "cheaper to serve", stock="red", seed=75); label("n_more", "rose more than stamps cost", stock="red", seed=76); label("n_fell", "fell, next to rivals", seed=77); label("n_got", "savers got back", seed=78); label("n_took", "higher prices took", seed=79)

def s13(S, t):
    """The yellow report opens like an eye. Then twenty-one cities, before the stamps and after."""
    u = ez(t, 111.4, 1.1, e=HERO); a = ez(t, 113.9, 1.9); b = ez(t, 115.45, 1.5); sx, sy, _ = on("doc_cover", 0, -.2, 10.9, 1.5, .24, .49)
    S.camera(Cam(mix(mix(0, sx, a), 0, b) + drift(t, 1, .12) + 14 * T1.out(t), mix(mix(.2 * u, sy, a), -21, b) + drift(t, 2, .1), mix(zoom(14.5, 17.2, ez(t, 111.4, 2.4)), 9.4, a) + 8.6 * b - .5 * ez(t, 118, 2.5, e=GLIDE), 0, 0, Track((111.4, -5), (113.8, 1.5), (115.4, 3), (116.9, 0))(t), focus=0, ap=.3))
    S.quad(tex("green"), 5, -10, -8, w=60, h=70); S.quad(tex("bg_busy_f"), 0, -20, -7.6, w=50, blur=8, tint=(.17, .26, .20)); glow(S, 0, 0, -6, 24, "#cfe0b8", .25); glow(S, 0, -21, -6, 22, "#cfe0b8", .16)
    S.quad(tex("doc_p20"), -4.8, 5.8, -2.2, w=9, r=(0, 0, 13), tint=(.5, .55, .5), blur=3, shadow=SHS); S.quad(tex("doc_p27"), 5.2, -7, -2.2, w=9, r=(0, 0, -12), tint=(.5, .55, .5), blur=3, shadow=SHS)
    S.quad(tex("doc_cover"), 0, -.2, 0, w=10.9, r=(0, 0, 1.5), shadow=SH); tag(S, t, "n_dept", .2, -4.4, 1.0, 8.6, wt(31, "department") - .4, rz=-2, out=114.6)
    if t > 115.4:
        line(S, t, "food prices", "info", 6.6, 0, -15.4, -.4, wt(32, "food") - .1, out=118.35); roll(S, t, "21", "hero", 6.6, 0, -23.6, -.6, wt(32, "twenty-one") - .95, .75, key=True, out=118.5, height=9); line(S, t, "cities", "info", 4.4, 0, -25.4, .2, wt(32, "cities") - .65, out=118.5)
        line(S, t, "before", "hero", 6.6, 0, -15.8, -.4, 118.55, out=119.35, height=2.4); line(S, t, "after", "hero", 6.6, 0, -15.8, -.4, wt(32, "after") - .05, key=True, height=2.4)
        for k in range(21):
            i, j = k % 3, k // 3; r = ez(t, 118.3 + .022 * k, .75, e=SNAP); X, Y = (i - 1) * 3.45, -17.35 - j * 1.42
            if r <= 0: continue
            S.quad(tex(f"n_c{k}"), X * r, mix(-22, Y, r), .1 + (1 - r) * 3, w=3.2, r=(0, 0, (k * 37 % 7 - 3) * .7 + (1 - r) * 40), op=clamp(r * 3), shadow=SHS)
            v = ez(t, 119.55 + .03 * k, .6, e=SNAP); S.quad(tex("stamp"), X + 1.15, Y + .18 + (1 - v) * 1.2, .3 + (1 - v) * 3, w=1.35, r=(0, 0, (k * 53 % 11 - 5) * 2 + (1 - v) * 50), op=clamp(v * 3), shadow=SHS) if v > 0 else None
    dust(S, t, -8, 10, -30, 8, n=40, seed=12); C_ = S.c; iris(S, C_.x, C_.y, C_.z, zoom(.02, 15, u)) if u < .995 else None

A1 = curve([(-7, -4.0, 0), (-4.4, -3.3, 0), (-1.4, -2.2, 0), (1.6, -1.6, 0), (4.6, -.6, 0)], 140); A2 = curve([(-7, -4.0, .3), (-4.4, -3.1, .3), (-1.4, -1.2, .3), (1.6, .2, .3), (4.6, 2.0, .3)], 140); P19 = (17.0, .6, 10.8, 1.2)
def s14(S, t):
    """Two prices climb, one a little faster. Then the number itself, in the report, and what it means for one book."""
    g = mix(.17, 1, ez(t, 122.0, 3.6, e=GLIDE)); a = ez(t, 125.9, 1.4); a2 = ez(t, 126.9, 1.2); b = ez(t, 128.8, 1.4); px, py, _ = on("doc_p19", *P19, .79, .84)
    x = 14 * T1.inn(t) + ez(t, 122.0, 3.6, -1.6, 0, GLIDE) + 17 * a + 15.5 * b
    S.camera(Cam(x + 1.4 * a2 * (1 - b) + drift(t, 3, .12) + 14 * T2.out(t), mix(0, py + 2.2, a2) * (1 - b) + drift(t, 4, .1), 18 - 1.6 * ez(t, 122.0, 1.6) + 1.6 * ez(t, 124.6, 1.4) - 4.6 * a2 + 4.6 * b, 0, 0, Track((120.9, 2), (122.4, -2.5), (125.4, 0), (127, 0), (129, 2), (130.2, 0))(t), focus=0, ap=.32))
    S.quad(tex("green"), 16, 0, -9, w=90, h=50); S.quad(tex("bg_cans"), 8, 1, -8.6, w=48, blur=9, tint=(.15, .23, .18)); S.quad(tex("bg_frozen_f"), 35, 0, -8.5, w=52, blur=8, tint=(.17, .26, .20)); glow(S, 0, 0, -6, 22, "#cfe0b8", .14); glow(S, 32.5, 0, -6, 20, "#cfe0b8", .16)
    line(S, t, "food prices", "info", 6.4, -1.6, 6.3, -.8, wt(33, "stores") - .4, out=126.2)
    for k in range(5): S.quad(S.white, 0, -4.4 + 2.2 * k, -1.2, w=11.5, h=.035, tint=hexc(CREAM), op=.16)
    S.ribbon(tex("cord"), A1, .30, b=max(.001, g), shadow=(.12, -.2, 10, .5)); S.ribbon(tex("strip"), A2, 1.35, b=max(.001, g), shadow=(.18, -.26, 14, .5))
    p2, p1 = A2[int(g * 139)], A1[int(g * 139)]; tag(S, t, "n_with", max(-2.3, p2[0] - 2.6), p2[1] + 1.5, 1.0, 5.2, wt(33, "stamps") - .45, rz=-3); tag(S, t, "n_wo", min(2.6, p1[0] - 1.4), p1[1] - 1.7, 1.0, 4.4, wt(33, "stores", 1) - .3, rz=2)
    if t > 125.4:
        S.quad(tex("doc_p19"), P19[0], P19[1], 0, w=P19[2], r=(0, 0, P19[3]), shadow=SH); ring(S, t, px, py, .06, 1.9, .85, 127.0)
        u = ez(t, 126.75, .8); S.quad(S.white, px, py + 5.0, .3, w=26, h=4.6 * u, tint=hexc(DEEP), op=.93 * (1 - ez(t, 128.75, .55, e=SOFT))) if u > 0 else None; roll(S, t, "+0.6%", "hero", 6.1, px - 1.65, py + 3.8, .7, wt(34, "six") - .1, .8, key=True, height=3.4)
    if t > 128.5:
        r = ez(t, 128.9, 1.2); book(S, t, 32.5, -2.7 - (1 - r) * 4, 0, 4.6, rz=4 - (1 - r) * 10, n=6); tag(S, t, "n_120", 32.5, -5.5, 1.0, 8.0, wt(35, "book") - .2, rz=-2)
        line(S, t, "about", "voice", 3.6, 30.0, 6.0, .3, wt(35, "about") - .3, height=1.5); line(S, t, "70¢", "hero", 8.2, 32.5, .85, -.8, wt(35, "seventy") - .45, key=True)
    dust(S, t, -8, 40, n=44, seed=13)

def s15(S, t):
    """The answer so far, line by line on a receipt."""
    a = ez(t, 134.1, 1.5); S.camera(Cam(14 * T2.inn(t) + 1.0 * a + drift(t, 5, .12), drift(t, 6, .1) - 10 * T3.out(t) + .2 * a, 18 - 1.0 * ez(t, 132.6, 1.4) + 1.0 * a - 1.2 * ez(t, 136.6, 4.0, e=GLIDE), 0, 0, Track((131.9, -2), (133.6, 1), (134.2, 1), (135.6, -1), (139, -1), (140.8, .5))(t), focus=0, ap=.34))
    S.quad(tex("green"), 0, -4, -9, w=60, h=60); S.quad(tex("bg_busy_f"), 1, 0, -8.6, w=54, blur=6, tint=(.20, .29, .23)); glow(S, 0, 2, -7, 22, "#cfe0b8", .14)
    line(S, t, "you", "hero", 10.0, 0, .4, -2.6, wt(36, "you") - .5, key=True, height=7.2, out=134.25)
    r = ez(t, 134.2, 1.4); RX, RY = 1.55, 1.1 - (1 - r) * 19; S.quad(tex("receipt"), RX, RY, -.8, w=8.0, r=(0, 0, 1.6 - (1 - r) * 8), shadow=SH) if r > 0 else None
    if t > 134:
        o = lambda y: RY + y
        line(S, t, "who paid?", "info", 5.0, RX - .1, o(4.7), -.7, 134.75, on="light"); [S.quad(S.white, RX, o(yy), -.75, w=6.6, h=.05, tint=hexc(INK), op=.5 * ez(t, 135.0 + .1 * k, .5, e=SOFT)) for k, yy in enumerate((4.1, 1.35, -1.4, -4.3))]
        line(S, t, "you", "hero", 2.9, RX - 1.8, o(1.95), -.7, 134.95, on="light", height=1.95); line(S, t, "a part", "voice", 2.4, RX + 2.0, o(2.2), -.6, wt(37, "part") - .4, on="light", key=True)
        line(S, t, "the store", "hero", 5.2, RX - .65, o(-.8), -.7, wt(38, "store's") - .45, on="light", height=1.95)
        line(S, t, "down the street", "hero", 6.6, RX, o(-3.6), -.7, wt(39, "down") - 1.0, on="light", height=1.95)
        for yy, t0, w in ((-1.15, wt(38, "store's") + .15, 5.0), (-3.95, wt(39, "down") - .3, 6.4), (1.6, 135.35, 2.8)): mark(S, t, (RX - .65 - w / 2 if yy > -3 and w > 3 else RX - 1.8 - w / 2 if w < 3 else RX - w / 2, o(yy), -.6), (RX - .65 + w / 2 if yy > -3 and w > 3 else RX - 1.8 + w / 2 if w < 3 else RX + w / 2, o(yy) + .05, -.6), t0, .5, .10)
    S.quad(tex("shopper"), -.4 - 3.3 * a, -4.6 - .8 * a, 1.0 + 1.0 * a, w=7.0, r=(0, 0, drift(t, 3, .6)), shadow=SH, blur=1.5 * a); dust(S, t, -8, 8, -14, 8, n=26, seed=14)

def s16(S, t):
    """The crowd arrives. Then the store it came from."""
    a = ez(t, 146.85, 1.6); c = ez(t, 142.0, 2.6, e=GLIDE); y = -10 * T3.inn(t)
    S.camera(Cam(24 * a + drift(t, 7, .13), y + drift(t, 8, .1), 16.4 + 1.6 * c - .9 * ez(t, 144.8, 1.8, e=GLIDE) + .6 * a - .7 * ez(t, 148.0, 1.9, e=GLIDE), 0, 0, Track((141.2, -1), (142.8, 1), (146.8, 0), (147.7, -3), (148.7, 0))(t), focus=0, ap=.3))
    S.quad(tex("green"), 10, 0, -9, w=80, h=60); S.quad(tex("bg_busy_f"), 1, 1.5, -6, w=54, blur=1.2, tint=(.40, .49, .43)); S.quad(tex("bg_aisle_f"), 26, 0, -5.8, w=39, blur=1.6, tint=(.50, .58, .53)) if t > 146 else None
    line(S, t, "crowd", "hero", 9.9, 0, 1.7, -3.2, wt(40, "crowd") - .5, key=True)
    s0 = ez(t, 141.3, .9); S.quad(tex("stamp"), 0, 6.55 + (1 - s0) * 3, -1.0, w=4.2, r=(0, 0, -5 + drift(t, 2, 2)), shadow=SHS)
    for k, (n, x, yy, z, w, t0, d) in enumerate([("clerk", 5.4, -2.6, -3.4, 5.2, 143.4, 1), ("cust_left", -5.0, -2.8, -3.0, 4.9, 143.0, -1), ("polka", -2.6, -3.0, -1.6, 4.0, 142.0, -1), ("coat", 3.4, -3.4, -1.2, 5.4, 142.25, 1), ("shopper", -3.6, -4.6, .9, 6.2, 143.5, -1), ("blond", 2.2, -5.0, 1.0, 8.6, 142.6, 1)]):
        u = ez(t, t0 - .3, 1.5); bob = math.sin((t - t0) * 6.5) * .10 * (1 - u); S.quad(tex(n), x + d * (1 - u) * 11, yy + bob, z, w=w, r=(0, 0, drift(t, k, .6)), shadow=SH, tint=(.7, .76, .72) if z < -2 else (1, 1, 1)) if u > 0 else None
    tag(S, t, "n_cheap", .2, -5.3, 3.0, 6.4, wt(40, "cheaper") - .35, rz=-2)
    if t > 146:
        line(S, t, "from other stores", "voice", 9.6, 24, 3.7, -.4, wt(41, "other") - .95); w = ez(t, 147.2, 4.2, e=GLIDE); S.quad(tex("coat"), 26.6 - 9.6 * w, -3.0, -1.6, w=5.0, r=(0, 0, math.sin(t * 5) * .8), flip=True, tint=(.75, .8, .77), shadow=SH, op=1)
    b = ez(t, 148.55, 2.1, e=GLIDE); S.quad(tex("blond"), 24 + 15 - 30 * b, -2.8, 8.5, w=15, blur=13, tint=(.34, .38, .36)) if b > 0 else None; dust(S, t, -8, 32, n=36, seed=15)

ORDER = [k * 8 % 21 for k in range(21)]                                                                  # which tag plays which part, so that no real city can be read out of it
def s17(S, t):
    """Twenty-one tags on their lines: two go up, eight go down, the rest stay. And other studies saw nothing at all."""
    b = ez(t, 147.5 + 1.05, 2.1, e=GLIDE); a = ez(t, 159.7, 1.5); up = ez(t, 153.1, 1.4); dn = ez(t, wt(44, "eight") - .1, 1.4)
    S.camera(Cam(drift(t, 1, .12) + ez(t, 149.6, 1.6, 1.6, 0), drift(t, 2, .1) + 1.0 * up * (1 - dn) - .7 * dn * (1 - a) - 14 * T5.out(t), 18 + 1.0 * ez(t, 149.6, 2, 1, 0) - 1.6 * ez(t, 161.0, 1.5), 0, 0, Track((149.6, 2), (151.4, 0), (153, 0), (154.6, -1.5), (157, -1.5), (158.6, 1.5), (159.7, 1.5), (161.2, 0))(t), focus=mix(0, .8, a), ap=.32))
    S.quad(tex("green"), 0, 0, -9, w=50, h=60); S.quad(tex("bg_checkout74"), 0, 0, -8.6, w=50, blur=9, tint=(.15, .23, .18)); glow(S, 0, 0, -6, 22, "#cfe0b8", .16)
    line(S, t, "not the same", "voice", 8.6, 0, 6.6, .2, wt(42, "not") - .35, out=152.4); line(S, t, "everywhere", "info", 6.4, 0, 5.2, .2, wt(42, "everywhere") - .35, out=152.4)
    for k in range(4): yy = 2.55 - 1.65 * k; S.ribbon(tex("cord"), sag((-9, yy + .5, -.1), (9, yy + .5, -.1), .35), .06)
    for n, k in enumerate(ORDER):
        i, j = n % 5, n // 5; X, Y = (i - 2) * 2.02 if j < 4 else 0, 2.3 - 1.65 * j; r = ez(t, 149.2 + .02 * n, .9)
        if n in (6, 8): u = up; q = 0 if n == 6 else 1; X, Y = mix(X, -.2 + 3.2 * q, u), mix(Y, 5.2, u); w = mix(1.93, 3.0, u)
        elif n in (0, 4, 10, 12, 14, 16, 18, 20): u = dn; q = (0, 4, 10, 12, 14, 16, 18, 20).index(n); X, Y = mix(X, (-1.0 + 2.05 * (q % 3)) if q < 6 else (-1.0 + 2.05 * (q - 6)), u), mix(Y, -3.75 - 1.05 * (q // 3), u); w = 1.93
        else: q = (1, 2, 3, 5, 7, 9, 11, 13, 15, 17, 19).index(n); u = dn; X, Y = mix(X, (q % 5 - 2) * 2.02 if q < 10 else 0, u), mix(Y, 2.2 - 1.55 * (q // 5), u); w = 1.93
        S.quad(tex(f"n_c{k}"), X, Y - (1 - r) * 3, .1 + .4 * u * (n in (6, 8)), w=w, r=(0, 0, (k * 37 % 7 - 3) * .8 + drift(t, n, .8)), op=r, shadow=SHS, tint=(1, 1, 1) if n in (6, 8) else mix((1, 1, 1), (.62, .66, .63), up * (1 - dn)) if u == dn and n not in (0, 4, 10, 12, 14, 16, 18, 20) else (1, 1, 1))
    line(S, t, "2", "hero", 1.9, -3.7, 4.1, .4, wt(43, "two") - .1 + .8, key=True, out=159.9, height=4.2); tag(S, t, "n_more", 0, 3.45, 1.2, 8.8, wt(43, "more") - .4, rz=-1.5, out=156.9)
    line(S, t, "8", "hero", 2.1, -3.8, -6.2, .4, wt(44, "eight") + .1, out=159.9, height=4.2); tag(S, t, "n_fell", .9, -7.0, 1.2, 6.8, wt(44, "fell") - .2, rz=1.5, out=159.9)
    if a > 0:
        dim(S, .55 * a, z=.7); S.quad(tex("doc_p20"), .1, 1.4 - (1 - a) * 21, .8, w=10.3, r=(0, 0, -1.5 + (1 - a) * 8), shadow=SH); D = ("doc_p20", .1, 1.4, 10.3, -1.5)
        for y0, y1, x0, x1, t0 in ((.752, .748, .13, .97, 160.6), (.8045, .799, .07, .94, 161.15)): p, q = on(*D, x0, y0), on(*D, x1, y1); mark(S, t, (p[0], p[1], .86), (q[0], q[1], .86), t0, .6, .055)
        v = ez(t, 161.0, .7); S.quad(S.white, 0, 2.7, .95, w=26, h=5.0 * v, tint=hexc(DEEP), op=.94) if v > 0 else None; line(S, t, "no rise", "hero", 8.6, 0, 1.25, 1.2, wt(45, "no") - .1, key=True, height=3.5)
    c = ez(t, 148.55, 2.1, e=GLIDE); S.quad(tex("blond"), 15 - 30 * c, -2.8, 8.5, w=15, blur=13, tint=(.34, .38, .36)) if c < 1 else None; dust(S, t, -8, 8, -16, 8, n=30, seed=16)

SM = (17, .8, 10.6, -1.2)
def s18(S, t):
    """At the counter where the books are cashed in. Whoever filled them came out ahead."""
    a = ez(t, 168.3, 1.6); b = ez(t, 169.9, 1.3); c = ez(t, 170.6, .9); px, py, _ = on("doc_summary", *SM, .5, .81); lo = TB[173.6].out(t) / TB[173.6].k
    S.camera(Cam(17 * a + drift(t, 3, .12), -14 * T5.inn(t) + mix(0, py + 1.9, b) + drift(t, 4, .1), 18.4 - 2.2 * ez(t, 164.6, 3.6, e=GLIDE) + 1.6 * a - 1.8 * b - 1.0 * lo, 0, 0, Track((163, -2), (164.6, 1), (167.4, 0), (168.3, 0), (169.2, 2.5), (170.2, 0))(t), focus=0, ap=.34))
    S.quad(tex("green"), 8, 0, -9, w=80, h=60); S.quad(tex("bg_gifts_f"), 5.6, -3, -8.6, w=30, blur=4, tint=(.28, .37, .31)); S.quad(tex("bg_frozen_f"), 27, -1, -8.7, w=52, blur=9, tint=(.15, .23, .18)); glow(S, 0, 2, -6, 20, "#cfe0b8", .18)
    line(S, t, "you came out", "voice", 7.4, 0, 6.3, -.9, wt(47, "you", 1) - .35); line(S, t, "ahead", "hero", 9.4, 0, 2.6, -2.8, wt(47, "ahead") - .55, key=True, height=5)
    S.quad(tex("clerk"), .1, -2.5 + ez(t, 163.0, 1.6, -1.4, 0), 0, w=7.6, r=(0, 0, drift(t, 5, .7)), shadow=SH)
    for k in range(4): u = ez(t, wt(47, "filled") - .25 + .22 * k, .8); S.quad(tex("page_full"), -3.9 + .32 * k, -5.6 + .42 * k + (1 - u) * -6, 1.4 + .15 * k, w=3.4, r=(-20, 0, 9 - 3 * k + (1 - u) * -30), shadow=SHS) if u > 0 else None
    if t > 168:
        S.quad(tex("doc_summary"), SM[0], SM[1], 0, w=SM[2], r=(0, 0, SM[3]), shadow=SH); D = ("doc_summary", *SM)
        for y0, x0, x1, t0 in ((.810, .32, .92, 169.7), (.827, .08, .92, 170.2)): p, q = on(*D, x0, y0), on(*D, x1, y0); mark(S, t, (p[0], p[1], .06), (q[0], q[1], .06), t0, .6, .055)
        yy = py + 4.3; S.quad(S.white, 17, yy + .4, .4, w=26, h=7.4 * c, tint=hexc(DEEP), op=.94) if c > 0 else None
        tag(S, t, "n_got", 15.0, yy + 2.65, .9, 4.5, wt(48, "savers") - .3, rz=-2); line(S, t, "$3", "hero", 3.6, 14.85, yy - 2.0, .8, wt(48, "got") - .2, key=True, height=4.4)
        tag(S, t, "n_took", 18.95, yy + 1.0, .9, 4.3, wt(48, "higher") - .3, rz=2); line(S, t, "70¢", "hero", 2.1, 18.95, yy - 1.9, .8, wt(48, "prices") - .2)
    dust(S, t, -8, 26, n=36, seed=17)

def scene(S, t):
    (s13 if t < C[0] else s14 if t < C[1] else s15 if t < C[2] else s16 if t < C[3] else s17 if t < C[4] else s18)(S, t)
    if t > 172.9: S.fx["exposure"] = 1 - ez(t, 172.9, .75, 0, .97, SOFT)
