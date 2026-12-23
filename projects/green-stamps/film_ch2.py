"""Chapter 2, 60.7 to 111.4 s: backwards along the stamps, to the grocer who bought them."""
from common import *
C = [70.5, 76.5, 86.8, 94.8]
T1, T2, T3, T4 = Through(C[0], 1.2), Through(C[1], 1.3), Through(C[2], 1.3), Through(C[3], 1.4)
def build():
    label("m_grocer", "the grocer paid", seed=21); label("m_book", "for one full book", seed=22); label("m_265", "$2.65", role="hero", seed=23); label("m_3", "$3", stock="red", role="hero", seed=24); label("m_whole", "wholesale", stock="ink", seed=25); label("m_shop", "shop price", stock="red", seed=26)
    label("m_front", "up front", stock="red", seed=27); label("m_cov", "stamp company: covered", seed=28); label("m_bill", "the bill", stock="red", role="hero", seed=29); label("m_five", "5 big chains", seed=30); label("m_profit", "profit", seed=31); label("m_stamps", "stamps", stock="red", seed=32); label("m_ship", "S&H shipping room, 1945", seed=33)

PATH = curve([(11, -5, 3), (5, -2.4, 1.2), (-1, .4, 0), (-6, -1.8, .6), (-11.5, -.2, -1.2), (-17, 1.4, -.6), (-21.5, -1.6, -1.0), (-25, -2.4, -1.4)], 260)
def s8(S, t):
    """Against the stream of stamps, from the pot to the till where they came from."""
    x = -7.2 * ez(t, 60.75, 2.0) - 16.8 * ez(t, 62.95, 1.9) + 15 * (0 - TB[60.7].inn(t)) ; push = ez(t, 66.3, 2.2)
    S.camera(Cam(x + drift(t, 1, .14), drift(t, 2, .12) + .3 * push, 18 - 1.7 * push + ez(t, 69.4, 1.2, 0, .8), 0, 0, Track((60.7, 2), (62.6, -1.5), (63.8, 3), (65.2, 0))(t) + 24 * T1.out(t), focus=Track((60.7, .3), (64.6, -.4))(t), ap=.36))
    S.quad(tex("green"), -12, 0, -10, w=90, h=44); S.quad(tex("bg_busy_f"), -2, 1, -9.5, w=54, blur=8, tint=(.18, .27, .21)); S.quad(tex("bg_soup_f"), -26, 0, -9, w=30, blur=6, tint=(.20, .29, .23)); glow(S, -24, 2, -7, 18, "#cfe0b8", .18)
    line(S, t, "follow the money", "info", 8.7, -7.2, 5.0, -1.2, wt(16, "follow") - .35, out=63.5); line(S, t, "backwards", "voice", 8.6, -7.2, 2.5, -1.0, wt(16, "backwards") - .55, key=True, out=63.6)
    S.ribbon(tex("strip"), PATH, 1.75, a=0, b=1, shadow=(.18, -.26, 14, .5))
    line(S, t, "never free", "hero", 9.3, -24, 2.9, -2.6, wt(17, "stamps") - .35, out=66.55)
    tag(S, t, "m_grocer", -24.1, 6.75, -.8, 6.4, wt(18, "grocer") - .35, rz=-2); roll(S, t, "$2.65", "hero", 9.2, -24, 2.35, -2.5, wt(18, "two") - .45, 1.0, key=True)
    S.quad(tex("register"), -24, -2.9 + ez(t, 63.6, 1.4, -1.2, 0), -.6, w=8.2, r=(0, 0, 0), shadow=SH)
    f = ez(t, wt(18, "fill") - .8, 1.0); book(S, t, -23.7 + 0 * f, -5.0, .7, 3.1, rz=-5 + 3 * f, n=5)
    tag(S, t, "m_book", -23.9, -5.4, 2.0, 6.0, wt(18, "fill") - .3, rz=2)
    S.quad(tex("stamp"), -15.5, -6.5, 6.4, w=4, r=(10, 20, 30), blur=11, tint=(.6, .6, .6)); S.quad(tex("stamp"), -2.5, 7.0, 6.4, w=3.4, r=(10, 20, -20), blur=11, tint=(.6, .6, .6)); dust(S, t, -30, 8, n=40, seed=8)

