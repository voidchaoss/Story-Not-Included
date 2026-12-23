"""Who Really Paid for Green Stamps. One file for each chapter, one shared cast in common.py."""
from common import *
import film_ch1, film_ch2, film_ch3, film_ch4, film_ch5, film_ch6, film_ch7
ORIENT = "9:16"
FPS = 30
DUR = 265.34
CUTS = [5.2, 13.2, 36.5, 43.2, 56.2, 60.7, 70.5, 76.5, 86.8, 94.8, 111.4, 120.9, 131.9, 141.2, 149.6, 163.0, 173.6, 181.0, 195.0, 206.5, 218.7, 225.0, 235.0, 243.0]
CH = [(0, film_ch1), (60.7, film_ch2), (111.4, film_ch3), (173.6, film_ch4), (195.0, film_ch5), (225.0, film_ch6), (243.0, film_ch7)]
def build():
    build_common(); [m.build() for _, m in CH]
def scene(S, t):
    S.bg = hexc(DEEP); S.fx = dict(grain=.02, scratch=.35, bloom=.06, edge=1.); [m for a, m in CH if t >= a][-1].scene(S, t)
