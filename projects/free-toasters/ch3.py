"""52 to 74 s. The ceiling that nobody touched, the day it was broken, two banks on one street, the gifts."""
from lib import *
A, B, C_, D = 51.72, 60.26, 66.52, 73.42
T0, T1, T2, T3 = Through(A, 1.4), Through(B, 1.3), Through(C_, 1.3), Through(D, 1.3)
BILLS = [(1939, .023), (1940, .014), (1941, .103), (1942, .326), (1943, .373), (1944, .375), (1945, .375), (1946, .375), (1947, .594), (1948, 1.040), (1949, 1.102), (1950, 1.218), (1951, 1.552), (1952, 1.766), (1953, 1.931), (1954, .953), (1955, 1.753), (1956, 2.658), (1957, 3.267), (1958, 1.839), (1959, 3.405), (1960, 2.928), (1961, 2.378), (1962, 2.778), (1963, 3.157), (1964, 3.549), (1965, 3.954), (1966, 4.881), (1967, 4.321), (1968, 5.339), (1969, 6.677)]      # 3-month Treasury bills, yearly average (research.md)
CEIL = [(1933.8, 3), (1935.1, 3), (1935.1, 2.5), (1957, 2.5), (1957, 3), (1962, 3), (1962, 4), (1970, 4)]                               # highest rate on savings (research.md)
X = lambda yr: -4.6 + (yr - 1933) / 36.8 * 9.0
Y = lambda p: -4.9 + p * 1.36
def path(P, z): return np.array([[X(a), Y(b), z] for a, b in P], "f8")
def build():
    label("lceil", "The ceiling", "red"); label("lmark", "Market rates", "paper", seed=3); label("max1", "Legal maximum", "paper"); label("max2", "Legal maximum", "paper", seed=6)
def s9(S, t):
    """A real glass ceiling, and on it the two rates: what banks could pay, and what money was worth."""
    inn = -11 * T0.inn(t); go = 16 * T1.out(t); br = ez(t, 58.35, .9); k = math.exp(-max(0, t - 58.75) * 4) * math.sin((t - 58.75) * 38) * .16 * (t > 58.75)
    S.camera(Cam(go + drift(t, 1, .14) + k, inn * 1 + .3 + drift(t, 2, .12) + 1.0 * ez(t, 56.9, 2.4), 18.6 - .9 * ez(t, 52.4, 4.5, e=GLIDE) - .9 * br, 0, 0, Track((A, -5), (53.6, 0), (57, .6), (59.4, -1.6), (60.3, -1))(t) + k * 4, focus=-1, ap=.4))
    cover(S, "dome", -10, 18.6, 0, 1, tx=8, ty=3, fx=.5, fy=.5, extra=1.0); S.quad(S.white, 0, 0, -9.9, w=90, h=80, tint=(.012, .016, .015), op=.62)
    e = 53.0 + (t - 53.0); yrs = Track((52.3, 1933.8), (55.9, 1953, GLIDE), (57.2, 1957, GLIDE), (59.3, 1969.2, Bez(.5, 0, .35, 1)))(t)
    def upto(P, z):
        Q = [p for p in P if p[0] <= yrs]; n = next((p for p in P if p[0] > yrs), None)
        if Q and n and n[0] > Q[-1][0]: f = (yrs - Q[-1][0]) / (n[0] - Q[-1][0]); Q = Q + [(yrs, mix(Q[-1][1], n[1], f))]
        return path(Q, z) if len(Q) > 1 else None
    for yr in (1935, 1945, 1955, 1965): S.quad(S.white, X(yr), Y(0) - .2, -1.2, w=.035, h=.4, op=.7 * ez(t, 52.4, .8)); line(S, t, str(yr), "mono", 1.75, X(yr), Y(0) - 1.1, -1.2, 52.5 + .12 * (yr - 1935) / 10)
    S.quad(S.white, 0, Y(0), -1.2, w=9.7, h=.045, op=.6 * ez(t, 52.3, .9))
    R, M = upto(CEIL, -.6), upto(BILLS, -.3)
    if R is not None: S.ribbon(tex("red"), R, .30, shadow=(.05, -.16, 9, .6))
    if M is not None: S.ribbon(tex("cream"), curve(M, 260) if len(M) > 3 else M, .25, shadow=(.06, -.18, 10, .7)); S.quad(tex("glow"), *M[-1], w=1.5, tint=hexc(CREAM), op=.8, blend=1)
    tag(S, "lceil", -2.4, Y(3) + .75, .5, 4.6, -2, ez(t, 53.0, .7) - ez(t, 59.9, .5)); tag(S, "lmark", .3, Y(.95) - .75, .6, 4.8, 3, ez(t, 54.45, .7) - ez(t, 57.2, .5))
    if yrs > 1962: h = path([(1969.5, 4)], 0)[0]; line(S, t, "4%", "mono", 1.25, h[0] - .55, h[1] - 1.05, .3, 58.6); line(S, t, "6.7%", "mono", 2.2, h[0] - 2.1, Y(6.68) - .5, .3, 59.0)
    stack(S, t, [("for decades", "info", 7.6, 52.15), ("hardly mattered", "voice", 10.2, 53.2)], 9.0, -2.5, out=56.8); stack(S, t, [("the sixties", "info", 7.2, 57.2), ("broke through", "hero", 10.6, 58.55, dict(key=True))], 9.6, -2.5)
    specks(S, 24, (-8, 24, -9, 10), 0, 7, .35, 2, t)
