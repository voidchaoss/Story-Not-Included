"""165 to 180 s. 1980: the line sags, and the first thing to go is supposed to be the gift."""
from lib import *
A, B, C_ = 164.40, 171.28, 179.92
T0, T1, T2 = Through(A, 1.4), Through(B, 1.3), Through(C_, 1.3)
GLASS = (965, 152, 262, 106)                                     # the lens of the real magnifier: middle and half axes, px
def build():
    label("q1", "$ ?", "paper", "hero", 3); label("q2", "$ ?", "paper", "hero", 5); label("q3", "$ ?", "paper", "hero", 8)
    import kit; a = load(os.path.join(kit.ROOT, "assets/cut/lens0.webp")); y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype("f4"); cx, cy, rx, ry = GLASS
    m = np.clip((1 - np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)) * 30, 0, 1); lum = a[..., :3].mean(2); a[..., 3] *= 1 - m * (1 - np.clip((lum - .84) * 5, .16, .85)); paint("lensG", a, pad=60, mark=True)
def slack(t, y, z, s, n=90, w=9.5):
    """The red line, let loose: it sags, swings and hangs. s: how far."""
    X = np.linspace(-w, w, n); k = 1 - (X / w) ** 2; q = .35 * s * math.exp(-max(0, t - 167.6) * .8) * np.sin(t * 6.5 + X * .5); return np.stack([X, y - s * k + q * k, np.full(n, z)], 1)
def s23(S, t):
    """The Capitol again, in warmer light. The ceiling loses its tension, and the banks come up under it."""
    inn = -9 * T0.inn(t); go = 16 * T1.out(t); s = Track((166.7, 0), (168.0, 3.0), (169.6, 3.0), (170.9, 4.4, GLIDE))(t); b = ez(t, 168.75, 1.4); c = ez(t, 169.15, 1.4)
    S.camera(Cam(go + drift(t, 1, .14), inn + 1.0 + drift(t, 2, .12) - .5 * b, 18.6 - 1.1 * ez(t, 165.2, 5.5, e=GLIDE), 0, 0, Track((A, -1.6), (166.2, 0), (171.2, 1.2))(t), focus=-3, ap=.45))
    S.quad(tex("wallG"), 0, 0, -14, w=60, h=66, tint=(1.15, 1.0, .78)); glow(S, 1, 4, -13.5, 32, "#ffb566", .55)
    S.quad(tex("capitol"), 1.2, mix(-19, -9.0, ez(t, 164.3, 1.5)), -8, w=22, anchor=(.5, 1), shadow=SOFTSH, tint=(1.10, .97, .80)); fall(S, -8.4, -7.6, 70, 9, .7)
    stack(S, t, [("1980", "hero", 8.8, 165.45)], 9.4, -6, out=166.75); stack(S, t, [("phase out", "info", 6.6, 166.95), ("the ceilings", "hero", 11.0, 167.3)], 9.5, -6, out=168.5)
    stack(S, t, [("deregulate", "hero", 11.4, 169.55), ("the banks", "voice", 7.6, 170.05)], 9.5, -6)
    if b > 0: S.quad(tex("bankA"), -3.6, mix(-20, -6.4, b), -4.4, w=9.4, anchor=(.5, 1), r=(0, 14, 0), shadow=SOFTSH, tint=(1.05, .94, .78)); S.quad(tex("bankB"), 3.8, mix(-22, -6.9, c), -3.4, w=8.8, anchor=(.5, 1), r=(0, -12, 0), shadow=SOFTSH, tint=(1.05, .94, .78))
    table(S, "marble", -6.3, -3.0, 4.4, w=60, tint=(.52, .44, .32))
    S.ribbon(tex("red"), slack(t, 4.0, -1.2, s), .34, b=ez(t, 165.0, .9, e=GLIDE), shadow=(.05, -.22, 12, .5)); specks(S, 24, (-8, 24, -8, 12), 0, 7, .35, 3, t)
def s24(S, t):
    """The gifts stand on the counter, each with a question on its tag. A magnifying glass goes from one to the next."""
    inn = 16 * T1.inn(t); go = 16 * T2.out(t); L = -4.9; lx = Track((175.55, 11.5), (176.65, 3.0), (177.2, 3.0), (177.9, -.1), (178.35, -.1), (179.1, -3.2), (179.9, -3.6))(t); ly = -.9 + .35 * math.sin(t * 1.6)
    S.camera(Cam(inn + go + drift(t, 3, .14), .7 + drift(t, 4, .1), 19.2 - 1.7 * ez(t, 175.4, 2.2, e=GLIDE), -4, 0, Track((B, 2), (172.8, 0), (179.9, -1.2))(t), focus=-.4, ap=.42))
    cover(S, "teller95", -9, 19.2, 0, 1.6, tx=8, ty=3, fx=.5, fy=.42, extra=1.0); glow(S, 0, 4, -8.8, 20, "#ffd9a0", .16); fall(S, 8.8, -8.4, 60, 16, .6, up=True); table(S, "marble", L, -9, 3.4, w=60)
    stack(S, t, [("one of its", "info", 5.8, 171.65), ("first acts", "hero", 9.6, 172.15)], 9.4, -5.5, out=173.45); stack(S, t, [("a ban on", "info", 5.8, 173.65), ("free gifts", "hero", 10.2, 174.2, dict(key=True))], 9.4, -5.5, out=175.8)
    stack(S, t, [("examiners checked", "info", 9.4, 176.3), ("every gift", "voice", 8.4, 177.0)], 9.2, -5.5)
    G = ((-3.5, -1.0, "q1", .15), (-.1, .4, "q2", -.3), (3.2, -.6, "q3", .1)); h = lambda x: max(0, 1 - abs(lx - x) / 1.7) ** .7 if t > 175.5 else 0
    S.quad(tex("umb"), 4.6, 1.2, -4.6, w=6.0, r=(0, 0, 14), shadow=SOFTSH); blob(S, -3.4, L + .1, -1.6, 6, 1.2, .55); S.quad(tex("tvset"), -3.5, L, -1.5, w=4.6, anchor=(.5, 1)); blob(S, 3.3, L + .05, -1.1, 4.6, 1.1, .55); S.quad(tex("hatbox"), 3.3, L, -1.0, w=3.9, anchor=(.5, 1)); toaster(S, -.1, stand(L, 4.4), .3, 4.4, shadow=None, floor=.55)
    for i, (x, z, n, d) in enumerate(G): u = ez(t, 172.3 + .22 * i, .7); S.quad(tex(n), x + .4, L - .75 + d, z + 1.6, w=2.8 * (1 + .6 * h(x)) * max(u, .01), r=(0, 0, (-5, 4, -3)[i] + 3 * math.sin(t * 2 + i)), op=clamp(u * 3), shadow=(.2, -.28, 14, .45, -.4))
    if t > 175.5: S.quad(tex("lensG"), lx + 1.0, L + .15 + .25 * math.sin(t * 1.6), 3.2, w=11.6, r=(0, 0, 14), anchor=(.76, .43), flip=False, shadow=(.4, -.6, 30, .4, -1))
    specks(S, 22, (-8, 24, -8, 9), 1, 7, .3, 5, t)
def play(S, t): (s23 if t < B else s24)(S, t)
