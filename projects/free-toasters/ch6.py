"""120 to 165 s. What it did to ordinary savers, and the warning sign."""
from lib import *
A, B, C_, D, E, F = 119.42, 129.52, 140.86, 149.36, 159.72, 164.40
T0, T1, T2, T3, T4, T5 = Through(A, 1.3), Through(B, 1.3), Through(C_, 1.3), Through(D, 1.3), Through(E, 1.3), Through(F, 1.4)
def build():
    label("p500", "$500", "paper", "hero"); label("lmax", "Highest legal rate", "ink"); label("p10k", "$10,000", "paper", "hero", 4); label("q500", "$500", "paper", "hero", 6); label("s81", "Another seniors' group, 1981", "ink", seed=3); label("s72", "Congressman Wright Patman, 1972", "ink", seed=3)
    cutbill("bill87", .87)
def s18(S, t):
    """A kitchen counter at home. Five hundred dollars, and the best rate the law allowed."""
    inn = 16 * T0.inn(t); go = T1.out(t); p = ez(t, 123.3, 1.4)
    S.camera(Cam(inn + drift(t, 1, .14), -9 * go + mix(.8, -.4, p) + drift(t, 2, .12), 18.8 - 1.4 * ez(t, 120.4, 8, e=GLIDE) - .6 * p, 0, 0, Track((A, 2), (121.4, 0), (129.5, -1))(t), focus=mix(-7, 0, p), ap=.45))
    cover(S, "tellers2", -8, 18.6, 0, -.8, tx=8, ty=4, fx=.36, fy=.55, extra=1.0, tint=(.72, .80, .88)); fall(S, -8.2, -7, 60, 9, .55)
    stack(S, t, [("for savers", "info", 6.8, 120.45), ("getting worse", "voice", 10.0, 121.9)], 8.9, -3, out=123.6); stack(S, t, [("1967", "hero", 8.0, 126.2)], 8.2, -3)
    for i in range(5): u = ez(t, 123.75 + .1 * i, .85); S.quad(tex("bill"), mix(12, -1.0 + .5 * i, u), -4.8 + .5 * i - .06 * (i - 2) ** 2, -.8 + .15 * i, w=7.8, r=(0, 0, 20 - 10 * i - 20 * (1 - u)), shadow=SH, sat=.7) if u > 0 else None
    tag(S, "p500", .4, -1.0, 1.2, 4.8, -4, ez(t, 124.1, .6)); tag(S, "lmax", -.2, -6.0, 1.5, 8.0, 3, ez(t, 127.6, .7)); specks(S, 22, (-8, 24, -12, 9), 1, 7, .3, 5, t)
def s19(S, t):
    """The same money, eleven years later, in a supermarket. It grew. The prices grew more."""
    inn = -9 * T1.inn(t); go = 16 * T2.out(t); d = zoom(19.5, 15.2, ez(t, 133.4, 1.8)); cut = ez(t, 138.05, 1.0, e=Bez(.55, 0, .8, .7)); p = ez(t, 135.9, 1.0)
    S.camera(Cam(go + drift(t, 3, .14), -inn * -1 + .4 + drift(t, 4, .12), d - .8 * ez(t, 136, 5, e=GLIDE), 0, 0, Track((B, -2), (131.4, 0), (134, 0), (135.2, 1.2), (140.8, -1))(t), focus=mix(-1, 0, p), ap=.4))
    cover(S, "aisle76", -11, 19, 0, 1.0, tx=8, ty=5, fx=.50, fy=.52, extra=1.0, blur=3.5 * p); S.quad(S.white, 0, 0, -10.9, w=90, h=80, tint=(.012, .018, .024), op=.34 + .22 * p)
    v = Track((129.9, 500), (132.9, 869, GLIDE))(t); a = ez(t, 129.75, .6) - ez(t, 133.7, .5)
    if a > .01: stack(S, t, [("by 1978, almost", "info", 8.8, 129.85)], 8.9, -3, out=133.7); S.word(text(f"${v if v < 868.5 else 870:,.0f}", "hero", 3.7), 0, 4.6, -3, tint=hexc(CREAM), op=a, blur=(1 - a) * 14, shadow=(.1, -.16, 20, .65))
    stack(S, t, [("but prices", "info", 6.6, 134.1), ("doubled", "hero", 9.6, 134.7, dict(key=True))], 8.9, -3, out=136.2)
    stack(S, t, [("your savings now buy", "info", 9.2, 136.4), ("13% less", "hero", 9.4, 137.35, dict(key=True))], 8.3, -3)
    b = ez(t, 129.6, 1.1); y = -3.0 + .2 * math.sin(t * .9); w = 9.4; r = (0, 0, -3 + drift(t, 9, 1.2)); q = dict(w=w, r=r, shadow=SH, sat=.75); S.quad(tex("bill87L"), 0, y - 10 * (1 - b), .4, **q); S.quad(tex("bill87R"), .9 * cut, y - 10 * (1 - b) - 9 * cut * cut, .4 + 1.5 * cut, **{**q, "r": (30 * cut, 0, r[2] - 34 * cut)})
    specks(S, 24, (-8, 24, -14, 9), 1, 7, .3, 7, t)
