"""Chapter 7, 243 to 265.34 s: back to the coffee pot, the three who paid a little, and the woman behind you. One world, one camera, no cut."""
from common import *
def build():
    label("z_store", "the store", seed=140); label("z_down", "down the street", seed=141); label("z_you", "you", stock="red", seed=142); label("z_same", "same price", stock="red", seed=143); label("z_y", "you", seed=144); label("z_her", "her", seed=145)

STRIP = curve([(38.2, -17.3, .5), (35.4, -17.75, .6), (32.6, -17.35, .7), (30.7, -18.0, .9), (29.7, -18.9, 1.1)], 130)
def scene(S, t):
    g = TB[243.0].inn(t); a = ez(t, 246.05, 1.3); b = ez(t, 251.75, 1.9); c = ez(t, 254.45, 1.7); d = ez(t, 256.85, 1.7); e = ez(t, 259.15, 1.8); out = ez(t, 262.9, 2.0, e=SOFT)
    x = 16 * b + 15 * c + 2.6 * d - 5.3 * e; y = 1.0 * a * (1 - b) - 16.8 * d + 4.4 * e; z = zoom(18, 34, -g) - .9 * ez(t, 244.2, 1.8, e=GLIDE) * (1 - a) - .5 * ez(t, 247, 4.5, e=GLIDE) * (1 - b) - .9 * ez(t, 253.4, 1.2, e=GLIDE) * (1 - c) - 1.8 * c * (1 - d) - 4.4 * d + 4.4 * e - 1.3 * ez(t, 261.6, 4.6, e=GLIDE) + 1.15 * a * (1 - b)
    S.camera(Cam(x + drift(t, 1, .13), y + drift(t, 2, .1), z, 0, 0, Track((243, 0), (244.4, 2), (246.2, 0), (251.7, 0), (252.8, -5), (254, 0), (255.2, -3), (256.4, 0), (258, 2), (260, 2), (262, 0))(t), focus=0, ap=.42))
    # the rooms: the shelves of gifts, the till, the lamp at the end
    S.quad(tex("green"), 16, -8, -13, w=130, h=80, tint=(.6, .66, .62)); S.quad(tex("bg_gifts_f"), 5.5, -2.5, -12, w=36, blur=6, tint=(.26, .36, .30)); S.quad(tex("bg_checkout74_f"), 25, 0, -11.6, w=54, blur=8, tint=(.14, .21, .17), op=ez(t, 251.2, 1.0, e=SOFT)); S.quad(tex("bg_soup"), 32, -20, -11.5, w=36, blur=9, tint=(.10, .15, .12), op=ez(t, 256.6, 1.0, e=SOFT)) if t > 256 else None
    glow(S, 0, 1, -8, 20, "#cfe0b8", .20); glow(S, 16, 3, -7, 18, "#cfe0b8", .20); glow(S, 31, 1, -7, 18, "#e8dcae", .20)
    # the pot, as in the first picture
    if t < 254.5:
        line(S, t, "free?", "hero", 10.0, 0, 2.55, -3.2, wt(70, "paid") - .45, key=True, out=246.35)
        p = 1.75 * a; S.quad(tex("glow"), .1, -6.4 - p, -.3, w=8, h=1.3, tint=(0, 0, 0), op=.75); S.quad(tex("pot"), 0, -1.9 - p, 0, w=5.7 - .5 * a, r=(0, 0, drift(t, 4, 1.4, 11)), shadow=(.5, -.4, 34, .6, -1.4))
        for n, w, yy, rz, k in (("z_store", 5.2, 8.0, -2, 71), ("z_down", 6.6, 6.05, 1.5, 72), ("z_you", 3.0, 3.95, -3, 73)):
            tag(S, t, n, (-2.35, -1.65, -3.2)[k - 71], yy - .35, .5, w, wt(k, ("store", "shop", "you")[k - 71]) - .35, rz=rz); line(S, t, "a little", "voice", 3.1, 3.35 if k != 73 else .75, yy - .72, .6, wt(k, "little") - .4, height=1.5)
    # the woman behind you
    if 251 < t < 257.6:
        line(S, t, "and the woman", "voice", 8.2, 16, 6.4, .2, wt(74, "so") - .35, out=254.75); line(S, t, "behind you", "hero", 9.8, 16, 2.7, -2.6, wt(74, "behind") - .5, key=True, height=4)
        k = mix(.25, .85, ez(t, 252.2, 1.8, e=SOFT)); S.quad(tex("coat"), 16.0, -3.2, 0, w=6.4, r=(0, 0, drift(t, 6, .8)), tint=(k, k * 1.01, k * .96), shadow=SH)
    # the same milk
    if 253.8 < t < 259.5:
        S.quad(S.white, 33, -8.2 - 3 * (1 - ez(t, 254.5, 1.2)), -.4, w=22, h=6.6, tint=(.005, .010, .008), op=1)
        for k, (xx, n) in enumerate(((28.5, "z_y"), (33.4, "z_her"))): r = ez(t, 254.75 + .16 * k, 1.1); S.quad(tex("milk"), xx, -1.6 - (1 - r) * 2.4, 0, w=3.9, r=(0, 0, -5 + (1 - r) * 6), op=clamp(r * 3), shadow=SH); tag(S, t, n, xx, 3.4, .5, 2.6, 254.95 + .16 * k, rz=(-3, 3)[k])
        tag(S, t, "z_same", 31, -4.75, 1.0, 8.6, wt(75, "same") - .35, rz=-1.5)
    # what she left behind, and the pot she never had
    if t > 256.2:
        lamp = ez(t, 257.2, 1.6, e=SOFT); wk = ez(t, 258.9, 4.0, e=GLIDE); S.quad(tex("coat"), 32.6 + 11 * wk, -12.6 + math.sin(t * 4.4) * .05 * (1 - out), -3.4, w=6.6, r=(0, 0, math.sin(t * 4.4) * .6), tint=(.34, .36, .34), shadow=SH, blur=1.5, op=ez(t, 256.95, .9, e=SOFT))
        glow(S, 28.3, -12.4, -5, 15, "#e8dcae", .34 * ez(t, 259.4, 2.0, e=SOFT)); S.quad(S.white, 34, -21.6, -.5, w=70, h=8.6, tint=(.005, .010, .008)); S.quad(tex("glow"), 31.5, -17.4, -.45, w=17, h=.9, tint=hexc("#e8dcae"), op=.16 * lamp, blend=1)
        S.ribbon(tex("strip"), STRIP, 1.7, b=1, shadow=(.12, -.3, 12, .6))
        v = ez(t, 259.2, 1.5, e=SOFT); S.quad(tex("glow"), 26.9, -17.35, -.3, w=7.6, h=1.3, tint=(0, 0, 0), op=.8 * v); S.quad(tex("pot"), 26.8, -13.75, -.1, w=4.9, op=v, tint=(1, 1, .96), shadow=(.5, -.4, 34, .6, -.4))
        line(S, t, "she left her stamps", "voice", 6.6, 33.4, -14.3, .4, wt(76, "left") - .4, out=259.45); line(S, t, "she went home", "voice", 7.4, 28.3, -6.6, .2, wt(77, "went") - .1, out=262.9); line(S, t, "without one", "hero", 8.8, 28.3, -8.75, -1.2, wt(77, "without") - .1, height=2.6, out=262.9)
    dust(S, t, -10, 40, -22, 9, n=70, seed=25, op=.4); S.fx["exposure"] = 1 - .985 * ez(t, 263.5, 1.7, e=SOFT)
