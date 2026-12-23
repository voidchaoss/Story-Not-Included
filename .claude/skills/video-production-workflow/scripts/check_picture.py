"""Measure the motion of a rendered film: python check_picture.py PREVIEW.mp4 PROJECT
Looks for what the eye calls cheap: a cut where the movement stops or turns round, a sudden jerk inside a scene, a frame that freezes, a black frame.
CUTS in film.py lists the cut times. Numbers are px per frame on a 1080 film. It is a pointer for where to look, not a verdict: open the frames it names."""
import os, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
if len(sys.argv) < 3: sys.exit(__doc__)
import render
m, kit = render.film(sys.argv[2], 324); C = cv2.VideoCapture(sys.argv[1]); fps = C.get(5); w, h = C.get(3), C.get(4); q = 320 / min(w, h); G = []
while True:
    ok, i = C.read()
    if not ok: break
    i = cv2.cvtColor(cv2.resize(i, None, fx=q, fy=q, interpolation=cv2.INTER_AREA), 6); i[:26, :110] = i[26:52, :110]; G.append(cv2.GaussianBlur(i, (0, 0), 1.6))
len(G) > 1 or sys.exit(f"{sys.argv[1]} has no picture in it. Render the preview again and read its messages.")
D = cv2.DISOpticalFlow_create(1); V = []; k = 1080 / 320
for a, b in zip(G, G[1:]):
    f = D.calc(a, b, None); g = cv2.magnitude(cv2.Sobel(a, 5, 1, 0), cv2.Sobel(a, 5, 0, 1)); e = g > np.percentile(g, 70); V.append((*(np.median(f[..., c][e]) * k for c in (0, 1)), np.median(np.hypot(f[..., 0], f[..., 1])[e]) * k, np.abs(a.astype("f4") - b).mean(), np.percentile(g, 97)))
V = np.array(V); cuts = [round(c * fps) for c in getattr(m, "CUTS", [])]; print(f"{len(G)} frames, {len(cuts)} cuts"); near = np.zeros(len(V), bool)
for c, t in zip(cuts, getattr(m, "CUTS", [])):
    near[max(0, c - 3):c + 3] = True; A, B = V[max(0, c - 5):c - 1], V[c + 1:c + 5]
    if not len(A) or not len(B): continue
    if min(A[:, 4].min(), B[:, 4].min()) < 12: print(f"cut {t:6.2f} s   one flat colour fills the frame here, so speed cannot be measured. Step through it by eye"); near[max(0, c - 12):c + 14] = True; continue
    va, vb = A[:, :2].mean(0), B[:, :2].mean(0); sa, sb = A[:, 2].mean(), B[:, 2].mean(); cos = va @ vb / (np.hypot(*va) * np.hypot(*vb) + 1e-6); note = "still on both sides: carry a move across it" if max(sa, sb) < 6 else "speed changes a lot" if max(sa, sb) > 3 * min(sa, sb) + 6 else "direction turns" if min(np.hypot(*va), np.hypot(*vb)) > 8 and cos < .2 else "ok"
    print(f"cut {t:6.2f} s   speed {sa:4.0f} -> {sb:4.0f}   {note}")
s = np.median(np.stack([np.roll(V[:, 2], q_) for q_ in (-2, -1, 0, 1, 2)]), 0); j = np.r_[0, np.abs(np.diff(s))] * ~near; e = V[:, 3]; pop = [i for i in range(3, len(e) - 3) if not near[i] and e[i] > 4 and e[i] > 2.6 * max(np.r_[e[i - 3:i], e[i + 1:i + 4]])]
print("something pops in or out within one frame:", ", ".join(f"{(i + 1) / fps:.2f} s" for i in pop) or "never"); print("sudden changes of speed away from cuts:", ", ".join(f"{(i + 1) / fps:.2f} s ({s[i - 1]:.0f}->{s[i]:.0f})" for i in sorted(np.argsort(-j)[:8]) if j[i] > 25) or "none")
F = (s < .25) & (V[:, 3] < 1.2) & ~near; runs = []; 
for i in np.flatnonzero(F): runs[-1].append(i) if runs and i - runs[-1][-1] <= 2 else runs.append([i])
print("nearly frozen for more than 0.4 s:", ", ".join(f"{r[0] / fps:.1f}-{r[-1] / fps:.1f} s" for r in runs if len(r) > .4 * fps) or "never"); print("almost black frames:", ", ".join(f"{i / fps:.2f}" for i, a in enumerate(G) if a.mean() < 5)[:200] or "none")
