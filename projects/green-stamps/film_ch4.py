"""Chapter 4, 173.6 to 195 s: the people behind you. Quiet, slow, almost dark."""
from common import *
C = [181.0]
T1 = Through(C[0], 1.8, GLIDE)
def build():
    [label(f"o_{k}", "same price", seed=90 + k) for k in range(5)]; label("o_forgot", "forgot to ask", seed=96); label("o_never", "never filled a book", seed=97); label("o_paid", "paid for them too", stock="red", seed=98)

LINE = [("shopper", 0, -3.3, 6.0, False), ("coat", 6.6, -3.0, 5.6, False), ("polka", 12.2, -3.2, 4.5, False), ("cust_left", 17.6, -3.0, 5.4, True), ("coat", 23.4, -3.0, 5.6, True)]
def s19(S, t):
    """Who lost? The camera walks along the line at the till, past people we only see from behind."""
    a = ez(t, 175.6, 5.6, e=GLIDE); x = -6.5 + 6.5 * ez(t, 173.9, 2.2) - 0 + 15.5 * a
    S.camera(Cam(x + 10 * T1.out(t) + drift(t, 1, .1), .25 + drift(t, 2, .08), 16.6 + 1.0 * ez(t, 175.6, 2.0), 0, 0, Track((173.6, -1), (176, 0), (181, -1))(t), focus=0, ap=.42))
    S.quad(tex("green"), 8, 0, -9, w=80, h=46, tint=(.5, .55, .52)); S.quad(tex("bg_checkout74"), 8, 1, -8.6, w=58, blur=8, tint=(.10, .15, .12)); [glow(S, xx, 6, -6, 13, "#e8dcae", .15) for xx in (-6, 3.5, 13, 22)]
    line(S, t, "so who", "voice", 5.0, -.4, 5.4, .2, wt(49, "so") - .2, out=176.6); line(S, t, "lost?", "hero", 8.2, 0, 1.5, -2.4, wt(49, "who") + .05, key=True, out=176.9, height=4.6)
    for k, (n, xx, yy, w, fl) in enumerate(LINE):
        lit = mix(.30, .62, ez(t, 175.9 + .75 * k, 1.6, e=SOFT)); S.quad(tex(n), xx, yy, 0, w=w, r=(0, 0, drift(t, k, .8)), flip=fl, tint=(lit, lit * 1.02, lit * .96), shadow=SH)
        if k: tag(S, t, f"o_{k}", xx + .1, 5.1 - .25 * (k % 2), .6, 4.5, 177.6 + .55 * k, rz=(-2, 1.5, -1, 2)[k % 4])
    S.quad(tex("shopper"), 24 - 30 * ez(t, 176.5, 5, e=GLIDE), -8.6, 7, w=9, blur=15, tint=(.05, .07, .06)); dust(S, t, -10, 30, n=40, seed=18, op=.4)

def s20(S, t):
    """A strip of stamps left behind, a page that never filled, and the bare ring where a coffee pot would have stood."""
    i = T1.inn(t); a = ez(t, 183.3, 1.7); b = ez(t, 188.7, 1.8); lo = 1 - .55 * ez(t, 192.9, 1.6, e=SOFT); u = TB[195.0].out(t)
    S.camera(Cam(10 * i + 15 * a + 15 * b + 13 * u + drift(t, 3, .1), .3 + drift(t, 4, .08), 17.4 - .8 * ez(t, 181.2, 2.2, e=GLIDE) + .8 * a - 1.2 * ez(t, 185.4, 3.0, e=GLIDE) + 1.0 * b - .9 * ez(t, 190.4, 4.4, e=GLIDE), 0, 0, Track((181, 1), (183.2, -.6), (184.8, .8), (188.6, .8), (190.4, 0))(t), focus=0, ap=.42))
    S.quad(tex("green"), 15, 0, -9, w=90, h=46, tint=(.5, .55, .52)); S.quad(tex("bg_soup"), 0, 0, -8.6, w=30, blur=9, tint=(.09, .14, .11)); S.quad(tex("bg_frozen_f"), 16, 0, -8.5, w=50, blur=9, tint=(.08, .12, .10)); [glow(S, xx, 2.5, -5, 15, "#e8dcae", .22 * (lo if xx == 30 else 1)) for xx in (0, 15, 30)]
    # the counter with the stamps nobody asked for
    S.quad(tex("coat"), 1.6 + 4.4 * ez(t, 181.6, 3.6, e=GLIDE), -1.8, -2.6, w=5.4, r=(0, 0, math.sin(t * 4.6) * .7), tint=(.36, .38, .36), shadow=SH, blur=1)
    S.quad(S.white, 15, -7.9, -.5, w=90, h=6.6, tint=(.005, .010, .008)); P = curve([(-6.5, -3.4, .4), (-3.6, -4.0, .5), (-.6, -3.7, .6), (1.8, -4.4, .8), (3.0, -5.6, 1.1)], 120); S.ribbon(tex("strip"), P, 1.9, b=mix(.35, 1, ez(t, 181.4, 1.5)), shadow=(.12, -.3, 12, .6))
    line(S, t, "forgot", "hero", 8.4, 0, 3.2, -3.6, wt(52, "forgot") - .45, height=4.4); line(S, t, "to ask", "voice", 4.8, 1.7, 1.15, .8, wt(52, "ask") - .35)
    # the page that never filled
    if t > 182.8:
        r = ez(t, 183.2, 1.4); S.quad(tex("page_some"), 15, -1.0 - (1 - r) * 3, 0, w=6.7, r=(0, 0, -3 + (1 - r) * 10 + drift(t, 6, .5)), shadow=SH, tint=(.86, .86, .84)); line(S, t, "never filled", "voice", 8.4, 15, 5.8, .5, wt(53, "never") - .35, out=187.0)
        q = ez(t, 187.0, .9); dim(S, .42 * q, 15, 0, .2, 26, 40); line(S, t, "worth", "info", 4.2, 15, 2.35, .8, wt(53, "stamps") - .35); roll(S, t, "$0", "hero", 6.4, 15, -3.6, .8, wt(53, "bought") - .45, .9, key=True)
    # the pot they helped to pay for
    if t > 188.2:
        r = ez(t, 189.0, 1.5); g = ez(t, wt(55, "never") - .35, 1.5, e=GLIDE); k = mix(.72, .0, g); S.quad(tex("glow"), 30, -5.15, -.3, w=7.4, h=1.5, tint=(0, 0, 0), op=.85); S.quad(tex("pot"), 30, -1.75 + (1 - r) * 2, 0, w=4.8, tint=(k, k, k * .97), op=clamp(1 - g * 1.25) * ez(t, 188.5, .6, e=SOFT), blur=10 * g, shadow=(.4, -.3, 28, .6, -1))
        ring_ = ez(t, 193.5, 1.2, e=SOFT); S.quad(tex("glow"), 30, -5.05, .1, w=5.0, h=.9, tint=hexc("#e8dcae"), op=.30 * ring_, blend=1)
        line(S, t, "they paid too", "voice", 8.6, 30, 4.6, .6, wt(54, "paid") - .35, out=192.95); line(S, t, "never got one", "hero", 9.0, 30, 2.6, -.4, wt(55, "never") - .2, height=3)
    dust(S, t, -8, 38, n=44, seed=19, op=.4)

def scene(S, t):
    (s19 if t < C[0] else s20)(S, t); S.fx["exposure"] = mix(.03, 1, ez(t, 173.6, 1.2, e=SOFT))
