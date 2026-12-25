"""202 to 230 s. Something better than a toaster. The money leaves, the line breaks, and banks compete with interest again."""
from lib import *
from ch7 import slack
A, B, C_, D, E, F = 201.92, 206.40, 209.86, 214.12, 219.92, 229.92
T0, T1, T2, T3, T4, T5 = Through(A, 1.3), Through(B, 1.2), Through(C_, 1.3), Through(D, 1.2), Through(E, 1.3), Through(F, 1.4)
def build():
    label("t5", "$5", "paper", "hero"); label("t10", "$10", "paper", "hero", 4); label("u11", "Under $11 billion", "paper", seed=3); label("m18", "18 months later", "ink", seed=4); label("int1", "Interest", "red", "hero", 3); label("int2", "Interest", "red", "hero", 8)
def s28(S, t):
    """The kitchen again. The line moves up a little, and the tag turns from five to ten."""
    inn = 16 * T0.inn(t); go = -9 * T1.out(t); m = ez(t, 205.0, 1.0); L = mix(.6, 2.8, m); y = -4.0; f = ez(t, 205.05, .6)
    S.camera(Cam(inn + drift(t, 1, .14), go + drift(t, 2, .12) + .3, 18.8 - 1.2 * ez(t, 202.6, 3.8, e=GLIDE), 0, 0, Track((A, 2), (203.2, 0), (206.4, -1))(t), focus=0, ap=.42))
    cover(S, "kitchen", -10, 18.8, 0, 1, tx=9, ty=5, fx=.42, fy=.45, blur=2.5); S.quad(S.white, 0, 0, -9.9, w=90, h=80, tint=(.02, .02, .012), op=.38)
    stack(S, t, [("the ban", "info", 5.4, 202.4), ("never came", "hero", 10.0, 202.75)], 8.8, -3, out=204.2); stack(S, t, [("the limit became", "info", 8.6, 204.45), ("ten dollars", "hero", 9.6, 205.1)], 8.8, -3)
    S.ribbon(tex("red"), pen(-9, 9, L, .2, seed=5), .34, shadow=(.05, -.22, 12, .5)); toaster(S, -.4, y + .5 * m, .8, 6.2, shadow=SOFTSH, floor=0)
    k = math.cos(math.pi * f); q = (2.5, y - .3 + .5 * m); S.ribbon(tex("cord"), sag((1.6, q[1] + 1.9, 1.2), (q[0], q[1] + .75, 1.6), .1), .07); S.quad(tex("t5" if f < .5 else "t10"), *q, 1.7, w=3.0 if f < .5 else 3.7, sx=max(.03, abs(k)), r=(0, 0, -5 + 3 * math.sin(t * 2)), shadow=(.2, -.28, 14, .45, -.4))
    specks(S, 22, (-8, 22, -12, 9), 1, 7, .3, 5, t)
def s29(S, t):
    """A wall socket. The plug comes out, and the toaster goes dark."""
    inn = -9 * T1.inn(t); up = T2.out(t); off = ez(t, 208.55, .5); pull = ez(t, 208.35, .8, e=Bez(.6, 0, .25, 1)); fl = 1 - off
    S.camera(Cam(drift(t, 3, .14), inn + 9 * up + drift(t, 4, .12) + .2, 18.6 - 1.1 * ez(t, 206.8, 3.2, e=GLIDE), 0, 0, Track((B, -1.6), (207.6, 0), (209.9, 1))(t), focus=0, ap=.4))
    S.quad(tex("outlet"), 6.4, 4.4, -5, w=52, tint=(.62 - .16 * off, .58 - .15 * off, .50 - .10 * off)); fall(S, 8, -4.8, 70, 14, .55, up=True)
    stack(S, t, [("something", "info", 6.6, 207.35), ("better", "hero", 9.8, 207.9, dict(key=True)), ("than a toaster", "voice", 8.6, 208.5)], 9.0, -3)
    toaster(S, -1.1, -4.4, .6, 6.0, heat=.75 * fl, shadow=SOFTSH, floor=0, dim=1 - .35 * off); P = (3.0 + 1.4 * pull, -.8 - 5.2 * pull ** 1.6); S.ribbon(tex("cord"), sag((1.7, -5.6, .5), (P[0] + .1, P[1] - 1.9, 1.4), 1.5), .30, shadow=(.1, -.2, 10, .4)); S.quad(tex("plug"), *P, 1.5, h=4.6, r=(0, 0, -6 - 60 * pull), shadow=SH)
    specks(S, 20, (-8, 8, -9, 14), 1, 7, .3, 8, t)
