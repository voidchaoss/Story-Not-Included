"""Who Really Paid for Green Stamps. One file for each chapter, one shared cast in common.py."""
from common import *
import film_ch1
ORIENT = "9:16"
FPS = 30
DUR = 60.7
CUTS = [5.2, 13.2, 36.5, 43.2, 56.2]
CH = [(0, film_ch1)]
def build():
    build_common(); [m.build() for _, m in CH]
def scene(S, t):
    S.bg = hexc(DEEP); S.fx = dict(grain=.02, scratch=.35, bloom=.06, edge=1.); [m for a, m in CH if t >= a][-1].scene(S, t)
