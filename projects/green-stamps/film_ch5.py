"""Chapter 5, 195 to 225 s: everyone copies, nobody wins, and the stamps go."""
from common import *
C = [206.5, 218.7]
T1, T2 = Through(C[0], 1.3), Through(C[1], 1.3)
def build():
    label("p_first", "first", stock="red", seed=110); label("p_63", "by 1963", seed=111); label("p_edge", "no edge", seed=112); label("p_bill", "the bill", stock="red", role="hero", seed=113); label("p_boy", "boycotts", stock="red", seed=114); label("p_69", "1969", role="hero", seed=115); label("p_75", "1975", role="hero", seed=116); label("p_73", "1973", seed=117); label("p_food", "over the cost of food", seed=118)

def s21(S, t):
    """One store takes the crowd, the store across the street copies it, and soon it is two in three."""
    i = TB[195.0].inn(t); a = ez(t, 196.9, 1.5); b = ez(t, 199.75, 1.5); c = ez(t, 202.1, 1.7)
    S.camera(Cam(13 * i + 15 * T1.out(t) + drift(t, 1, .12) - 1.4 * a * (1 - b) + 1.4 * b * (1 - c), 14 * (1 - a) + 1.3 * a * (1 - b) * 2 - 2.6 * b * (1 - c) - 18.1 * c + drift(t, 2, .1), 17.2 - .6 * a + .5 * c - .8 * ez(t, 204, 2.6, e=GLIDE), 0, 0, Track((195, -2), (196.6, 0), (198, -1.5), (199.8, -1.5), (201.2, 1.5), (202.2, 1.5), (203.8, 0))(t), focus=0, ap=.32))
    S.quad(tex("green"), 0, -5, -9, w=60, h=80); S.quad(tex("bg_busy_f"), 0, -20, -8.6, w=54, blur=8, tint=(.18, .27, .21)); S.quad(tex("bg_cans"), 0, 8, -8.7, w=50, blur=9, tint=(.14, .22, .17)); glow(S, 0, 2, -6, 22, "#cfe0b8", .16); glow(S, 0, 14, -6, 20, "#cfe0b8", .14)
    line(S, t, "then it", "voice", 5.0, -1.4, 16.2, .2, wt(56, "then") - .4); line(S, t, "stopped", "hero", 9.6, 0, 12.4, -1.2, wt(56, "stopped") - .4, key=True, height=4.6)
    S.quad(tex("pr_store39"), -1.0, 4.4, -.4, w=9.8, r=(0, 0, -2.5), shadow=SH)
    for k, (n, x0, w, t0) in enumerate((("polka", 1.6, 2.2, 198.0), ("coat", 3.4, 2.9, 198.25), ("shopper", -.6, 3.0, 198.5))): q = ez(t, t0, 1.7); S.quad(tex(n), x0 + (1 - q) * 10, .85 + math.sin(t * 6 + k) * .05 * (1 - q), -.3 + .05 * k, w=w, r=(0, 0, drift(t, k, .8)), shadow=SH) if q > 0 else None
    S.quad(tex("pr_store42"), 1.0, -4.3, 0, w=9.4, r=(0, 0, 2), shadow=SH)
    u = ez(t, wt(57, "stamps") - .35, .7, e=SNAP); S.quad(tex("stamp"), -3.3, 6.3 + (1 - u) * 2, .5 + (1 - u) * 4, w=3.3, r=(0, 0, -9 + (1 - u) * 50), op=clamp(u * 3), shadow=SHS) if u > 0 else None; tag(S, t, "p_first", 1.3, 7.8, .7, 3.0, wt(57, "first") - .3, rz=3)
    v = ez(t, wt(58, "stamps") - .4, .7, e=SNAP); S.quad(tex("stamp"), 3.2, -2.5 + (1 - v) * 2, .9 + (1 - v) * 4, w=3.3, r=(0, 0, 8 - (1 - v) * 50), op=clamp(v * 3), shadow=SHS) if v > 0 else None
    if t > 201.4:
        tag(S, t, "p_63", -2.6, -11.6, .6, 4.4, wt(59, "1963") - .4, rz=-3); line(S, t, "2 in 3", "hero", 9.0, 0, -16.5, -.2, wt(59, "two") - .4, key=True, height=4.6); line(S, t, "supermarkets", "info", 7.0, 0, -17.9, .2, wt(59, "supermarkets") - .3); line(S, t, "almost", "voice", 3.6, 2.4, -12.1, .3, wt(59, "almost") - .3, height=1.3)
        for k, (n, x, w) in enumerate((("pr_sm1", -3.45, 3.1), ("pr_sm2", 0, 3.1), ("pr_checkout", 3.45, 3.0))):
            r = ez(t, 202.5 + .15 * k, 1.0); S.quad(tex(n), x, -21.7 - (1 - r) * 5, .1, w=w, r=(0, 0, (-3, 1.5, 3)[k]), shadow=SHS, tint=(1, 1, 1) if k < 2 else (.5, .54, .5))
            if k < 2: z = ez(t, wt(59, "two") - .1 + .3 * k, .65, e=SNAP); S.quad(tex("stamp"), x + .3, -20.6 + (1 - z) * 2, .5 + (1 - z) * 3, w=2.2, r=(0, 0, (-7, 6)[k] + (1 - z) * 50), op=clamp(z * 3), shadow=SHS) if z > 0 else None
    dust(S, t, -8, 16, -26, 18, n=50, seed=20)

