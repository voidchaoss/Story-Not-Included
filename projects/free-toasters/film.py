"""The Four-Toaster Family. One file per chapter, all pictures in lib.py. Times come from words.json."""
from lib import *
import ch1, ch2, ch3, ch4, ch5, ch6, ch7, ch8, ch9, ch10
ORIENT = "9:16"
FPS = 30
DUR = 257.66
CHAPTERS = [(0, ch1), (ch2.A, ch2), (ch3.A, ch3), (ch4.A, ch4), (ch5.A, ch5), (ch6.A, ch6), (ch7.A, ch7), (ch8.A, ch8), (ch9.A, ch9), (ch10.A, ch10)]
CUTS = [6.38, 12.08, 16.72, 22.98, 32.42, 39.36, 43.92, 51.72, 60.26, 66.52, 73.42, 79.82, 89.72, 94.42, 102.86, 112.02, 119.42, 129.52, 140.86, 149.36, 159.72, 164.40, 171.28, 179.92, 189.76, 196.52, 201.92, 206.40, 209.86, 214.12, 219.92, 229.92, 232.72, 236.02, 245.32]
def build():
    pictures()
    for _, c in CHAPTERS: c.build()
def scene(S, t):
    S.bg = hexc(VAULT); S.fx = finish(); fix = type(S).camera; a = 2 * math.pi * t / 7.5
    def held(c): k = min(1, max(0, c.z / 14)); c.x += .20 * k * math.cos(a); c.y += .26 * k * math.sin(a); fix(S, c)       # the camera floats on a slow circle through the whole film: never still, and the same on both sides of a cut
    S.camera = held; [c for a_, c in CHAPTERS if t >= a_][-1].play(S, t); del S.camera
