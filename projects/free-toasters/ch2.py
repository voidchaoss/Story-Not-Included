"""17 to 52 s. 1933: the closed banks, the blame, the ceiling, Regulation Q."""
from lib import *
A, B, C_, D, E, F = 16.72, 22.98, 32.42, 39.36, 43.92, 51.72
T0, T1, T2, T3, T4, T5 = Through(A, 1.5), Through(B, 1.3), Through(C_, 1.3), Through(D, 1.2), Through(E, 1.3), Through(F, 1.4)
def build():
    label("closed", "Bank closed, 1933", "ink"); label("more1", "More", "paper", "hero"); label("more2", "And more", "paper", "hero", 4); label("three", "3%", "ink", "hero", 9); label("inter", "Interest", "red", "hero", 7); label("savings", "Savings", "paper"); label("wall", "Wall Street, photo 1927", "ink", seed=4)
def s4(S, t):
    """Out of the dark of the slot: the crowd in front of a closed bank."""
    go = 16 * T1.out(t); i = (T0.inn(t) + 1 - T0.k) / (1 - T0.k); d = mix(zoom(6.2, 18.2, i), 16.6, ez(t, 18.4, 4.4, e=GLIDE))
    S.camera(Cam(go + drift(t, 1, .16) - .5 + ez(t, 18.4, 4.4, 0, 1.0, GLIDE), drift(t, 2, .12) - .6 * (1 - i), d, 0, 0, Track((A, 4), (18.4, 0), (22.9, -1.4))(t), focus=-6, ap=.4))
    cover(S, "crowd33", -9, 18, 0, .6, tx=8, ty=.6, fx=.60, fy=.52, extra=1.1); fall(S, 8.6, -8.6, 60, 15, .72, up=True)
    stack(S, t, [("1933", "hero", 8.8, 17.35)], 9.2, -6.5, out=18.45); stack(S, t, [("thousands", "hero", 10.6, 18.62), ("of American banks", "info", 9.6, 19.15), ("failed", "voice", 6.6, 19.95, dict(gap=.15))], 9.2, -6.5, out=21.0)
    stack(S, t, [("they blamed", "info", 7.6, 21.15), ("competition", "hero", 11.8, 21.62, dict(key=True))], 9.0, -6.5)
    tag(S, "closed", -1.4, -3.6, -4.4, 6.8, 3, ez(t, 19.0, .8) - ez(t, 21.0, .6))
    S.quad(tex("crowdL"), -4.3, -6.5, 1.6, w=8.4, blur=3); S.quad(tex("crowdR"), 4.7, -6.9, 2.6, w=9.4, blur=4); S.quad(tex("crowdM"), 13, -7.0, 6.0, w=11, blur=12)
    specks(S, 26, (-9, 24, -9, 9), 0, 7, .3, t=t); S.quad(S.white, 0, 0, 2.7, w=80, h=60, tint=(0, 0, 0), op=1 - ez(t, A - .1, .75))
