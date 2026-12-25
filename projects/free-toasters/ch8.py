"""180 to 202 s. The senator, the toy dog, and the joke that told the truth."""
from lib import *
A, B, C_, D = 179.92, 189.76, 196.52, 201.92
T0, T1, T2, T3 = Through(A, 1.3), Through(B, 1.2), Through(C_, 1.2), Through(D, 1.3)
WOOD = (.40, .26, .15)
def build():
    label("prox", "Senator William Proxmire", "paper"); label("prox2", "Photo 1967", "ink", seed=3); label("stand", "Not the original dog", "ink", seed=5); label("wis", "Made in Wisconsin", "paper", seed=2); label("kor", "Made in Korea", "red", seed=6)
def dogs(S, x, y, z, w, dim=1.): blob(S, x, y - .43 * w, z - .1, 1.2 * w, .22 * w, .65); S.quad(tex("dog"), x, y, z, w=w, tint=(dim, dim * .985, dim * .95))
def s25(S, t):
    """The hearing room. The chairman, and on the desk a plush dog. Then down to the label on it."""
    inn = 16 * T0.inn(t); p = ez(t, 186.3, 1.35); go = -9 * T1.out(t); d = ez(t, 182.2, .8); L = -4.6
    S.camera(Cam(inn + drift(t, 1, .14) + 1.4 * p, go + .5 + drift(t, 2, .12) - 1.0 * p, zoom(18.8, 13.2, p) - .9 * ez(t, 181, 5, e=GLIDE) * (1 - p) - .6 * ez(t, 187.5, 2.4, e=GLIDE), 0, 0, Track((A, 2), (181.4, 0), (186.3, -.6), (187.6, 1.4), (189.8, .6))(t), focus=mix(-1.5, 1.2, max(d * .6, p)), ap=.45))
    cover(S, "senate", -11, 19, 0, .6, tx=8, ty=3, fx=.53, fy=.52, extra=1.0); fall(S, 9.4, -10.4, 70, 18, .7, up=True); glow(S, 0, 2, -10.6, 24, "#ffd9a0", .18)
    stack(S, t, [("a Senate hearing", "info", 8.4, 180.55)], 9.4, -5.5, out=182.0); stack(S, t, [("in defense of", "info", 6.8, 182.05), ("a toy dog", "hero", 9.8, 182.65, dict(key=True))], 9.4, -5.5, out=186.2)
    u = ez(t, 180.5, 1.2); S.quad(tex("proxmire"), mix(-12, -1.7, u), L - .6, -2.4, w=8.0, anchor=(.5, .97), shadow=SOFTSH, blur=0)
    table(S, "marble", L, -3.2, 4.4, w=60, tint=WOOD); tag(S, "prox", -.6, L - 1.2, 3.0, 7.2, -2, ez(t, 181.75, .7) - ez(t, 186.2, .5)); tag(S, "prox2", 1.6, L - 2.25, 3.1, 3.1, 2, ez(t, 181.95, .7) - ez(t, 186.2, .5))
    dogs(S, mix(11, 2.7, d), L + 1.75, 1.6, 4.5); tag(S, "stand", 2.8, L - .55, 2.6, 4.2, 3, ez(t, 184.0, .7) - ez(t, 186.2, .5))
    stack(S, t, [("made in", "info", 3.8, 186.95), ("Wisconsin", "hero", 7.8, 187.2)], 4.6, -1.0, x=1.3); k = ez(t, 188.3, .7); sw = 5 * math.sin((t - 188.3) * 4) * math.exp(-max(0, t - 188.3) * 1.3)
    if k > 0: S.ribbon(tex("cord"), sag((2.2, L + 1.2, 2.2), (1.5, L + .35, 2.5), .08), .05); S.quad(tex("wis"), 1.5, L - .1, 2.6, w=5.0 * max(k, .01), r=(0, 0, -4 + sw), op=clamp(k * 3), shadow=(.2, -.28, 14, .45, -.4))
    specks(S, 22, (-8, 22, -12, 9), 1, 7, .3, 4, t)