def s10(S, t):
    """Two banks face to face. The same number over both doors, the red line over both roofs. A penny tries to get past it."""
    inn = 16 * T1.inn(t); o = T2.out(t) / T2.k; L = 5.0
    S.camera(Cam(inn + drift(t, 3, .14), -.2 + drift(t, 4, .12) - 1.2 * ez(t, 64.6, 1.2) * -1, zoom(18.6, 7.4, o) - .9 * ez(t, 61.6, 4, e=GLIDE) * (1 - o), 0, 0, Track((B, 2), (61.8, 0), (66.5, -1))(t), focus=-3 + 3.4 * ez(t, 64.6, .9), ap=.45))
    cover(S, "wall27", -14, 18.6, 0, 3, tx=8, ty=2, fx=.62, fy=.35, extra=1.0, blur=6, tint=(1.0, .82, .58)); glow(S, 0, 5, -13, 34, "#ffcf8a", .25); table(S, "marble", -6.0, -13, 4, w=60, tint=(.50, .44, .36))
    a, b = ez(t, 60.3, 1.3), ez(t, 60.65, 1.3)
    S.quad(tex("bankA"), mix(-13, -3.9, a), -6.1, -4.4, w=9.6, anchor=(.5, 1), r=(0, 24, 0), shadow=SOFTSH, tint=(1.05, .94, .78)); S.quad(tex("bankB"), mix(14, 3.9, b), -6.1, -4.0, w=8.6, anchor=(.5, 1), r=(0, -20, 0), shadow=SOFTSH, tint=(1.05, .94, .78))
    stack(S, t, [("two banks", "hero", 9.2, 60.75), ("one street", "info", 7.4, 61.5)], 9.6, -6, out=62.7)
    tag(S, "max1", -2.75, -1.6, -1.4, 4.7, -4, ez(t, 63.0, .7)); tag(S, "max2", 2.75, -2.9, -1.0, 4.7, 3, ez(t, 63.3, .7))
    S.ribbon(tex("red"), pen(-9, 9, L, -2.6, seed=2), .32, b=ez(t, 63.25, .9, e=GLIDE), shadow=(.05, -.22, 12, .5)); stack(S, t, [("not a penny", "hero", 9.0, 65.25), ("more", "voice", 4.6, 65.8)], 9.2, -3)
    j = ez(t, 64.75, .62, 0, 1, Bez(.15, .6, .5, 1)) - ez(t, 65.37, .75, 0, 1, Bez(.6, 0, .9, .6)); q = (t - 64.75) * 330
    if 64.7 < t: S.quad(tex("coin"), .1 + .25 * (t - 64.7), mix(-7.6, L - .95, j) - 10 * ez(t, 66.1, .5, e=Bez(.5, 0, 1, .7)), .5, w=2.7, r=(0, 0, q * .12 * (t < 66.2) + 8), sy=.45 + .55 * abs(math.cos(math.radians(q))), shadow=SH)
    specks(S, 24, (-9, 24, -8, 9), 0, 7, .35, 4, t)
