"""94 to 120 s. The free Cadillac, and what it cost."""
from lib import *
A, B, C_, D = 94.42, 102.86, 112.02, 119.42
T0, T1, T2, T3 = Through(A, 1.3), Through(B, 1.2), Through(C_, 1.2), Through(D, 1.3)
def build():
    label("free", "Free", "red", "hero", 2); label("bought", "Bought", "ink", "hero", 5); label("pl", " ", "ink"); label("carp", "The car", "paper", seed=4); label("lost", "Interest lost", "paper", seed=8); label("time", "Time, February 1971", "ink", seed=2); label("deville", "Sedan de Ville, not the original car", "ink", seed=6)
PLATE = (0, -5.52)
def car(S, x, y, z, w, dim=1., lights=0.): S.quad(tex("blob"), x, y - .205 * w, z - .1, w=1.12 * w, h=.16 * w, op=.8); S.quad(tex("car"), x, y, z, w=w, tint=(dim, dim, dim * 1.02)); k = w / 11.6; S.quad(S.white, x, y - 1.95 * k, z + .01, w=2.3 * k, h=1.45 * k, tint=(.02, .02, .022)); [S.quad(tex("glow"), x + a * k, y + .25 * k, z + .3, w=(2.6 + 4 * lights) * k, tint=hexc("#ffe9b8"), op=.55 * lights, blend=1) for a in (-4.65, -2.8, 3.23, 5.04)] if lights else None
def street(S, x=0, blur=0., dim=0.):
    """The marquee on State Street, and wet asphalt in front of it that takes its light."""
    S.quad(tex("chicago"), x, 4.1, -10, w=32, blur=blur); S.quad(tex("wallK"), 0, -6.1, -3, w=60, h=15, r=(-90, 0, 0)); S.quad(tex("wallK"), 0, -6.1, 4.4, w=60, h=16, anchor=(.5, 0))
    S.quad(tex("glow"), x, -6.05, -4.6, w=30, h=15, r=(-90, 0, 0), tint=hexc("#ff9a45"), op=.5 * (1 - .7 * min(1, dim)) * (1 + .06 * math.sin(blur + dim)), blend=1); S.quad(S.white, 0, 0, -9.4, w=90, h=80, tint=(.008, .008, .016), op=.62 * dim) if dim > 0 else None
def s15(S, t):
    """State Street at night. The car rolls up under the sign, wearing its price: free."""
    i = (T0.inn(t) + 1 - T0.k) / (1 - T0.k); dark = ez(t, 98.5, .9); go = T1.out(t); r = ez(t, 95.0, 2.0)
    S.camera(Cam(drift(t, 1, .16) + 15 * go + Track((94.6, -3.4), (97.6, 0, GLIDE))(t), .5 * (1 - i) + drift(t, 2, .12) + .2, zoom(31, 19.2, i) - 1.4 * ez(t, 97.0, 6, e=GLIDE), 0, 0, Track((A, -2), (96, 0), (102.8, 1.2))(t), focus=mix(-9, 0, ez(t, 95.6, 1.2)), ap=.4))
    on = Track((96.28, 0), (96.36, .7), (96.42, .25), (96.52, 1, SNAP))(t); last = ez(t, 100.9, .8); d = max(1.25 * (1 - on), dark + .3 * last); street(S, 0, 5 * dark + 4 * last + 3 * (1 - on), d); far = 1 - ez(t, 94.5, .8)
    if far > 0: q = tex("chicago"); fall(S, 4.1 + 16 * q.ch / q.cw - 4.2, -9.3, 90, 9, .84 * far, up=True)      # the picture ends in the night sky while the camera is still far away
    stack(S, t, [("1971", "hero", 8.8, 94.85)], 8.6, -4, x=-1.9, out=96.2)
    car(S, 0, mix(-3.4, -3.4, r), mix(-7.5, 0, r), 11.4, .92, .55); u = ez(t, 97.15, .5); tag(S, "free", 0, -5.35, .4, 4.6 * (1.5 - .5 * u), -4, u, -1.5); tag(S, "deville", 0, -7.35, .5, 8.2, 1.5, ez(t, 97.6, .7), .8)
    stack(S, t, [("just leave", "info", 6.0, 98.65), ("$25,000", "hero", 10.0, 98.95), ("for five years", "info", 7.8, 100.05), ("and earn", "info", 5.0, 101.2), ("nothing", "voice", 8.4, 101.55, dict(key=True, gap=.25))], 9.2, -3, out=None)
    specks(S, 26, (-8, 24, -8, 9), 1, 7, .3, 3, t)