def s26(S, t):
    """His words, with the man behind them. On "other ways" the gifts come up from below."""
    inn = -9 * T1.inn(t); go = 16 * T2.out(t); q = ez(t, 194.0, .9)
    S.camera(Cam(go + drift(t, 3, .14), inn + drift(t, 4, .12), 18.6 - 1.3 * ez(t, 190, 6.4, e=GLIDE), 0, 0, Track((B, -1.6), (191.2, 0), (196.5, 1))(t), focus=-2, ap=.42))
    S.quad(tex("wallG"), 0, 0, -14, w=70, h=66, tint=(.85, .74, .56)); glow(S, 0, 4, -13.5, 30, "#ffcf8a", .3); S.quad(tex("proxmire"), .3, -13.6, -6, w=16.5, anchor=(.5, 1), shadow=SOFTSH, blur=1.5 + 3 * q, tint=(.62 - .2 * q,) * 3); fall(S, -3.0, -5.6, 70, 15, .6)
    stack(S, t, [("\u201cthis is what happens", "info", 9.8, 190.25), ("when you try to", "info", 7.4, 190.95), ("suppress", "hero", 8.8, 191.7), ("competition", "hero", 10.8, 192.3, dict(key=True)), ("on a rate basis \u2026", "info", 7.6, 193.1)], 7.4, -1.5, out=194.0)
    stack(S, t, [("they will find", "info", 7.6, 194.3), ("other ways", "hero", 10.2, 194.7, dict(key=True)), ("to compete.\u201d", "voice", 8.6, 195.4)], 7.6, -1.5)
    for i, (n, x, y, z, w, r) in enumerate((("umb", 3.6, .2, -3.2, 6.6, 12), ("tvset", -3.3, -3.4, -.8, 5.0, -5), ("hatbox", 3.3, -3.9, .2, 4.3, 7))): u = ez(t, 194.4 + .16 * i, .95); S.quad(tex(n), x, mix(-16, y, u), z, w=w, r=(0, 0, r + 14 * (1 - u)), shadow=SOFTSH) if u > 0 else None
    u = ez(t, 194.9, .9); toaster(S, -.4, mix(-16, -5.0, u), 1.6, 5.0, (popup(t, 195.6), popup(t, 195.66)), shadow=SOFTSH, floor=0, r=(0, 0, 4 - 10 * (1 - u))) if u > 0 else None
    specks(S, 22, (-8, 24, -9, 12), 1, 7, .3, 6, t)
def s27(S, t):
    """The room is empty. The dog sits alone in the light, and its label turns over."""
    inn = 16 * T2.inn(t); L = -4.2; f = ez(t, 199.75, .55); go = 16 * T3.out(t); hang = 6 * math.sin((t - 199.8) * 4.4) * math.exp(-max(0, t - 199.8) * 1.1) * (t > 199.8)
    S.camera(Cam(inn + go + drift(t, 5, .12), .3 + drift(t, 6, .1), zoom(20, 15.2, ez(t, 197.0, 4.2, e=GLIDE)), -2, 0, Track((C_, 1.4), (198.2, 0), (201.9, -.6))(t), focus=0, ap=.42))
    cover(S, "senate2", -11, 20, 0, .8, tx=8, ty=3, fx=.5, fy=.55, extra=1.0, blur=3, tint=(.40, .38, .36)); S.quad(tex("beam"), .2, 2.2, -2, w=9, h=15, tint=hexc("#ffe7bd"), op=.20, blend=1); table(S, "marble", L, -9, 4.4, w=60, tint=tuple(.55 * v for v in WOOD)); S.quad(tex("glow"), 0, L + .03, .2, w=13, h=6, r=(-90, 0, 0), tint=hexc("#ffdfae"), op=.42, blend=1)
    stack(S, t, [("later, he had to", "info", 8.2, 197.2), ("apologize", "voice", 9.4, 197.95)], 8.2, -3.5, out=199.4); stack(S, t, [("made in", "info", 4.6, 199.6), ("Korea", "hero", 7.8, 199.9, dict(key=True))], 8.2, -3.5)
    dogs(S, 0, L + 2.55, 0, 6.4, .95); S.ribbon(tex("cord"), sag((.9, L + 1.6, .9), (.7, L + .55, 1.5), .1), .06)
    k = math.cos(math.pi * f); S.quad(tex("wis" if f < .5 else "kor"), .7, L - .1, 1.6, w=5.6, sy=max(.03, abs(k)), r=(0, 0, -4 + hang), shadow=(.2, -.28, 14, .45, -.4)); specks(S, 30, (-7, 22, -5, 9), 0, 6, .4, 7, t)
def play(S, t): (s25 if t < B else s26 if t < C_ else s27)(S, t)