ITEMS = (("umbrellas", 68.42, "umb"), ("luggage", 69.38, "case"), ("television", 70.2, "tv"), ("toasters", 71.92, "toA"))
def s11(S, t):
    """The bank counter fills up: umbrella, luggage, television, toaster."""
    inn = -(T2.inn(t)) / (1 - T2.k); L = -4.7; go = T3.out(t)
    S.camera(Cam(drift(t, 5, .14) + .5 * ez(t, 69, 3) + 16 * go, 1.0 + drift(t, 6, .1), zoom(17.4, 27, inn) + .8 * ez(t, 69, 3), -5, Track((C_, -4), (69, 0), (73, 1.4))(t), Track((C_, -2), (68, 0), (73.4, 1.2))(t), focus=-1, ap=.45))
    S.quad(tex("teller"), .2, L, -8, w=36, anchor=(.5, .474)); glow(S, 0, 4, -7.8, 18, "#ffd9a0", .2); table(S, "marble", L, -8, 3.4, w=34)
    stack(S, t, [("so what can", "info", 8.0, 66.85), ("they offer?", "voice", 9.4, 67.2)], 9.0, -5.5, out=68.35)
    for i, (w, t0, _) in enumerate(ITEMS): n = ITEMS[i + 1][1] if i < 3 else None; stack(S, t, [(w, "hero", (10.4, 9.0, 10.6, 10.2)[i], t0 - .05, dict(key=i == 3))], 8.8, -5.5, out=n and n - .28)
    u = ez(t, 68.25, .75); o_ = ez(t, 68.3, .9); S.quad(tex("umb"), mix(-12, -2.6, u), mix(4, .9, u), -3.2, w=7.6 * (.25 + .75 * o_), r=(0, 0, 18 - 30 * u), sx=.3 + .7 * o_, shadow=SOFTSH)
    u = ez(t, 69.2, .7); blob(S, 3.4, L + .1, -2.4, 6 * u, 1.4, .55); S.quad(tex("case"), 3.2, L + 7.2 * (1 - u) * (1 + u) - .1, -2.3, w=3.7, anchor=(.5, 1), r=(0, 0, -12 * (1 - u)), op=clamp(u * 4)); S.quad(tex("hatbox"), 5.2, L + 9 * (1 - ez(t, 69.42, .7)), -3.4, w=3.7, anchor=(.5, 1), op=clamp(4 * ez(t, 69.42, .7)))
    u = ez(t, 70.0, .8); blob(S, -2.7, L - .1, -.8, 7 * u, 1.5, .6); S.quad(tex("tvset"), mix(-14, -2.7, u), L - .05, -.9, w=5.6, anchor=(.5, 1), r=(0, 0, 5 * (1 - u))); S.quad(tex("glow"), mix(-14, -3.0, u), L + 2.0, -.85, w=5.6, h=4.2, tint=hexc("#bcd4ff"), op=.6 * ez(t, 70.75, .4) * (.85 + .15 * math.sin(t * 31)), blend=1)
    u = ez(t, 71.42, .72); toaster(S, 1.5, stand(L - .1, 5.4) + 13 * (1 - u) * (1 - u), 1.3, 5.4, (popup(t, 72.12), popup(t, 72.18)), shadow=None, r=(0, 0, 8 * (1 - u)), floor=.6 * u)
    specks(S, 22, (-8, 24, -8, 9), 1, 7, .3, 6, t)
def play(S, t): (s9 if t < B else s10 if t < C_ else s11)(S, t)