def s9(S, t):
    """Everything stops. Two prices hang side by side, and they do not add up."""
    i = T1.inn(t); a = ez(t, 71.75, 1.3); q = ez(t, 74.9, 1.4)
    S.camera(Cam(drift(t, 3, .1) + 13 * T2.out(t), drift(t, 4, .1) + .3 * a, 17.0 + 1.4 * a - 1.1 * q, 0, 0, 24 * i + Track((71.7, 0), (72.9, 0), (74.6, 0), (76.0, 1.2))(t), focus=0, ap=.3))
    S.quad(tex("cream"), 0, 0, -7, w=60, h=40, tint=(.86, .86, .84)); glow(S, 0, 4, -6, 24, op=.10); S.quad(tex("bg_frozen_f"), 1, 0, -6.6, w=52, blur=7, op=.16, sat=0)
    line(S, t, "hold on", "hero", 9.4, 0, -.9, -1, wt(19, "hold") - .6, on="light", key=True, out=72.1)
    L = ez(t, 71.8, 1.1); R = ez(t, wt(20, "you") - .5, .9, e=HERO); sw = lambda t0, s: 7 * math.exp(-max(0, t - t0) * 1.3) * math.sin((t - t0) * 3.6 + s) * ez(t, t0, .4, e=SOFT)
    S.quad(tex("cashier"), -2.9 - (1 - L) * 7, -4.2, -.9, w=5.9, shadow=SH); S.quad(tex("pot"), 2.75 + (1 - R) * 8, -3.1, 0, w=4.3, r=(0, 0, (1 - R) * -12), shadow=(.4, -.3, 26, .4, -1))
    dip = .55 * R; P = curve([(-9, 6.2, .2), (-2.7, 5.1 - .2 * L, .2), (0, 5.0 - .1 * R, .2), (2.7, 5.0 - dip, .2), (9, 6.4, .2)], 80); S.ribbon(tex("cord"), P, .09, shadow=(.1, -.2, 8, .3))
    S.quad(tex("m_265"), -2.55, 3.95 + (1 - L) * 6, .6, w=4.9, r=(0, 0, sw(72.3, 0) - 1.5), shadow=(.2, -.3, 16, .35, -.4)); S.quad(tex("m_3"), 2.75, 3.75 - dip + (1 - R) * 7, .7, w=3.4, r=(0, 0, sw(74.8, 1) + 1.5), shadow=(.2, -.3, 16, .35, -.4)) if R > 0 else None
    line(S, t, "store pays", "info", 4.4, -2.55, 6.3, .4, wt(20, "store") - .3, on="light"); line(S, t, "you get", "info", 3.5, 2.75, 6.3, .4, wt(20, "you") - .15, on="light")
    line(S, t, "?", "hero", 9, .1, -6.0, -1.4, wt(20, "goods") - .5, on="light", key=True, height=7.4)