def s20(S, t):
    """Two doors. Ten thousand dollars opens the vault. Five hundred gets a toaster."""
    inn = 16 * T2.inn(t); m = ez(t, 145.35, 1.35); go = -(T3.out(t)) * 9; op = ez(t, 141.6, 2.6, e=GLIDE); X2 = 26.; L = -4.6
    S.camera(Cam(inn + drift(t, 5, .14) + X2 * m, drift(t, 6, .12) + .3 + go, 20.4 - 4.4 * ez(t, 141.2, 4.4, e=GLIDE) * (1 - m) - 2.4 * m - .9 * ez(t, 146.5, 3, e=GLIDE), 0, 0, Track((C_, 2), (142.6, 0), (145.4, 0), (146.1, -1.6), (147.2, 0))(t), focus=-1, ap=.4))
    S.quad(tex("vault"), 1.2, -.6, -7, w=26.5); S.quad(tex("vault"), 1.2 - 26.45, -.6, -7, w=26.5, flip=True) if t < 142.4 else None; S.quad(tex("glow"), 5.0, .2, -6.9, w=9, h=17, tint=hexc("#ffe2a6"), op=.62 * op, blend=1)
    S.quad(tex("wallK"), X2 + 6, 0, -9, w=34, h=50); glow(S, X2, 0, -8.8, 18, "#8fa1a8", .16); table(S, "marble", L, -9, 4, w=30, x=X2 + 4, tint=(.42, .46, .48))
    stack(S, t, [("market rates", "hero", 10.8, 144.35)], 8.8, -4, out=146.0); tag(S, "p10k", -1.0, -4.9, .6, 7.2, -4, ez(t, 141.75, .7))
    stack(S, t, [("a toaster", "hero", 9.6, 147.55)], 8.6, -4, x=X2 + .1); u = ez(t, 146.9, .8); toaster(S, X2 + .1, stand(L, 5.0) + 10 * (1 - u) ** 2, 0, 5.0, (popup(t, 147.75), popup(t, 147.8)), shadow=None, dim=.86, floor=.6 * u); tag(S, "q500", X2 - .4, -6.1, 2.0, 5.0, 3, ez(t, 146.05, .6))
    S.quad(tex("vaultdoor"), 15.4, -2.5, 4.2, h=24, blur=9, tint=(.5, .5, .5)); specks(S, 24, (-8, 34, -8, 9), 1, 7, .3, 9, t)