def s16(S, t):
    """The sum. The pile of lost interest grows until it stands higher than the car."""
    inn = 15 * T1.inn(t); o = T2.out(t) / T2.k; u = Track((104.95, 0), (108.55, 1, Bez(.35, 0, .3, 1)))(t); L = -5.0; more = ez(t, 109.2, .8); N = 62 * u; top = L + .2 + .115 * 62
    S.camera(Cam(inn + drift(t, 4, .14) + .25 * more, .6 + drift(t, 5, .12) + .5 * more, zoom(mix(18.8, 17.2, ez(t, 104.6, 4, e=GLIDE)) - 1.2 * more, 6.5, o), -2.5, 0, Track((B, 2), (104.4, 0), (112, -.8))(t), focus=0, ap=.4))
    S.quad(tex("wallG"), 0, 0, -14, w=70, h=62, tint=(.9, .95, .9)); glow(S, 0, 4, -13.5, 30, "#e7d3a0", .22); table(S, "marble", L, -14, 5, w=60, tint=(.42, .46, .40))
    stack(S, t, [("Time magazine", "info", 8.2, 103.1), ("did the math", "voice", 8.6, 103.6)], 9.0, -4, out=104.8)
    a = ez(t, 102.0, 1.6); blob(S, -1.9, L + .15, -3.1, 9 * a, 1.6, .7); S.quad(tex("eldo"), mix(-16, -1.9, a), L - .05, -3, w=8.0, anchor=(.5, 1)); pile(S, 2.5, L + .12, .4, N, 3.9) if u > 0 else None
    y = L + .2 + .115 * 62 * 7000 / 7187 * 1.0; S.ribbon(tex("red"), pen(-9, 9, y - .3, 1.2, seed=3), .24, b=ez(t, 104.4, .9, e=GLIDE), shadow=(.04, -.18, 10, .5)); tag(S, "carp", -1.9, y + .35, 1.5, 3.6, -3, ez(t, 104.8, .6))
    if t > 104.85: v = round(7187 * u); w = text(f"${v:,}", "hero", 2.75); stack(S, t, [("interest lost", "info", 6.6, 104.95)], 9.0, -3); S.word(w, 0, 5.5, -3, op=ez(t, 104.95, .3), tint=hexc(CREAM), shadow=(.1, -.16, 20, .65))
    if more > 0: line(S, t, "+ $187", "hero", 3.2, 2.7, y + 1.0, 1.6, 109.75, key=True)
    tag(S, "time", 0, -6.6, 3, 6.4, 2, ez(t, 105.6, .7) - more); specks(S, 20, (-8, 22, -8, 9), 1, 7, .3, 5, t)
def s17(S, t):
    """Two people said yes. The label comes off."""
    i = (T2.inn(t) + 1 - T2.k) / (1 - T2.k); go = 16 * T3.out(t); off = ez(t, 114.75, .85, e=Bez(.5, 0, .8, .6)); on = ez(t, 116.2, .42)
    S.camera(Cam(go + drift(t, 7, .14), .2 + drift(t, 8, .12), zoom(6.5, 18.8, i) - 1.2 * ez(t, 114, 5, e=GLIDE), 0, 0, Track((C_, -2), (114, 0), (119.4, 1))(t), focus=0, ap=.4))
    street(S, 0, 5, 1.32)
    stack(S, t, [("two people", "hero", 9.8, 112.6), ("said yes", "voice", 6.8, 113.35)], 8.8, -3, out=114.6)
    stack(S, t, [("with their own", "info", 8.2, 117.0), ("interest", "voice", 9.2, 117.5, dict(key=True))], 8.6, -3)
    car(S, 0, -3.4 - .06 * on * math.exp(-max(0, t - 116.6) * 6) * math.sin((t - 116.6) * 30), 0, 11.4, .92, .55)
    if off < .98: S.quad(tex("free"), 1.2 * off, -5.35 - 9 * off, .4 + 2 * off, w=4.6, r=(50 * off, 0, -4 - 70 * off), shadow=(.2, -.28, 14, .45, -.4))
    if on > 0: S.quad(tex("bought"), 0, -5.3, .5 + 5 * (1 - on), w=5.4, r=(0, 0, 4 + 8 * (1 - on)), op=clamp(on * 3), shadow=(.2, -.28, 14, .5, -.4))
    specks(S, 24, (-8, 24, -8, 9), 1, 7, .3, 8, t)
def play(S, t): (s15 if t < B else s16 if t < C_ else s17)(S, t)