def s10(S, t):
    """The company buys pots by the crate and counts them at the shop price. Its money is in the bank long before you come for your gift."""
    x = 13 * T2.inn(t) + 15 * ez(t, 81.95, 1.5) + 14 * ez(t, 84.3, 1.7); a = ez(t, 78.2, 1.5)
    S.camera(Cam(x + drift(t, 5, .13), drift(t, 6, .12) - .2 * a + 14 * -T3.out(t) * -1, 18 - .9 * a + ez(t, 82, 1.5, 0, .6), 0, 0, Track((76.5, -2.5), (78, 0), (82, 0), (83.2, 2), (84.6, 0), (86, -1.5))(t), focus=.2, ap=.34))
    S.quad(tex("green"), 14, 0, -9, w=90, h=60); S.quad(tex("bg_gifts_f"), 31, 1, -8.6, w=29, blur=7, tint=(.20, .28, .22)); S.quad(tex("bg_busy_f"), 13, 0, -8.7, w=56, blur=9, tint=(.14, .22, .17)); glow(S, 0, 1, -7, 22, "#cfe0b8", .16); glow(S, 29, 1, -7, 18, "#cfe0b8", .16)
    S.quad(tex("pr_shipping"), 0, 3.6 + .8 * a, -3.2, w=12.0, r=(0, 0, -2 + drift(t, 2, .3)), shadow=SH, tint=mix((1, 1, 1), (.5, .55, .5), a)); tag(S, t, "m_ship", -1.4, -1.9, -1.6, 7.0, 76.9, rz=-2, out=78.3)
    for k, xx in enumerate((-4.6, 4.7, 0)):
        u = ez(t, wt(21, "bought") - .2 + .16 * (2 - k), 1.2); z = (-1.6, -1.6, .2)[k]; S.quad(tex("pot"), xx + (1 - u) * 11, -3.2 + (.5 if k < 2 else 0), z, w=(3.7, 3.7, 4.4)[k], r=(0, 0, (1 - u) * -10), tint=(1, 1, 1) if k == 2 else (.42, .48, .44), shadow=(.4, -.3, 28, .5, -.8)) if u > 0 else None
    if t > 78.8:
        v = ez(t, wt(21, "valued") - .1, 1.1); S.ribbon(tex("line"), np.linspace((-3.3, -4.6, 1.2), (-3.3, 3.5, 1.2), 30), .13, b=v) if v > 0 else None
        tag(S, t, "m_whole", -1.3, -5.3, 1.5, 6.0, wt(21, "wholesale") - .3, rz=2); tag(S, t, "m_shop", -1.0, 3.9, 1.5, 6.6, wt(21, "shop") - .35, rz=-2)
    if t > 81.4:
        u = ez(t, 82.2, 1.1); S.ribbon(tex("cord"), curve([(12, 1.2, -.2), (17, .1, .3), (22, 1.6, -.4), (28, 2.6, -.2), (33, 5, 0)], 120), .10, b=mix(.12, 1, ez(t, 84.0, 1.8, e=GLIDE)), shadow=(.1, -.2, 8, .4))
        for k, xx in enumerate((18.6, 20.8, 23.0, 25.2)): r = ez(t, 84.5 + .2 * k, .7); S.quad(tex("stamp"), xx, (.2, .9, 1.5, 1.8)[k] - .55, .2, w=1.7, r=(0, 0, (-6, 4, -3, 6)[k] + (1 - r) * 30), op=r, shadow=SHS)
        for k, (xx, yy, rr) in enumerate(((11.2, 4.6, 40), (18.2, 4.9, -36), (12.0, -6.6, -60))): S.quad(tex("dollars"), xx - (1 - ez(t, 82.2 + .12 * k, 1.1)) * 6, yy, -2.6, w=4.6, r=(0, 0, rr + drift(t, k, 2)), tint=(.42, .48, .44), shadow=SHS, blur=2)
        S.quad(tex("dollars"), 14.6 - (1 - u) * 6, 1.4, .5, w=6.2, r=(0, 0, -8 + (1 - u) * -30 + drift(t, 3, 1)), shadow=SH); tag(S, t, "m_front", 15.1, -3.0, 1.2, 7.4, wt(22, "up") - .3, rz=-3)
        g = ez(t, 84.9, 1.3); S.quad(tex("pot"), 29, -3.0 + (1 - g) * 2, -.4, w=4.5, shadow=(.4, -.3, 28, .5, -.8), op=ez(t, 84.4, .5, e=SOFT)); line(S, t, "months later", "voice", 9.0, 29, 4.3, .4, wt(22, "months") - .35)
    S.quad(tex("page_full"), 7.6, -7.5, 6.5, w=6, r=(0, 0, 20), blur=12, tint=(.45, .45, .45)); dust(S, t, -8, 36, n=40, seed=9)