def s21(S, t):
    """Older Americans at a table, making signs. Down to the white sheet, and the sheet becomes the warning."""
    inn = -9 * T3.inn(t); p = ez(t, 152.75, 1.6); go = 16 * T4.out(t); k = ez(t, 156.2, .9)
    S.camera(Cam(go + drift(t, 7, .14) + mix(0, .1, p), inn + drift(t, 8, .12) + mix(1.6, -1.4, p), mix(19.6, 17.0, p) - .8 * ez(t, 155, 5, e=GLIDE), 0, 0, Track((D, -1.6), (151, 0), (152.8, 0), (154.6, -2), (156.4, 0), (159.7, .8))(t), focus=mix(-7, 0, k), ap=.42))
    cover(S, "seniors", -7, 19.6, 0, 0, tx=7, ty=5.6, fx=.5, fy=.5, extra=1.02); S.quad(S.white, 0, 0, -6.9, w=90, h=80, tint=(.02, .016, .01), op=.10 + .55 * k); fall(S, 8.6, -6.8, 60, 12, .75, up=True) if 0 else None
    S.quad(S.white, 0, 9.2, -6.6, w=40, h=9.6, tint=(.03, .026, .02), op=.55 * (ez(t, 149.9, .7) - ez(t, 153.0, .8))) if 0 else None
    fall(S, 9.6, -6.6, 60, 14, .8 * (1 - p), up=True)
    stack(S, t, [("the gray", "hero", 8.6, 150.05), ("panthers", "hero", 9.8, 150.45)], 11.0, -4, out=153.0); tag(S, "s81", .1, -5.0, .8, 8.8, -2, ez(t, 151.0, .7) - ez(t, 153.2, .6))
    u = ez(t, 153.9, 1.2); S.quad(tex("wallC"), .1, mix(-21, .5, u), 0, w=10.0, h=10.6, r=(0, 0, mix(-10, -2, u)), shadow=SOFTSH) if u > 0 else None
    for a, b, c, d in ((-1, 1, 0, 0), (-1, 1, 1, 1), (-1, -1, 0, 1), (1, 1, 0, 1)): pass
    if u > 0: M = rot(0, 0, mix(-10, -2, u)); y0 = mix(-21, .5, u); Q = [(-4.5, 4.8), (4.5, 4.8), (4.5, -4.8), (-4.5, -4.8), (-4.5, 4.8)]; P = np.concatenate([np.linspace(Q[i], Q[i + 1], 24, endpoint=False) for i in range(4)] + [np.array([Q[4]])]); P = np.c_[P, np.full(len(P), .05)] @ M.T + (.1, y0, 0); S.ribbon(tex("red"), P, .30, b=ez(t, 154.9, 1.2, e=GLIDE))
    stack(S, t, [("warning", "hero", 8.0, 155.75, dict(key=True)), ("saving may be", "info", 7.2, 157.2), ("hazardous", "hero", 8.0, 157.7), ("to your wealth", "voice", 8.0, 158.2, dict(gap=.45))], 4.75, .3, on="light")
    specks(S, 22, (-8, 24, -9, 9), 1, 7, .3, 3, t)
def s22(S, t):
    """Back in the committee room of the first shot: the same lawyer, the same four toasters."""
    inn = 16 * T4.inn(t); go = T5.out(t)
    S.camera(Cam(inn + drift(t, 1, .16), drift(t, 2, .12) - 9 * go, 18.2 - 1.6 * ez(t, 160, 4.4, e=GLIDE), 0, 0, Track((E, 2), (161.4, 0), (164.4, -.8))(t), focus=-.6, ap=.45))
    cover(S, "hear72", -9, 18, 0, 1.4, tx=8, ty=5, fx=.36, fy=.42, extra=1.0); fall(S, -9.5, -8.5, 60, 13, .75); fall(S, 8.4, -8.4, 60, 19, .8, up=True)
    blob(S, 0, 5.1, -6.3, 17, 6.5, .8 * ez(t, 162.1, .7))
    stack(S, t, [("their lawyer", "info", 7.0, 160.25), ("same man", "hero", 9.6, 161.05), ("same toasters", "voice", 9.0, 162.3, dict(key=True))], 9.6, -6)
    S.quad(tex("patman"), 5.6, -1.2, -4.6, h=12.5, shadow=SOFTSH); tag(S, "s72", -1.15, 2.75, -4.7, 7.8, -2, ez(t, 160.45, .7), .8); S.quad(tex("toB"), -4.7, -2.5, -2.6, w=3.5, r=(0, 0, 4), shadow=SH); toaster(S, 3.0, -2.6, -1.6, 4.6, (popup(t, 162.75), popup(t, 162.8)), kind="toG", flip=True)
    toaster(S, -1.0, -3.6, .3, 5.4, (popup(t, 162.55), popup(t, 162.6)), kind="toA"); toaster(S, 3.4, -6.6, 2.2, 5.0, (popup(t, 162.95), popup(t, 163.0)), kind="toO", flip=True); specks(S, 24, (-8, 24, -12, 9), 0, 7, .3, t=t)
def play(S, t): (s18 if t < B else s19 if t < C_ else s20 if t < D else s21 if t < E else s22)(S, t)
