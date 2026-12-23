"""Chapter 6, 225 to 243 s: the same idea today. A light, modern sheet instead of the green store."""
from common import *
C = [235.0]
T1 = Through(C[0], 1.4)
def build():
    label("q_today", "today", stock="red", seed=130); label("q_shop", "the shop pays", seed=131); label("q_help", "helps pay for", seed=132); label("q_2010", "2010", role="hero", seed=133); label("q_bos", "Boston Fed", stock="red", seed=134); label("q_helped", "helped pay for", stock="red", seed=135)

FLOW = curve([(15.6, 9.9, .3), (17.6, 9.1, .3), (18.4, 7.9, .3), (16.8, 7.0, .3), (14.8, 6.8, .3), (13.2, 6.3, .3), (12.2, 5.6, .3)], 160)
def s24(S, t):
    """The book goes into a wallet. The wallet becomes a card in a reader, and the fee turns into points."""
    a = ez(t, 228.65, 1.5); b = ez(t, 231.45, 1.6); up = T1.out(t)
    S.camera(Cam(12 * TB[225.0].inn(t) + 15 * a + drift(t, 1, .12), 8.1 * b + 15 * up + drift(t, 2, .1), 18.6 - 1.4 * ez(t, 226.2, 2.6, e=GLIDE) + 1.0 * a - 1.5 * ez(t, 229.8, 1.8, e=GLIDE) + 1.5 * b, 0, 0, Track((225, 2), (226.8, -.8), (228.6, -.8), (229.3, -3), (230.4, 0), (232.6, .6))(t), focus=0, ap=.36))
    S.quad(tex("green"), 6, 6, -9, w=90, h=70); S.quad(tex("bg_cans"), -6, 0, -8.8, w=46, blur=9, tint=(.15, .23, .18)); S.quad(tex("cream"), 16.5, 3.6, -3.2, w=47, h=33, shadow=(-.5, -.3, 40, .6)); S.quad(tex("bg_frozen_f"), 15, 3, -3.15, w=40, blur=7, op=.13, sat=0); glow(S, 0, 3, -3.1, 16, "#ffffff", .25); glow(S, 15, 2, -3.1, 18, "#ffffff", .25)
    # the book slides into the wallet
    r = ez(t, 224.7, 1.4); d = ez(t, wt(65, "moved") - .35, 1.25); q = ez(t, 226.35, 1.2); wy = -3.7 - (1 - q) * 9
    line(S, t, "the idea", "voice", 5.4, -.9, 6.55, -1.0, wt(65, "idea") - .35, on="light"); line(S, t, "moved in", "hero", 9.2, 0, 2.55, -1.6, wt(65, "moved") - .3, on="light", key=True)
    S.quad(tex("wallet"), .1, wy, .2, w=7.0, r=(0, 0, 2 + (1 - q) * 12), shadow=SH) if q > 0 else None
    if d < .999: book(S, t, 0, mix(-.4, -4.4, d), -.1 + .9 * (1 - ez(t, wt(65, "moved") - .35, .3, e=SOFT)), 3.9 * (1 - .18 * d), rz=-4 + 4 * d, n=6)
    S.quad(tex("wallet"), .1, wy, .5, w=7.0, r=(0, 0, 2 + (1 - q) * 12), op=ez(t, wt(65, "moved") - .35, .25, e=SOFT)) if d > 0 else None
    # the card in the reader
    if t > 228.2:
        tag(S, t, "q_today", 12.4, 7.1, .8, 3.4, wt(66, "today") - .35, rz=-4, out=231.5); line(S, t, "points", "hero", 8.8, 15, 2.6, -1.4, wt(66, "points") - .5, on="light", key=True)
        c = ez(t, 229.05, 1.5); S.quad(tex("terminal"), 15.3, -6.3 - (1 - c) * 9, .3, w=13.2, r=(0, 0, -(1 - c) * 6), shadow=SH)
        for k in range(5): e = ez(t, wt(66, "points") - .2 + .11 * k, 1.0); S.quad(tex("stamp"), mix(15.6, 11.6 + 1.75 * k, e), mix(-3.4, 6.0 - .35 * (k % 2), e), .9, w=1.7 * e, r=(0, 0, (k * 37 % 11 - 5) * 2 + (1 - e) * 90), op=clamp(e * 3) * (1 - ez(t, 231.4, .5, e=SOFT)), shadow=SHS) if e > 0 else None
    # where the points come from
    if t > 231.2:
        tag(S, t, "q_shop", 13.9, 15.1, .7, 6.4, wt(67, "shop") - .35, rz=-2.5); line(S, t, "a fee", "hero", 7.6, 15.2, 10.4, -.4, wt(67, "fee") - .45, on="light", height=3.7)
        S.ribbon(tex("strip"), FLOW, 1.25, b=max(.001, ez(t, wt(67, "fee", 1) - .1, 1.5, e=GLIDE)), shadow=(.14, -.2, 12, .5)) if t > wt(67, "fee", 1) - .1 else None; tag(S, t, "q_help", 16.6, 7.5, .9, 5.6, wt(67, "helps") - .3, rz=2)
    dust(S, t, -8, 26, -8, 20, n=26, seed=23, op=.25)