def s30(S, t):
    """Up under the glass ceiling from before. This time nothing holds the money down."""
    inn = 9 * T2.inn(t); go = 9 * T3.out(t); fly = ez(t, 211.75, 1.0, e=GLIDE); o = ez(t, 211.9, .8)
    S.camera(Cam(drift(t, 5, .14), inn + go + .4 + drift(t, 6, .12) + .8 * ez(t, 211, 3, e=GLIDE), 19.0 - 1.6 * ez(t, 210.3, 4, e=GLIDE), 0, 0, Track((C_, 1), (211, -3), (214.1, -9, GLIDE))(t), focus=-1, ap=.42))
    cover(S, "dome", -10, 19, 0, 1, tx=7, ty=5, fx=.5, fy=.5, extra=1.0, tint=(1.0, .95, .84)); S.quad(S.white, 0, 0, -9.9, w=90, h=80, tint=(.012, .016, .015), op=.50 - .18 * o); S.quad(tex("glow"), 0, 1.2, -9.8, w=26, h=16, tint=hexc("#ffe9bd"), op=.55 * o, blend=1)
    for i in range(26):
        a, b, c = (.618 * i) % 1, (.754 * i + .2) % 1, (.382 * i + .5) % 1; u = (t - 210.1 - 1.9 * b) / (2.6 + c)
        if 0 < u < 1: v = u * u * (3 - 2 * u); S.quad(tex("bill"), mix((a - .5) * 13, (a - .5) * 3.4, v), mix(-13, 3.2, v), mix(3.5 * c, -9.4, v), w=4.8, r=(-30 + 50 * math.sin(t * 2.3 + i), 40 * math.sin(t * 1.9 + 2 * i), 50 * (a - .5) + 25 * math.sin(t * 1.4 + i)), op=clamp(u * 8) * clamp((1 - u) * 4), shadow=None)
    S.ribbon(tex("red"), pen(-9, 9, 1.2 + 14 * ez(t, 211.95, .8, e=Bez(.6, 0, .9, .7)), .4, seed=7), .34, shadow=(.05, -.22, 12, .5), b=ez(t, 210.0, .6)) if t < 212.9 else None
    stack(S, t, [("money market", "hero", 11.0, 210.15), ("funds", "voice", 6.0, 210.7)], 8.8, -2.5, out=211.85); stack(S, t, [("no ceiling", "hero", 9.8, 211.95)], 8.8, -2.5, out=212.95); stack(S, t, [("market rates", "hero", 10.8, 213.0, dict(key=True))], 8.8, -2.5)
    specks(S, 26, (-8, 8, -12, 14), 0, 7, .4, 2, t)
def s31(S, t):
    """One real bill for every billion dollars. Eleven, and then seventy-five."""
    inn = 9 * T3.inn(t); go = 16 * T4.out(t); L = -5.2; u = Track((216.95, 11), (218.75, 75, Bez(.4, 0, .25, 1)))(t); a = 11 * ez(t, 214.4, 1.3)
    S.camera(Cam(go + drift(t, 7, .14), inn + .4 + drift(t, 8, .12), 18.8 - 1.0 * ez(t, 215.4, 4.4, e=GLIDE), -2.5, 0, Track((D, -1.4), (215.4, 0), (219.9, 1.2))(t), focus=0, ap=.42))
    S.quad(tex("wallG"), 0, 0, -14, w=70, h=70, tint=(1.0, .98, .86)); glow(S, 0, 5, -13.5, 32, "#ffdf9e", .3); table(S, "marble", L, -14, 5, w=60, tint=(.52, .54, .46))
    pile(S, -2.75, L + .1, .3, a, 4.4, seed=5) if a > 0 else None; pile(S, 2.6, L + .1, .1, u if t > 216.9 else 0.01, 4.4)
    tag(S, "u11", -2.3, L + 2.5, 1.2, 5.2, -3, ez(t, 215.95, .7)); tag(S, "m18", 1.4, L - .75, 2.6, 6.2, 3, ez(t, 217.2, .7))
    stack(S, t, [("they grew", "info", 5.6, 215.2)], 9.3, -3, out=216.9)
    if t > 217.05: stack(S, t, [("more than", "info", 5.4, 217.15)], 9.3, -3); w = text(f"${round(u)}", "hero", 3.4); q = ez(t, 217.1, .35); S.word(w, 0, 5.75, -3, op=q, tint=hexc(CREAM), shadow=(.1, -.16, 20, .65)); line(S, t, "billion", "voice", 5.6, 0, 3.9, -2.9, 218.35)
    specks(S, 22, (-8, 24, -8, 12), 1, 7, .3, 3, t)
