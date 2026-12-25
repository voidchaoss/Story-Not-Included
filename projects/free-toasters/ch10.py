"""230 to 258 s. Was it ever free? Forty cents on the dollar, and a plug on the end."""
from lib import *
A, B, C_, D, END = 229.92, 232.72, 236.02, 245.32, 257.66
T0, T1, T2, T3 = Through(A, 1.4), Through(B, 1.2), Through(C_, 1.3), Through(D, 1.4)
def build():
    label("free9", "Free", "red", "hero", 9); label("b5", "Boston Five Cents Savings Bank", "ink"); label("g1", "Extra branches"); label("g2", "Free services", seed=4); label("g3", "Gifts", seed=6); label("held", "Held back", "ink", seed=7); cutbill("bill40", .40, 2)
def s33(S, t):
    """Cream paper, as at the start. The toaster and its label."""
    i = (T0.inn(t) + 1 - T0.k) / (1 - T0.k); go = 16 * T1.out(t); sw = 4 * math.sin(t * 2.6)
    S.camera(Cam(go + drift(t, 1, .14), drift(t, 2, .1), zoom(27, 18.0, i) - .7 * ez(t, 231, 2, e=GLIDE), 0, 0, Track((A, 1.4), (231.2, 0), (232.7, -.6))(t), focus=0, ap=.4))
    S.quad(tex("wallC"), 0, 0, -8, w=80, h=70); glow(S, 0, 4, -7.8, 26, "#ffffff", .25); stack(S, t, [("was it ever", "info", 8.0, 230.75), ("free?", "voice", 7.6, 231.45)], 8.4, -3, on="light")
    toaster(S, 0, -2.6, 0, 7.8, shadow=SOFTSH, floor=.35); S.ribbon(tex("cord"), sag((2.0, -.9, .6), (2.7, -2.3, 1.0), .1), .08); S.quad(tex("free9"), 2.7, -3.1, 1.1, w=4.2, r=(0, 0, -5 + sw), shadow=(.2, -.28, 14, .45, -.4)); specks(S, 18, (-6, 22, -9, 9), 1, 7, .25, 9, t)
def s34(S, t):
    """Massachusetts: a real savings bank, seen from the pavement."""
    inn = 16 * T1.inn(t); go = -9 * T2.out(t); cx = ez(t, 232.9, 3.2, -2.4, 2.4, GLIDE)
    S.camera(Cam(inn + drift(t, 3, .14) + cx, go + drift(t, 4, .12) + mix(-1.8, .6, ez(t, 233.2, 3, e=GLIDE)), 18.8 - 1.2 * ez(t, 233, 3, e=GLIDE), 0, 0, Track((B, 2), (234, 0), (236, -.8))(t), focus=-5, ap=.35))
    cover(S, "boston5", -8, 18.8, 0, 0, tx=7.5, ty=5, fx=.40, fy=.50, extra=1.0); fall(S, 8.6, -7.8, 60, 17, .78, up=True); fall(S, -10.5, -7.7, 60, 16, .6)
    stack(S, t, [("one economist", "info", 8.4, 233.1), ("studied", "info", 4.8, 233.75), ("Massachusetts", "hero", 10.6, 234.55)], 9.0, -3.5, x=cx); tag(S, "b5", cx, -5.0, 0, 9.4, -2, ez(t, 233.6, .7)); specks(S, 22, (-8, 22, -12, 9), 0, 7, .35, 5, t)
def s35(S, t):
    """One dollar of interest under the red line. Sixty cents stay behind it. What reaches the saver is forty."""
    inn = -9 * T2.inn(t); go = T3.out(t) / T3.k; W = 10.2; c = ez(t, 238.55, .95, e=Bez(.5, 0, .4, 1)); b = ez(t, 235.55, 1.2); k = ez(t, 239.7, 1.1); dz = 1.35 * k; Y = 1.0
    S.camera(Cam(drift(t, 5, .14) - .1 * k, inn + drift(t, 6, .12) + .2, zoom(18.6, 17.2, ez(t, 236.6, 8, e=GLIDE)) - 10 * go, 0, 0, Track((C_, -1.4), (237.4, 0), (245.3, .8))(t), focus=0, ap=.4))
    S.quad(tex("wallG"), 0, 0, -10, w=70, h=66, tint=(.95, 1.0, .92)); glow(S, 0, 2, -9.5, 28, "#e7d3a0", .28)
    stack(S, t, [("each dollar", "hero", 9.8, 236.35), ("held back", "voice", 7.4, 237.4)], 9.0, -3, out=239.2)
    x40, xc = -W / 2 + .40 * W, 0; y = Y - 9 * (1 - b); q = dict(shadow=SOFTSH)
    S.quad(tex("bill40R" if c > 0 else "bill"), 2.0 * c + 9 * k * k, y + 4.0 * c * .28, -.4 - 1.4 * c, w=W, r=(0, 0, 4 * c), op=1 - k, tint=(1 - .35 * c,) * 3, **q); s = 1 + .42 * k; c <= 0 or S.quad(tex("bill40L"), mix(0, 3.06, k) * s, y - .5 * c - .9 * k, .2 + .4 * c, w=W * s, r=(0, 0, -3 * c + 1.5 * math.sin(t * .8) * k), **q)
    S.ribbon(tex("red"), np.stack([np.full(40, -W / 2 + .40 * W + .85 * c) + .05 * np.sin(np.arange(40) * .4), np.linspace(4.0, -4.6, 40) + y - Y, np.full(40, 1.0)], 1), .28, b=ez(t, 238.0, .7, e=GLIDE), op=1 - k, shadow=(.05, -.2, 10, .5)) if t > 237.9 and k < 1 else None
    stack(S, t, [("savers got back", "info", 8.6, 239.45), ("40\u00a2", "hero", 6.6, 240.1, dict(key=True))], 9.0, -3)
    for n, x, yy, w, r, t0 in (("g1", -1.5, -2.3, 6.4, -4, 241.65), ("g2", 1.4, -3.9, 6.2, 3, 242.75), ("g3", -.9, -5.6, 3.8, -5, 243.9)): tag(S, n, x, yy, 1.6, w, r, ez(t, t0, .6))
    specks(S, 22, (-8, 8, -12, 9), 1, 7, .3, 2, t)