SEV = [(-2.35, 1.55), (2.35, 1.35), (-3.35, -1.35), (0, -1.5), (3.35, -1.3), (-2.3, -4.2), (2.35, -4.35)]
def s11(S, t):
    """One stamp in seven never came back. So the company was covered, and the bill stayed with the grocer."""
    y = 14 * T3.inn(t) * 1 - 17.5 * ez(t, 91.95, 1.5); u = T4.out(t) / T4.k; ax, ay = 1.35, -16.2; q = SOFT(clamp(u * 1.5))
    S.camera(Cam(mix(drift(t, 7, .14), ax, q), mix(y + drift(t, 8, .1), ay, q), zoom(18 - .7 * ez(t, 87.5, 3.5, e=GLIDE) + .4 * ez(t, 92, 1.5), 1.1, u), 0, 0, Track((86.8, -2), (88.2, 0), (92, 0), (92.9, 3), (93.8, 0))(t), focus=0, ap=.34 * (1 - u)))
    S.quad(tex("green"), 0, -8, -8, w=44, h=64); S.quad(tex("bg_cans"), 0, -8, -7.8, w=62, blur=9, tint=(.15, .23, .18)); glow(S, 0, 0, -6, 20, "#cfe0b8", .16); glow(S, 0, -17, -6, 20, "#cfe0b8", .22)
    line(S, t, "1 in 7", "hero", 7.6, 0, 3.75, -1.0, wt(23, "one") - .4, key=True)
    f = ez(t, wt(23, "never") - .25, 2.0, e=GLIDE)
    for k, (x, yy) in enumerate(SEV):
        r = ez(t, 86.7 + .07 * k, .9); s = 3.15
        if k == 3: S.quad(S.white, x, yy, -.05, w=s * .96, h=s * .62, tint=(0, 0, 0), op=.34 * ez(t, 88.7, .6, e=SOFT)); continue
        S.quad(tex("stamp"), x, yy + (1 - r) * -2, 0, w=s, r=(0, 0, (-4, 3, 5, 0, -5, 3, -3)[k] + drift(t, k, .6)), shadow=SHS)
    line(S, t, "never came back", "voice", 9.0, 0, -6.55, .8, wt(23, "never") - .2, out=91.0); tag(S, t, "m_cov", 0, -6.3, 1.2, 9.4, wt(24, "covered") - .5, rz=-1.5)
    S.quad(tex("stamp"), 0 + 5.5 * f * f, -1.5 + 3.0 * math.sin(f * 2.2) + 2.5 * f * f, 10.5 * f, w=3.15, r=(50 * math.sin(f * 5), 60 * f, 75 * f), shadow=(.1 + f, -.14 - 1.5 * f, 12 + 16 * f, .42 * (1 - f), -.2), blur=6 * f) if f < 1 else None
    if t > 91.6:
        S.quad(tex("pr_store42"), 0, -16.9, 0, w=11.4, r=(0, 0, 1.2), shadow=SH); b = ez(t, wt(25, "bill") - .25, .75, e=SNAP); S.quad(tex("m_bill"), -2.0, -18.6 + (1 - b) * 1.5, .4 + (1 - b) * 6, w=5.6, r=(0, 0, -7 + (1 - b) * 24), op=clamp(b * 3), shadow=(.16, -.24, 14, .5, -.3)) if b > 0 else None
        line(S, t, "stayed here", "voice", 7.6, 0, -23.0, .6, wt(25, "stayed") - .3)
    dust(S, t, -8, 8, -26, 10, n=40, seed=10)