def s25(S, t):
    """Boston, 2010: who pays cash helps to pay for who pays by card."""
    a = ez(t, 238.5, 1.5); g = TB[243.0].out(t); i = T1.inn(t)
    S.camera(Cam(16 * a + drift(t, 3, .12), 15 * i - .3 + drift(t, 4, .1) - 2.6 * g, 18.6 + 1.1 * i * (1 - a) - 1.6 * ez(t, 235.8, 2.6, e=GLIDE) + 1.6 * a - 1.0 * ez(t, 240.3, 2.0, e=GLIDE) - 15 * g, 0, 0, Track((235, 0), (236.6, 1), (238.4, .5), (239.2, 3.5), (240.4, 0))(t), focus=0, ap=.34))
    S.quad(tex("green"), 8, 0, -9, w=90, h=60); S.quad(tex("bg_soup"), 0, 0, -8.7, w=30, blur=9, tint=(.13, .21, .16)); S.quad(tex("bg_cans"), 18, 0, -8.6, w=46, blur=9, tint=(.14, .22, .17)); glow(S, 0, 2, -6, 22, "#cfe0b8", .18); glow(S, 16, 0, -6, 22, "#cfe0b8", .18)
    tag(S, t, "q_2010", -2.9, 6.5, .8, 4.2, wt(68, "2010") - .4, rz=-4); r = ez(t, 235.2, 1.4); S.quad(tex("pr_fed"), 0, 1.4 - (1 - r) * 2, 0, w=9.9, r=(0, 0, -2 - (1 - r) * 8), shadow=SH); tag(S, t, "q_bos", 1.7, -2.4, .7, 6.0, wt(68, "boston") - .35, rz=2); line(S, t, "did the math", "voice", 8.4, 0, -5.3, .3, wt(68, "did") - .5)
    if t > 238.2:
        line(S, t, "cash", "hero", 6.0, 14.2, 3.9, -.8, wt(69, "cash") - .5, height=5); line(S, t, "card", "hero", 7.0, 16.2, -2.3, -1.4, wt(69, "card") - .55, key=True, height=5); c = ez(t, 239.3, 1.4)
        S.quad(tex("terminal"), 16.2, -6.3 - (1 - c) * 9, .3, w=12.8, r=(0, 0, (1 - c) * 6), shadow=SH)
        for k in range(4):
            e = ez(t, 238.8 + .12 * k, 1.1, e=SNAP); f = ez(t, wt(69, "helping") - .1 + .28 * k, 1.35); x, y = mix(19.0 - .5 * k, 14.2 + .8 * k, f) + math.sin(f * math.pi) * 1.1, mix(5.9 - .75 * k, -5.4, f); S.quad(tex("dollars"), x + (1 - e) * 5, y, .5 + .1 * k + math.sin(f * math.pi) * 1.2, w=3.3 * (1 - .45 * f), r=(0, 0, (-16, 9, -5, 14)[k] + 70 * f), op=clamp(e * 3) * (1 - clamp((f - .84) * 7)), shadow=SHS) if e > 0 else None
        tag(S, t, "q_helped", 15.6, 2.45, 1.6, 7.0, wt(69, "pay") - .2, rz=-2)
    dust(S, t, -8, 24, n=34, seed=24)

def scene(S, t): (s24 if t < C[0] else s25)(S, t)