def s36(S, t):
    """Night. The toaster glows, two slices of a dollar come up, and the cord leads down to the plug."""
    i = (T3.inn(t) + 1 - T3.k) / (1 - T3.k); p = ez(t, 250.55, 2.1, e=GLIDE); L = -1.2 ; h = Track((245.6, .15), (247.4, .8, GLIDE), (248.6, 1.0), (253, .75, GLIDE), (257.2, .5, GLIDE))(t); w = 6.6; end = ez(t, 256.35, 1.2, e=GLIDE); Y = -2.6
    S.camera(Cam(drift(t, 7, .12), mix(.2, -1.4, p) + drift(t, 8, .1), mix(zoom(26, 17.6, i), 18.6, p) - .9 * ez(t, 246.6, 4, e=GLIDE) * (1 - p) - .7 * ez(t, 253, 4.6, e=GLIDE), 0, 0, Track((D, .8), (246.8, 0), (250.6, -.6), (252.8, 0))(t), focus=mix(0, .8, p), ap=.42))
    cover(S, "teller95", -11, 24, 0, 1, tx=3, ty=4, fx=.5, fy=.4, extra=1.0, blur=8, tint=(.30, .24, .18)); S.quad(tex("glow"), 0, 1.0, -9, w=26, h=22, tint=hexc("#ff8a34"), op=.30 * h, blend=1); fall(S, 9, -8.6, 60, 16, .55, up=True)
    stack(S, t, [("never", "hero", 8.6, 246.35), ("free", "voice", 5.4, 246.8, dict(key=True))], 9.0, -3.5, out=248.2); stack(S, t, [("a slice of", "info", 6.0, 248.4), ("your own", "hero", 8.4, 248.95), ("interest", "voice", 8.4, 249.35, dict(key=True))], 9.4, -3.5, out=251.4); stack(S, t, [("with a plug", "info", 6.8, 251.6), ("on the end", "voice", 8.8, 252.1)], mix(9.4, 8.35, p), -3.5)
    ty = mix(Y, .2, p); toaster(S, 0, ty, 0, w * mix(1, .82, p), (popup(t, 248.72, .5), popup(t, 248.8, .5)), what="billS", heat=h, shadow=SOFTSH, floor=0)
    a = 11 * math.exp(-max(0, t - 251.4) * .55) * math.sin((t - 251.4) * 2.5); u = ez(t, 251.0, 1.0); px, py = 1.0 + .16 * a, mix(-13.5, -5.9, u); S.ribbon(tex("cord"), curve([(2.0, ty - 1.5, .1), (3.6, ty - 2.6, .5), (3.2 + .1 * a, mix(-9, -4.2, u), .8), (1.9 + .13 * a, mix(-11, -3.4, u), 1.0), (px + .02 * a, py + 1.9, 1.3)]), .27, shadow=(.1, -.2, 10, .4)) if t > 250.6 else None
    S.quad(tex("plug"), px, py, 1.4, h=4.0, r=(0, 0, 180 + a), shadow=SH, tint=(1.0, .93, .84)) if t > 250.6 else None
    specks(S, 26, (-7, 7, -8, 9), 0, 7, .4 * h, 4, t, tint=(1, .8, .55)); S.quad(S.white, 0, 0, 8, w=40, h=40, tint=(0, 0, 0), op=end) if end > 0 else None
def play(S, t): (s33 if t < B else s34 if t < C_ else s35 if t < D else s36)(S, t)