def s5(S, t):
    """Banks push past each other, each with a louder promise. Then the ground gives way, and the camera goes down to what lay under it."""
    inn = 16 * T1.inn(t); down = ez(t, 29.75, 1.35); out = T2.out(t); lean = ez(t, 27.9, 1.3)
    S.camera(Cam(inn + drift(t, 3, .18), .6 + drift(t, 4, .12) - 25 * down - 9 * out, 18 - .8 * ez(t, 24, 5, e=GLIDE), 0, 0, Track((B, 1.5), (25, 0), (27.9, 0), (29.2, 3.2), (31, 0))(t), focus=-3.5 * (1 - down) - 5 * down, ap=.45))
    cover(S, "wall27", -14, 18, 0, 3, tx=8, ty=2, fx=.4, fy=.4, extra=1.0, blur=5, tint=(.62, .68, .74)); glow(S, 0, 4, -13, 34, "#9db4c0", .16)
    a, b, c = ez(t, 23.1, 1.4), ez(t, 25.55, .95), ez(t, 26.35, .95)
    S.quad(tex("bankA"), mix(-9, -2.6, a), -5.6, -7.5, w=11.6, anchor=(.5, 1), r=(0, 0, 0), shadow=SOFTSH, tint=STEEL, sat=.4); tag(S, "more1", -4.4, 5.3 + .4, -6.9, 4.6, -4, ez(t, 25.7, .6))
    S.quad(tex("bankD"), mix(13, 4.6, b), -6.3, -4.6, w=7.2, anchor=(.2, 1), r=(0, 0, -2.4 * lean), shadow=SOFTSH, tint=STEEL, sat=.4); tag(S, "more2", mix(12, 3.0, b), 3.6, -4.0, 6.0, 4, ez(t, 26.2, .6))
    S.quad(tex("bankB"), .2, mix(-24, -7.6, c), -1.6, w=9.4, anchor=(.6, 1), r=(0, 0, 8.5 * lean), shadow=SOFTSH, tint=STEEL, sat=.4); tag(S, "inter", mix(0, -.4, lean), mix(-14, -1.0, c), -.7, 6.4, -3 + 8.5 * lean, ez(t, 26.6, .6))
    stack(S, t, [("they promised", "info", 8.8, 24.0)], 9.4, -7, out=27.4); stack(S, t, [("bad risks", "voice", 8.2, 28.0)], 8.6, -5.2, out=30.0)
    S.quad(tex("wallK"), 0, -7.4, -9, w=70, h=60, anchor=(.5, 0)); cover(S, "crowd33", -8.9, 17, 0, -25.5, ty=2, fx=.5, fy=.62, op=.34 * ez(t, 30, 1.2), extra=1.0) if t > 29.9 else None
    fall(S, -9.4, -1.0, 60, 5, .9); stack(S, t, [("deeper", "hero", 9.6, 30.75), ("problems", "voice", 8.4, 31.25)], -21.2, -4)
    specks(S, 26, (-10, 10, -34, 9), -2, 7, .35, 7, t)
def s6(S, t):
    """Congress. A page slides in, checking interest is struck out, and the red line is drawn for the first time."""
    inn = -9 * T2.inn(t); q = ez(t, 36.15, 1.4); out = T3.out(t)
    S.camera(Cam(drift(t, 5, .14), inn + 1.2 + drift(t, 6, .12) + .6 * q - 9 * out, 18 - .7 * ez(t, 33.4, 2.6) + .5 * q, 0, 0, Track((C_, -1.6), (34, 0), (39.3, .8))(t), focus=mix(-3, 0, ez(t, 34, 1)), ap=.45))
    S.quad(tex("wallG"), 0, 0, -14, w=50, h=62, tint=(.60, .72, .80)); glow(S, 1, 8, -13.5, 26, "#b9cbd4", .5)
    S.quad(tex("capitol"), 1.2, mix(-19, -10.6, ez(t, 32.2, 1.5)) - 1.5 * q, -8, w=23, anchor=(.5, 1), shadow=SOFTSH, tint=STEEL, sat=.5); fall(S, -8.4, -7.6, 60, 9, .7)
    stack(S, t, [("Congress", "hero", 10.8, 32.72), ("acted", "voice", 6.4, 33.02)], 9.6, -6, out=34.1)
    p = ez(t, 33.7, 1.1); S.quad(tex("doc_act"), mix(0, -.3, p) - 1.4 * q, mix(-22, -2.2, p) - 5.4 * q, -3.2, w=11.6, r=(0, 0, 3 - 5 * p - 3 * q), shadow=SOFTSH)
    stack(S, t, [("interest on checking", "info", 9.6, 34.35), ("banned", "hero", 9.2, 34.62, dict(key=True))], 9.0, -3, out=36.1)
    y = 3.4; u = ez(t, 37.45, .95, e=GLIDE); b = mix(-15, y - 2.62, ez(t, 36.7, 1.35)) - .22 * math.exp(-max(0, t - 38.05) * 5) * (t > 38.05)
    S.quad(tex("bill"), .3, b - 1.5, .6, w=8.8, r=(0, 0, -2.5), shadow=SH); S.quad(tex("bill"), -.4, b - .4, .9, w=8.8, r=(0, 0, 3), shadow=SH); S.quad(tex("bill"), .1, b + .72, 1.2, w=8.8, r=(0, 0, 0), shadow=SH); tag(S, "savings", .2, b - 3.7, 1.7, 5.6, 3, ez(t, 38.15, .6))
    S.ribbon(tex("red"), pen(-8, 8, y, 1.3), .34, b=u, shadow=(.05, -.22, 10, .5)); stack(S, t, [("a ceiling", "hero", 8.6, 37.62)], 7.7, .4)
    specks(S, 20, (-8, 8, -9, 11), 1, 7, .3, 3, t)
