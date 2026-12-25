"""The Four-Toaster Family. One file per chapter, all pictures in lib.py. Times come from words.json."""
from lib import *
import ch1, ch2, ch3, ch4, ch5, ch6, ch7, ch8, ch9, ch10
ORIENT = "9:16"
FPS = 30
DUR = 257.66
CHAPTERS = [(0, ch1), (ch2.A, ch2), (ch3.A, ch3), (ch4.A, ch4), (ch5.A, ch5), (ch6.A, ch6), (ch7.A, ch7), (ch8.A, ch8), (ch9.A, ch9), (ch10.A, ch10)]
def build():
    pictures()
    for _, c in CHAPTERS: c.build()
def scene(S, t):
    S.bg = hexc(VAULT); S.fx = finish(); [c for a, c in CHAPTERS if t >= a][-1].play(S, t)
