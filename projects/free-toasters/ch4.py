"""74 to 94 s. When does a gift become interest? Five dollars."""
from lib import *
A, B, C_ = 73.42, 79.82, 89.72
T0, T1, T2 = Through(A, 1.3), Through(B, 1.2), Through(C_, 1.3)
def build():
    label("m70", "February 10, 1970", "ink"); label("p5", "$5.00", "paper", "hero"); label("p501", "$5.01", "red", "hero", 3); label("dep", "Deposit under $5,000", "paper", seed=5)
def s12(S, t):
    """The memo. A gift or interest? The answer is one line on the page."""
    inn = 16 * T0.inn(t); W = 17.0; H = W * 2408 / 1900; px = lambda fx, fy: ((fx - .5) * W, (.5 - fy) * H); p = ez(t, 76.35, 1.5); (ax, ay) = px(.37, .36); bx = px(.60, 0)[0]; pan = ez(t, 77.75, 1.6, e=GLIDE); out = T1.out(t)
    S.camera(Cam(inn + drift(t, 1, .14) + mix(mix(0, ax, p), bx, pan), mix(-1.6, ay - .9, p) + drift(t, 2, .1) - 9 * out, mix(20.5, 13.2, p), 0, 0, Track((A, 3), (75.4, 1), (79.8, -.8))(t), focus=0, ap=.4))
    cover(S, "peoples", -10, 20, 0, 0, tx=9, ty=2, fx=.5, fy=.62, blur=3, extra=1.0); S.quad(S.white, 0, 0, -9.9, w=90, h=80, tint=(.02, .018, .012), op=.45)
    S.quad(tex("doc_memo"), 0, mix(-6.5, 0, p), 0, w=W, r=(0, 0, mix(-4, -1.2, p)), shadow=SOFTSH)
    M = rot(0, 0, -1.2)
    for i, (x0, x1, y) in enumerate(((.128, .805, .3795),)): a, b = M @ np.array([*px(x0, y), .03]), M @ np.array([*px(x1, y), .03]); u = np.linspace(0, 1, 50)[:, None]; S.ribbon(tex("red"), a * (1 - u) + b * u + np.c_[np.zeros(50), .03 * np.sin(np.arange(50) * .3 + i), np.zeros(50)], .15, b=ez(t, 77.75, 1.55, e=GLIDE), op=.95)
    S.quad(S.white, 0, 6.4, .6, w=60, h=14.4, tint=(.03, .028, .02), op=.72 * (ez(t, 73.9, .6) - ez(t, 76.2, .7))) if 0 else None
    stack(S, t, [("when does a gift", "info", 9.4, 74.25), ("become", "info", 4.8, 74.95), ("interest?", "voice", 9.4, 75.05, dict(key=True, gap=.3))], 6.8, 1.6, out=76.4)
    g = ez(t, 74.0, .8) - ez(t, 76.25, .7); toaster(S, .2, -5.4 - 9 * (1 - g), 2.4, 6.0, shadow=SH) if g > .01 else None; S.quad(tex("bow"), 1.35, -4.0 - 9 * (1 - g), 2.6, w=3.1, shadow=SH) if g > .01 else None
    tag(S, "m70", ax + .4, ay + 4.3, 1.0, 5.6, 3, ez(t, 76.7, .7)); specks(S, 18, (-8, 22, -9, 9), 1, 7, .25, 3, t)