def s7(S, t):
    """The printed rule itself. Down the column to its name, up to the number."""
    W = 22.6; H = W * 2649 / 2000; px = lambda fx, fy: ((fx - .5) * W, (.5 - fy) * H); inn = (T3.inn(t)) * 9; up = ez(t, 41.25, 1.15); (ax, ay), (bx, by) = px(.708, .289), px(.712, .222); out = T4.out(t)
    S.camera(Cam(mix(ax, bx, up) + drift(t, 7, .12) + 15 * out, mix(ay - 1.3, by - 2.1, up) + drift(t, 8, .1) - inn * -1, mix(zoom(17, 13.4, ez(t, D, 1.6)), 14.6, up), 0, 0, Track((D, -3), (40.8, -1), (43.9, .5))(t), focus=0, ap=.35))
    S.quad(tex("wallG"), 0, 0, -6, w=90, h=90, tint=(.6, .72, .8)); S.quad(tex("doc_frb"), 0, 0, 0, w=W, shadow=SOFTSH)
    x0, y0 = px(.545, .3005); x1, _ = px(.852, 0); S.ribbon(tex("red"), pen(x0, x1, y0, .02, wob=.03), .17, b=ez(t, 40.3, .75, e=GLIDE), op=.95)
    x0, y0 = px(.497, .2405); x1, _ = px(.80, 0); S.ribbon(tex("red"), pen(x0, x1, y0, .02, wob=.03, seed=4), .17, b=ez(t, 41.95, .8, e=GLIDE), op=.95)
    tag(S, "three", bx, by - 4.3, 1.0, 5.4, -4, ez(t, 42.4, .6), 2.2)
    specks(S, 14, (ax - 7, ax + 7, ay - 9, by + 9), 1, 6, .25, 3, t)
def s8(S, t):
    """Wall Street in the twenties. The words of the regulator climb with the walls."""
    inn = 15 * T4.inn(t); up = T5.out(t); rise_ = ez(t, 45.0, 6.6, e=GLIDE)
    S.camera(Cam(inn + drift(t, 9, .16), -1.2 + 2.4 * rise_ + drift(t, 10, .12) + 11 * up, 18.4 - 1.0 * rise_, 5 * up, 0, Track((E, 2), (45.6, 0), (51.7, -1))(t), focus=-3, ap=.4))
    cover(S, "wall27", -10, 18.4, 0, 1.5, tx=2, ty=7, fx=.42, fy=.5, extra=1.05); S.quad(S.white, 0, 0, -9.9, w=80, h=80, tint=(.01, .014, .02), op=.30 + .28 * ez(t, 46.2, .8))
    fall(S, 9.6, -9.8, 90, 24, .62, up=True); tag(S, "wall", -.3, -4.6, -.8, 7.4, 2, ez(t, 44.4, .8) - ez(t, 46.4, .6))
    stack(S, t, [("New York's", "info", 5.6, 44.1), ("bank regulator", "info", 8.4, 44.35), ("Joseph Broderick", "voice", 10.2, 44.7), ("1934", "info", 3.0, 45.2)], 8.8, -3, out=46.4)
    stack(S, t, [("\u201cwe want", "info", 5.2, 46.6), ("no competition", "hero", 11.2, 46.95, dict(key=True)), ("on the basis of", "info", 7.2, 48.0), ("interest rates", "hero", 10.6, 48.55), ("again.\u201d", "voice", 6.6, 50.0)], 8.3, -3)
    S.quad(tex("crowdR"), 4.6, -9.6 - 1.5 * rise_, 4.5, w=8, blur=9); specks(S, 26, (-9, 9, -9, 14), 0, 7, .3, 2, t)
def play(S, t): (s4 if t < B else s5 if t < C_ else s6 if t < D else s7 if t < E else s8)(S, t)