DOC = (0, 1.2, 10.5, -1.2)                                                                               # the page of the report: x, y, width, turn
def s12(S, t):
    """Pennies, the table of the five chains, two columns next to each other, and the question for the next chapter."""
    m_ = ez(t, 104.1, 1.6) - ez(t, 106.5, 1.4); i = (T4.inn(t) + 1 - T4.k) / (1 - T4.k); a = ez(t, 97.0, 1.6); a2 = ez(t, 99.5, 1.3); b = ez(t, 100.9, 1.7); c = ez(t, 108.35, 1.5); dx, dy, _ = on("doc_p27", *DOC, .62, .215)
    x = 19 * b; y = mix(mix(0, dy - .9 * (1 - a2), a), 0, b) + 17.5 * c; d = zoom(3.2, 18, i) - (.6 * a + 5.0 * a2) * (1 - b) - 2.6 * m_ + drift(t, 4, .2)
    S.camera(Cam(x - 1.3 * m_ + mix(0, 2.3, a2 * (1 - b)) + drift(t, 9, .13), y + drift(t, 1, .1), d, 0, 0, Track((94.8, 5), (96.4, -1.5), (97.2, -1.5), (98.6, 0), (101, 0), (102, 2.5), (103.2, 0), (108.4, 0), (109.2, -3), (110.2, 0))(t), focus=mix(-1, .4, a), ap=.32))
    S.quad(tex("green"), 10, 8, -9, w=70, h=64); S.quad(tex("bg_cans"), 20, 6, -8.6, w=62, blur=9, tint=(.15, .23, .18)); S.quad(tex("pennies"), 0, 1.6, -3.4 - 1.5 * a, w=41, r=(-12, 0, 3), tint=mix((.9, .9, .9), (.28, .32, .29), a), blur=5 * a, op=1 - ez(t, 100.7, 1.0, e=SOFT)) if t < 103 else None; glow(S, 19, 0, -7, 20, "#cfe0b8", .14)
    line(S, t, "pennies", "voice", 9.8, 0, .6, -.6, wt(26, "pennies") - .4, key=True, out=97.35, height=4)
    if t > 96.6:
        u = ez(t, 97.1, 1.4); X, Y, WW, RZ = DOC; S.quad(tex("doc_p27"), X, Y - (1 - u) * 19, 0, w=WW, r=(0, 0, RZ + (1 - u) * 10), shadow=SH) if t < 103 else None
        if u > .9 and t < 103: px, py, _ = on("doc_p27", *DOC, .84, .237); ring(S, t, px, py, .06, 2.5, .72, 100.0)
        tag(S, t, "m_five", -.6, 1.7, .9, 6.0, wt(27, "five") - .35, rz=-3, out=100.1)
    if t > 100.6:
        g1, g2 = ez(t, 103.2, 1.5), ez(t, wt(29, "stamps") - .35, 1.5); base = -5.6; h1, h2 = 1.5 * 2.75, 2.65 * 2.75
        line(S, t, "on", "voice", 2.4, 16.1, 4.6, .3, 101.35, out=102.95); line(S, t, "$120", "hero", 9.2, 19, -.4, -.8, wt(28, "hundred") - .4, out=103.0); line(S, t, "of shopping", "info", 7.4, 19, -2.1, .3, 101.9, out=103.05); line(S, t, "on $120 of shopping", "info", 7.9, 18.1, 6.7, -.8, 103.5, out=108.6)
        S.ribbon(tex("pennies_col"), np.linspace((16.65, base, -.1), (16.65, base + h1, -.1), 24), 4.2, b=g1, shadow=(.25, -.2, 18, .5)) if g1 > .001 else None
        S.ribbon(tex("strip"), np.linspace((21.35, base, -.1), (21.35, base + h2, -.1), 24), 4.2, b=g2, shadow=(.25, -.2, 18, .5)) if g2 > .001 else None
        line(S, t, "$1.50", "hero", 4.6, 16.65, base + h1 + .35, .3, wt(28, "dollar") - .4, out=108.6); line(S, t, "$2.65", "hero", 4.6, 21.35, base + h2 + .35, .3, wt(29, "cost") - .1, key=False, out=108.6)
        tag(S, t, "m_profit", 16.65, base + .3, .5, 3.6, 104.2, rz=-3); tag(S, t, "m_stamps", 21.3, base + .2, .5, 3.9, wt(29, "stamps") - .1, rz=2)
        S.quad(tex("pot"), 19, 12.3, .2, w=4.2, r=(0, 0, drift(t, 3, .8)), shadow=(.4, -.3, 28, .6, -1)) if t > 107.8 else None; glow(S, 19, 13, -3, 15, "#e8dcae", .22) if t > 107.8 else None
        line(S, t, "so where did it", "voice", 8.6, 19, 21.6, .4, wt(30, "where") - .35); line(S, t, "come from?", "hero", 9.8, 19, 17.6, -.4, wt(30, "money") - .3, key=True)
    e = ez(t, 110.55, .85); dust(S, t, -6, 28, -8, 26, n=50, seed=11, op=.35); C_ = S.c
    if e > 0: iris(S, C_.x, C_.y, C_.z, zoom(13, .02, e))

def scene(S, t): (s8 if t < C[0] else s9 if t < C[1] else s10 if t < C[2] else s11 if t < C[3] else s12)(S, t)