def s13(S, t):
    """The toaster hangs under the red line. One cent more, and it is on the other side."""
    inn = -9 * T1.inn(t); up = ez(t, 86.75, 1.2); go = 16 * T2.out(t); L = 1.4; j = ez(t, 80.0, .8)
    S.camera(Cam(go + drift(t, 4, .14) + Track((81.4, 0), (86.2, .7, GLIDE), (88.2, .2))(t), inn + drift(t, 5, .12) - .2 + 1.9 * up, 18.6 - .8 * ez(t, 81.6, 5, e=GLIDE), 0, 0, Track((B, -1.6), (81.2, 0), (86.6, .6), (88.2, -1))(t), focus=0, ap=.42))
    cover(S, "kitchen", -10, 18.4, 0, 1, tx=9, ty=3, fx=.42, fy=.45, blur=2.5); S.quad(S.white, 0, 0, -9.9, w=90, h=80, tint=(.02, .02, .012), op=.34); S.quad(S.white, 0, L + 15, -9.8, w=90, h=30, tint=hexc(RED), op=.10 * ez(t, 86.7, .8))
    stack(S, t, [("five dollars", "hero", 10.8, 80.02)], 8.6, -3, out=81.6); tag(S, "dep", 0, 7.4, -1.5, 8.8, -2, ez(t, 81.9, .7) - ez(t, 86.4, .6))
    S.ribbon(tex("red"), pen(-9, 9, L, .2, seed=5), .34, b=ez(t, 81.5, 1.0, e=GLIDE), shadow=(.05, -.22, 12, .5))
    stack(S, t, [("advertising", "hero", 9.8, 85.25)], 4.7 - .0, -3, out=86.7); stack(S, t, [("interest", "hero", 9.2, 88.25, dict(key=True))], 10.9, -3)
    for i in range(4): u = ez(t, 82.1 + .13 * i, .8); S.quad(tex("bill"), mix(-13, -1.6 + .5 * i, u), -6.3 + .62 * i, -2.4 + .2 * i, w=7.4, r=(0, 0, (-14, -5, 4, 13)[i]), shadow=SH) if u > 0 else None
    y = -3.3 - 9 * (1 - j) + 6.35 * up; toaster(S, -.2, y, .8 if up < .5 else .8, 6.4, r=(0, 0, 3 * math.sin((t - 80) * 1.7) * math.exp(-max(0, t - 80.4) * .8)), shadow=SOFTSH, floor=0)
    a = ez(t, 80.35, .6); f = ez(t, 86.95, .6); sw = 5 * math.sin((t - 80.4) * 4.2) * math.exp(-max(0, t - 80.4) * 1.5); q = (2.55, y - .4)
    S.ribbon(tex("cord"), sag((1.8, y + 1.7, 1.2), (q[0], q[1] + .75, 1.6), .1), .07); S.quad(tex("p5"), *q, 1.7, w=3.9 * max(a, .01), r=(0, 0, -5 + sw), op=clamp(a * 3) * (1 - clamp(f * 2)), shadow=(.2, -.28, 14, .45, -.4), sx=max(.02, 1 - 2 * f) if f < .5 else .02); S.quad(tex("p501"), *q, 1.75, w=3.9, r=(0, 0, -5), op=clamp(f * 2 - 1) if f > .5 else 0, sx=max(.02, 2 * f - 1), shadow=(.2, -.28, 14, .45, -.4))
    specks(S, 22, (-8, 24, -9, 12), 1, 7, .3, 5, t)
def s14(S, t):
    """Dark. Something larger is waiting, and its lights come on."""
    from ch5 import A as E, T0 as T3
    inn = 16 * T2.inn(t); go = T3.out(t) / T3.k; l1 = ez(t, 91.35, .5); l2 = ez(t, 91.55, .5); d = zoom(20, 17.4, ez(t, 90, 4, e=GLIDE)); on = .5 * (l1 + l2)
    S.camera(Cam(inn + drift(t, 6, .14), .4 + drift(t, 7, .1), zoom(d, 4.2, go), 0, 0, Track((C_, 1.5), (91.5, 0), (94.4, -1))(t), focus=0, ap=.4))
    cover(S, "chicago", -14, 20, 0, 2, tx=9, ty=1, fx=.55, fy=.7, blur=14, tint=(.35, .35, .45), extra=1.0); S.quad(S.white, 0, 0, -13.9, w=90, h=80, tint=(0, 0, 0), op=.72)
    stack(S, t, [("a bigger gift", "hero", 10.8, 90.95)], 8.4, -4, out=92.4); stack(S, t, [("give up the", "info", 6.6, 92.4), ("interest", "voice", 8.6, 92.8, dict(key=True))], 8.4, -4)
    k = .10 + .62 * on; S.quad(tex("car"), 0, -3.6, 0, w=11.6, tint=(k, k, k * 1.04)); S.quad(S.white, 0, -5.55, .01, w=2.3, h=1.45, tint=(.006, .006, .007), op=1)
    for x, l in ((-4.72, l1), (-2.85, l1), (3.28, l2), (5.12, l2)):
        S.quad(tex("glow"), x * .985, -3.35, .3, w=2.6, tint=hexc("#fff1cf"), op=1.0 * l, blend=1); S.quad(tex("glow"), x * .985, -3.35, 1.5, w=8, tint=hexc("#ffdf9e"), op=.34 * l, blend=1)
    S.quad(tex("glow"), 0, -8.2, .5, w=20, h=5, tint=hexc("#ffdf9e"), op=.18 * on, blend=1); specks(S, 40, (-8, 8, -8, 6), 1, 7, .35 * on + .05, 8, t, size=.05)
def play(S, t): (s12 if t < B else s13 if t < C_ else s14)(S, t)
