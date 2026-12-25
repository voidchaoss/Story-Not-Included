"""0 to 17 s. The four-toaster family, the bank counter, the way around the rules."""
from lib import *
A, B, C_ = 6.38, 12.08, 16.72
T1, T2, T3 = Through(A, 1.3), Through(B, 1.2), Through(C_, 1.5)
def build():
    label("acc1", "Account 1"); label("acc2", "Account 2", seed=3); label("acc3", "Account 3", seed=5); label("cap72", "Congressman Wright Patman, 1972", "ink")
def s1(S, t):
    """Close on a toaster that pops. Pull back: it stands in a committee room, and it is not alone."""
    go = 15 * T1.out(t); d = zoom(8.6, 18, ez(t, -.35, 2.7)) - .5 * ez(t, 3.0, 3.4, e=GLIDE)
    S.camera(Cam(go + ez(t, -.35, 2.7, -1.1, 0) + drift(t, 1, .16), ez(t, -.35, 2.7, -2.6, 0) + drift(t, 2, .12), d, 0, 0, Track((-.4, -4), (2.4, 0), (6.4, 1.2))(t), focus=mix(.4, -.6, ez(t, .3, 1.6)), ap=.5))
    cover(S, "hear72", -9, 18, 0, 1.4, tx=8, ty=1.2, fx=.36, fy=.42); fall(S, -9.5, -8.5, 60, 13, .75); fall(S, 8.4, -8.4, 60, 19, .8 * ez(t, .1, 1.2), up=True)
    stack(S, t, [("1979", "hero", 8.8, .42)], 9.6, -6, out=3.3); u = ez(t, 1.0, .7) - ez(t, 3.35, .5); tag(S, "cap72", -1.15, 4.55, -5.4, 8.0, -2, u, .8)
    blob(S, 0, 4.7, -6.3, 17, 6.5, .8 * ez(t, 5.0, .7))
    stack(S, t, [("the end of the", "info", 7.8, 3.85), ("four-toaster", "hero", 12.6, 4.42), ("family", "voice", 7.8, 5.25, dict(key=True))], 9.9, -6)
    S.quad(tex("patman"), 5.6, -1.2, -4.6, h=12.5, shadow=SOFTSH)
    S.quad(tex("toB"), -4.7, -2.5, -2.6, w=3.5, r=(0, 0, 4), shadow=SH); toaster(S, 3.0, -2.6, -1.6, 4.6, (popup(t, 4.95), popup(t, 5.02)), kind="toG", flip=True)
    toaster(S, -1.0, -3.6, .3, 5.4, (popup(t, .12), popup(t, .2)), kind="toA"); toaster(S, 3.4, -6.6, 2.2, 5.0, (popup(t, 5.3), popup(t, 5.36)), kind="toO", flip=True)
    specks(S, 26, (-9, 22, -9, 9), 0, 7, .3, t=t)
def s2(S, t):
    """The marble window of a bank. Every slip of paper that goes in brings a toaster out."""
    inn = 15 * T1.inn(t); up = T2.out(t) / T2.k; z = Track((A, 19.5), (12.0, 17.2, GLIDE))(t); L = -4.5
    S.camera(Cam(inn + drift(t, 5, .16) + mix(0, -.2, up), .6 + drift(t, 6, .12) - 1.5 * up, zoom(z, 6.4, up), -5, Track((A, 5), (8.0, 0))(t), Track((A, 2), (8.0, 0))(t), focus=-1.0, ap=.45))
    S.quad(tex("teller"), .2, L, -7, w=31, anchor=(.5, .474)); glow(S, 0, 4, -6.8, 16, "#ffd9a0", .14); table(S, "marble", L, -7, 3.2)
    stack(S, t, [("banks", "hero", 10.8, 7.15)], 8.4, -5.6, out=8.15)
    for i, (ts, tt, x, zz, w, k, fl) in enumerate(((8.5, 9.2, -.3, 1.0, 5.6, "toA", False), (10.0, 10.36, 3.3, -2.6, 4.6, "toG", True), (10.95, 11.1, -3.5, -3.0, 4.5, "toO", False))):
        u = ez(t, tt - .35, .85); toaster(S, x + 14 * (1 - u) * (1 if i != 2 else -1), stand(L, w), zz, w, (popup(t, tt + .5), popup(t, tt + .56)), kind=k, flip=fl, r=(0, 0, (1 - u) * -6), shadow=None)
        v, g = ez(t, ts - .2, .6), ez(t, ts + .72, .62, e=Bez(.5, 0, .5, 1))
        if 0 < v and g < .99: tag(S, f"acc{i + 1}", mix((-.6, .7, -.4)[i], .55, g), mix(5.6, -.6, g), mix(-2.2, -6.4, g), mix(8.2, 1.6, g), (-4, 3, -2)[i], v, 2.4)
    specks(S, 24, (-8, 8, -9, 9), 1, 7, .3, 5, t)
def s3(S, t):
    """A gift with a bow. Then the light goes, and behind it stands the rule book. Down into the slot."""
    inn = -(T2.inn(t)) / (1 - T2.k); dive = T3.out(t) / T3.k; turn = ez(t, 13.75, 1.5); aim = SOFT(clamp(dive * 1.7)); hx, hy = -1.58, 1.94
    S.camera(Cam(mix(drift(t, 8, .12) + .9 * turn, hx, aim), mix(drift(t, 9, .1) + .5, hy, aim), zoom(mix(16.2, 26, inn) - .7 * turn, .42, dive), 0, 7 * turn * (1 - aim), Track((B, -2), (13.6, 1), (16.7, -1.5))(t) * (1 - aim), focus=0, ap=.5 * (1 - aim)))
    S.quad(tex("wallC"), 0, 0, -9, w=44, h=60, tint=(1, .97, .92)); glow(S, -2, 5, -8.5, 22, "#fff0cf", .5 * (1 - turn)); S.quad(tex("doc_frb"), 1.4, 1.5 - 24 * (1 - turn), -5, w=17.5, r=(0, 0, -5), shadow=SOFTSH)
    S.quad(S.white, 0, 0, -4.2, w=60, h=60, tint=(0, 0, 0), op=.40 * turn)
    stack(S, t, [("generosity", "voice", 9.4, 12.55, dict(key=True))], 8.4, -3.2, on="light", out=13.95)
    fall(S, 9.4, -3.5, 60, 15, .78 * ez(t, 13.7, .9), up=True)
    stack(S, t, [("a way around", "info", 8.4, 14.2), ("the rules", "hero", 10.2, 14.75, dict(key=True))], 8.7, -3.2, x=-1.4)
    toaster(S, 0, -1.6, 0, 8.6, dim=1 - .22 * turn, heat=.0); S.quad(tex("bow"), 1.5, .4 - 9 * ez(t, 13.7, .9, e=Bez(.5, 0, .9, .5)), 1.0, w=4.6, r=(0, 0, 6 - 40 * ez(t, 13.7, .9)), shadow=SH, op=1 - ez(t, 14.2, .3))
    specks(S, 18, (-6, 6, -9, 9), 1, 7, .25, 9, t); S.quad(S.white, hx, hy, .02, w=9, h=9, tint=(0, 0, 0), op=ez(t, 16.35, .4))
def play(S, t): (s1 if t < A else s2 if t < B else s3)(S, t)
