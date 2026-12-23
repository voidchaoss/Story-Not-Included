"""Who paid for the Green Stamps? 9:16, 9 min 8 s. One file per chapter; this one joins them."""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *
ORIENT = "9:16"
SC = []
for c in range(1, 10):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"film_ch{c}.py")): SC += importlib.import_module(f"film_ch{c}").SCENES
SC.sort(key=lambda s: s[0]); CUTS = [s[0] for s in SC[1:]]
def build(): build_all()
def scene(S, t):
    S.bg = hexc("#0e1a15"); f = [s for s in SC if s[0] <= t or s is SC[0]][-1][1]; f(S, t); fx = dict(grain=.022, bloom=.05, scratch=.22, edge=.8, exposure=1.14); fx.update(S.fx); S.fx = fx