def s22(S, t):
    """Stamps everywhere cancel out. The bill stays, and in 1966 the shoppers walk out."""
    i = T1.inn(t); a = ez(t, 209.7, 1.4); b = ez(t, 211.45, 1.7); d = ez(t, 215.9, 2.2, e=GLIDE)
    S.camera(Cam(15 * i + drift(t, 3, .13), -16 * b + drift(t, 4, .1) + 13 * T2.out(t) * -1, 18.2 - 1.0 * ez(t, 207.2, 2.2, e=GLIDE) - 2.4 * a * (1 - b) + 1.0 * b - 2.0 * d, 0, 0, Track((206.5, 2), (208, 0), (211.4, 0), (212.6, -3), (214, 0), (217, 1))(t), focus=mix(0, .5, a), ap=.32))
    S.quad(tex("green"), 0, -8, -9, w=60, h=80); S.quad(tex("bg_cans"), 4, -2, -8.8, w=60, blur=8, tint=(.15, .23, .18)); S.quad(tex("bg_aisle_f"), 0, -17, -7, w=44, blur=1.5 + 3 * d, tint=(.30, .37, .33), op=ez(t, 211.2, .7, e=SOFT)) if t > 211.2 else None; glow(S, 0, 0, -6, 22, "#cfe0b8", .16)
    line(S, t, "everyone has them", "voice", 9.4, 0, 6.3, .3, wt(60, "everyone") - .4, out=209.75)
    for k in range(9):
        x, y = (k % 3 - 1) * 3.5, 3.0 - (k // 3) * 3.1; r = ez(t, 206.4 + .05 * k, .9); f = ez(t, 209.55 + .06 * ((k * 5) % 9), 1.3, e=GLIDE); S.quad(tex("stamp"), x + (x * .5) * f, y - (1 - r) * 3 - 17 * f * f, .1 + 2 * f, w=3.1, r=(30 * f, 0, (k * 37 % 9 - 4) + 70 * f * (1 if k % 2 else -1)), shadow=SHS, op=1 - clamp((f - .75) * 4))
    tag(S, t, "p_edge", 0, -5.2, 1.0, 5.6, wt(60, "nobody") - .3, rz=-2, out=209.9)
    r = ez(t, 209.9, 1.0); S.quad(tex("p_bill"), 0, .1 + (1 - r) * 4, .5, w=7.6, r=(0, 0, -5 - (1 - r) * 14 + drift(t, 5, .8)), op=clamp(r * 3), shadow=SH) if r > 0 else None
    if t > 211.4:
        line(S, t, "1966", "hero", 9.6, 0, -13.4, -2.2, wt(62, "1966") - .1, height=5.4); tag(S, t, "p_boy", -.8, -14.0, .4, 6.6, wt(62, "boycotting") - .4, rz=-3); tag(S, t, "p_food", .6, -15.9, .5, 7.2, wt(62, "cost") - .35, rz=2)
        u = ez(t, 216.6, 1.2); S.quad(tex("stamp"), 0, -19.9 - (1 - u) * 6, 1.0, w=5.2, r=(0, 0, -5 - (1 - u) * 30 + drift(t, 6, 1)), shadow=SH) if u > 0 else None; ring(S, t, 0, -19.9, 1.2, 7.2, 5.4, wt(62, "target") - .45, dur=.8)
    dust(S, t, -8, 8, -26, 9, n=44, seed=21)

def s23(S, t):
    """A tower of books at its highest in 1969. Six years later a third of it is left."""
    f = ez(t, wt(64, "fallen") - .3, 1.5); y = -13 * T2.inn(t) * -1
    S.camera(Cam(drift(t, 7, .12) + .5 * f + 12 * TB[225.0].out(t), y + 1.6 * ez(t, 218.8, 1.8) - 1.8 * f + drift(t, 8, .1), 17.6 - .8 * f, 0, 0, Track((218.7, 1), (220.4, -1.5), (222.8, -1.5), (224.4, .5))(t), focus=0, ap=.34))
    S.quad(tex("green"), 0, 0, -9, w=60, h=60); S.quad(tex("bg_gifts_f"), -1, -2, -8.6, w=30, blur=7, tint=(.20, .28, .22)); glow(S, 0, 3, -6, 20, "#cfe0b8", .18)
    N = 27; keep = 9
    for k in range(N):
        g = ez(t, 218.75 + .035 * k, .8, e=SNAP); fall = ez(t, wt(64, "fallen") - .35 + .035 * (N - 1 - k) + .0, 1.2, e=GLIDE) if k >= keep else 0; x, yy = -1.65 + ((k * 53) % 7 - 3) * .07, -5.6 + .44 * k
        S.quad(tex("page_full"), x + fall * (6 if k % 2 else -7), yy + (1 - g) * 3 - fall * fall * 12, 0 + .01 * k, w=4.1, r=(-80 + 40 * fall, 0, ((k * 31) % 9 - 4) * 1.6 + fall * 90 * (1 if k % 3 else -1)), op=clamp(g * 3) * (1 - clamp((fall - .8) * 5)), shadow=(.05, -.25, 8, .55, -.02), tint=(.96 - .12 * (k % 2),) * 3)
    line(S, t, "peak", "hero", 3.9, 2.85, 4.9, .3, wt(63, "peaked") - .4, height=2.6, out=222.8); tag(S, t, "p_69", 2.95, 3.9, .5, 3.6, wt(63, "1969") - .4, rz=3, out=222.9)
    line(S, t, "down", "voice", 3.4, 2.9, 4.6, .3, wt(64, "fallen") - .1, height=1.7); line(S, t, "2/3", "hero", 4.4, 2.8, 1.0, .3, wt(64, "two") - .35, key=True); tag(S, t, "p_75", 2.9, .05, .5, 3.4, wt(64, "years") + .1, rz=-3)
    u = ez(t, 222.2, 1.3); S.quad(tex("gas"), 3.0 + (1 - u) * 7, -4.4, .8, w=4.4, r=(0, 0, 2 + (1 - u) * 14), shadow=SH) if u > 0 else None; dust(S, t, -7, 7, n=30, seed=22)

def scene(S, t): (s21 if t < C[0] else s22 if t < C[1] else s23)(S, t)