def halves(t, y, z, t0):
    """The red line breaks in the middle. Each half swings down from its end and falls."""
    u = max(0, t - t0); out = []
    for s in (-1, 1): n = 60; r = np.linspace(0, 9.5, n); a = min(1.45, 1.1 * u * u * 2.2) ; a = a - .18 * math.sin(u * 8) * math.exp(-u * 2); curl = .12 * r * math.sin(min(1.5, u * 2)); X = s * (9.5 - r * math.cos(a)); Y = y - r * math.sin(a) - .02 * r * r * math.sin(min(1.57, a)) - 6 * max(0, u - 1.0) ** 2; out.append(np.stack([X + 0 * curl, Y, np.full(n, z)], 1))
    return out
def s32(S, t):
    """The street with the two banks. The line over their roofs breaks, the toaster steps aside, and both put up the same word."""
    inn = 16 * T4.inn(t); go = T5.out(t) / T5.k; L = 5.0; a = ez(t, 220.4, 1.4); g = ez(t, 224.4, .9); aside = ez(t, 227.75, .8, e=Bez(.55, 0, .7, .4)); w1 = ez(t, 227.8, .6)
    S.camera(Cam(inn + drift(t, 3, .14), -.2 + drift(t, 4, .12) + .5 * ez(t, 222.6, 1.2), 18.8 - 1.2 * ez(t, 221.2, 3, e=GLIDE) - 1.0 * ez(t, 224.4, 4.5, e=GLIDE) - 9 * go, 0, 0, Track((E, 2), (221.4, 0), (223.0, 0), (223.4, -1.6, SNAP), (225, 0), (229.9, 1))(t), focus=mix(-3, 0, g), ap=.45))
    cover(S, "wall27", -14, 18.8, 0, 3, tx=8, ty=2, fx=.62, fy=.35, extra=1.0, blur=6, tint=(1.08, .92, .66)); glow(S, 0, 5, -13, 34, "#ffcf8a", .32); table(S, "marble", -6.0, -13, 4, w=60, tint=(.58, .51, .41))
    S.quad(tex("bankA"), -3.9, -6.1, -4.4, w=9.6, anchor=(.5, 1), r=(0, 24, 0), shadow=SOFTSH, tint=(1.12, 1.0, .82)); S.quad(tex("bankB"), 3.9, -6.1, -4.0, w=8.6, anchor=(.5, 1), r=(0, -20, 0), shadow=SOFTSH, tint=(1.12, 1.0, .82))
    stack(S, t, [("1986", "hero", 8.8, 220.75)], 9.6, -6, out=222.6); stack(S, t, [("gone", "hero", 8.4, 223.0, dict(key=True))], 9.6, -6, out=224.4); stack(S, t, [("banks could", "info", 7.0, 224.2), ("compete", "hero", 9.8, 224.85), ("at last", "voice", 5.6, 225.6)], 9.6, -6, out=227.6)
    if t < 223.02: S.ribbon(tex("red"), slack(t + 0, L + .3, -2.6, .9), .34, shadow=(.05, -.22, 12, .5))
    elif t < 225.4: [S.ribbon(tex("red"), P, .34, shadow=(.05, -.22, 12, .5)) for P in halves(t, L, -2.6, 223.02)]
    if w1 > 0: S.quad(tex("int1"), -2.75, 4.6 - 5.6 * w1, -1.6, w=4.9, r=(0, 0, -3 + 3 * (1 - w1)), op=clamp(w1 * 3), shadow=(.2, -.28, 14, .45, -.4)); v = ez(t, 227.95, .6); S.quad(tex("int2"), 2.85, 4.4 - 6.2 * v, -1.2, w=4.9, r=(0, 0, 3 - 3 * (1 - v)), op=clamp(v * 3), shadow=(.2, -.28, 14, .45, -.4)); stack(S, t, [("interest", "hero", 10.4, 227.95, dict(key=True))], 9.0, -5.5)
    if g > 0: toaster(S, .1 + 13 * aside, stand(-6.0, 5.2) - 9 * (1 - g), 1.6, 5.2, shadow=SH, floor=.6 * g, r=(0, 0, -10 * aside))
    specks(S, 24, (-9, 24, -8, 9), 0, 7, .35, 4, t)
def play(S, t): (s28 if t < B else s29 if t < C_ else s30 if t < D else s31 if t < E else s32)(S, t)
