"""Turns the channel's own artwork (brand/) into clean, sharp, separate layers. Design and colours are not changed.
Run once: python prep_brand.py      writes assets/brand/*.png"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); O = H + "/assets/brand"; os.makedirs(O, exist_ok=True)
bgr = lambda h: np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], "f4")
ell = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def save(n, c, a, trim=True):
    a = np.asarray(a, "f4"); c = np.broadcast_to(c, a.shape + (3,)); s = np.s_[:, :]
    if trim: ys, xs = np.where(a > .02); s = np.s_[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
    cv2.imwrite(f"{O}/{n}.png", np.dstack([c, a * 255])[s].clip(0, 255).astype("u1")); return s[1].start or 0, s[0].start or 0, *np.asarray(a[s]).shape[::-1]
def comps(m): n, L, S, C = cv2.connectedComponentsWithStats(m.astype("u1"), connectivity=4); return n, L, S
over = lambda b, c, a: b * (1 - a[..., None]) + c * a[..., None]

# ---- the box character: every colour area is enlarged as a shape, so its edges stay sharp
PAL = dict(navy="#05203d", yellow="#fdbb2d", deep="#e9a320", white="#fdf3dd", slip="#f87b1a", blue="#0071f6"); N = list(PAL); P = np.stack([bgr(v) for v in PAL.values()]); K, SS = 3, 2; F = K * SS
def classes(x0, y0, x1, y1, gaps, slip):
    """Class of every point at 6x, and what is outside the figure. gaps: points between arm and body or between the legs."""
    im = cv2.imread(H + "/brand/mascot-turnaround.webp")[y0:y1, x0:x1]
    up = cv2.GaussianBlur(cv2.resize(im, None, fx=F, fy=F, interpolation=cv2.INTER_CUBIC).astype("f4"), (0, 0), F * .32)
    Q = np.vstack([P, bgr("#fef3e2")]); D = np.stack([((up - p) ** 2).sum(-1) for p in Q], -1); D[..., 3] = np.minimum(D[..., 3], D[..., 6]); D = D[..., :6]
    W = np.exp(-(D - D.min(-1, keepdims=True)) / 900.); W /= W.sum(-1, keepdims=True); W = np.dstack([cv2.GaussianBlur(W[..., i], (0, 0), F * .42) for i in range(6)])
    L = W.argmax(-1); base = np.where(np.isin(np.arange(6), (N.index("deep"), N.index("slip"))), -1, W).argmax(-1)
    s = np.zeros(L.shape, "u1"); cv2.fillPoly(s, [(np.array(slip) * F).astype("i4")], 1); s = s > 0                         # orange only on the slip, shading only where it is a real area, not a rim around a dot
    dp = cv2.morphologyEx(((L == 2) | ((L == 4) & ~s)).astype("u1"), cv2.MORPH_OPEN, ell(int(F * 1.5))) > 0; L = np.where(dp, 2, np.where((L == 4) & s, 4, np.where((L == 2) | (L == 4), base, L)))
    n, C, S = comps(L == 3); out = np.zeros(L.shape, bool); h, w = L.shape
    for i in range(1, n):
        x, y, ww, hh, _ = S[i]
        if x == 0 or y == 0 or x + ww == w or y + hh == h: out |= C == i
    for x, y in gaps: i = C[int(y * F), int(x * F)]; out |= (C == i) if i else False; i or print("no gap at", x, y)
    n, C, S = comps(~out); out |= C != 1 + S[1:, 4].argmax(); return L, out
def paint(n, L, a, trim=True):
    c = P[L] * a[..., None]; f = lambda v: cv2.resize(v.astype("f4"), None, fx=1 / SS, fy=1 / SS, interpolation=cv2.INTER_AREA)
    c, a = f(c), f(a); r = save(n, c / np.maximum(a, 1e-3)[..., None], a, trim); print(n, r); return r
def grown(m, r): return cv2.GaussianBlur((cv2.dilate(m.astype("u1"), ell(r)) > 0).astype("f4"), (0, 0), F * .4) > .5
def rig(name, box, gaps, slip, hip, split, back, front, eyes=None):
    L, out = classes(*box, gaps, slip); h, w = L.shape; yy, xx = np.mgrid[:h, :w]; solid = ~out; paint(name, L, solid.astype("f4"), False)
    # paper slip, with its own outline. Its lower half is continued in the same slant, because it can rise out of the box
    face = L == N.index("slip"); ys, xs = np.where(face); foot = ys.max(); hull = cv2.convexHull(np.stack([xs, ys], 1).astype("i4")); m = np.zeros((h, w), "u1"); cv2.fillConvexPoly(m, hull, 1)
    LS = np.where(m > 0, np.where(L == 0, 0, 4), 0); e = foot - F; lx = lambda y: np.where(m[y])[0][[0, -1]]; top = foot - F * 30; d = (np.array(lx(e)) - lx(top)) / (e - top); add = int(F * 52); m2 = m.copy()
    for k in range(add): x0, x1 = (np.array(lx(e)) + d * k).astype(int); m2[e + k, x0:x1] = 1; LS[e + k, x0:x1] = 4
    ys, xs = np.where(m2); cv2.fillConvexPoly(m2, cv2.convexHull(np.stack([xs, ys], 1).astype('i4')), 1); LS = np.where((m2 > 0) & (LS != 0) | (m2 > m), 4, LS)
    r = int(F * 5); core = cv2.morphologyEx(np.pad(m2, F * 9), cv2.MORPH_OPEN, ell(r))[F * 9:-F * 9, F * 9:-F * 9]; sl = grown(core, int(F * 6.5)); LS = np.where(core > 0, LS, 0)
    for k, wd in ((22, 58), (40, 44)): y = e + int(F * k) - F * 4; x0 = int(lx(e)[0] + d[0] * F * k) + F * 24; cv2.line(LS := LS.astype("i4"), (x0, y), (x0 + F * wd, y - F * 4), 0, int(F * 5.4), cv2.LINE_8)
    paint(name + "_slip", LS, sl.astype("f4"), False)
    # the box without slip: the inside and the back rim run on behind it
    B, bs = L.copy(), solid.copy(); near = grown(m, int(F * 8.5)) & (yy <= foot + 2); q = np.interp(xx[0], [v[0] * F for v in back], [v[1] * F for v in back])[None]; t = F * 7
    bs[near] = (yy >= q)[near]; B[near] = np.where(yy < q + t, 0, 2)[near]
    # legs: shoe and leg on their own, the drawn floor shadow is left away
    col = solid & (L != 0) & (yy > (max(hip) + 6) * F); body = bs.copy()
    for k, side, hy in (("l", xx < split * F, hip[0] * F), ("r", xx >= split * F, hip[1] * F)):
        row = (L == 0) & solid & side; r0 = int(hy + F * 9); n, C, S = comps(row[r0:r0 + 1]); q = 1 + S[1:, 4].argmax(); x0, x1 = S[q, 0], S[q, 0] + S[q, 2]; tube = (xx >= x0) & (xx < x1) & (yy > hy - F * 14) & (yy < r0 + F * 14)
        g = grown(col & side, int(F * 6.5)) | tube; paint(f"{name}_leg_{k}", np.where(col & side, L, 0), g.astype("f4"), False); body &= ~((yy > hy) & side & ((xx >= x0 - F * 4) & (xx < x1 + F * 4) | (yy > (max(hip) + 9) * F)))
    paint(name + "_body", B, body.astype("f4"), False)
    lip = np.zeros((h, w), "u1"); cv2.fillPoly(lip, [(np.array(front) * F).astype("i4")], 1); paint(name + "_lip", B, (body & (lip == 0)).astype("f4"), False)      # the box without its opening: goes in front of the slip
    if eyes: e = np.zeros((h, w), "u1"); [cv2.circle(e, (int(x * F), int(y * F)), int(r * F), 1, -1) for x, y, r in eyes]; paint(name + "_eyes", L, (e > 0).astype("f4"), False)

if __name__ == "__main__":
    rig("front", (70, 100, 452, 548), [(60, 250), (322, 245), (195, 350)], [(147, 80), (162, 21), (172, 13), (268, 13), (277, 24), (252, 80)], (333, 333), 196, [(0, 57), (382, 57)], [(74, 0), (306, 0), (306, 78), (74, 78)])
    rig("three", (484, 100, 846, 548), [(48, 250), (185, 350)], [(127, 81), (142, 21), (153, 12), (242, 6), (251, 16), (226, 81)], (332, 334), 163, [(0, 60), (112, 53), (233, 51), (300, 60)], [(66, 0), (290, 0), (290, 58), (236, 77), (66, 79)], [(115, 175, 33), (171.5, 176.5, 35)])
    # ---- the S mark and its missing part
    m = cv2.imread(H + "/brand/logo-mark.png", -1).astype("f4"); al = m[..., 3] / 255; c = m[..., :3]
    ora = np.clip((c[..., 2] - c[..., 0] - 90) / 100, 0, 1) * al; ys, xs = np.where(ora > .5); x, y, w, h = xs.min(), ys.min(), np.ptp(xs) + 1, np.ptp(ys) + 1; q = np.s_[y - 6:y + h + 6, x - 6:x + w + 6]
    A = cv2.resize(ora[q], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC).clip(0, 1); A = np.clip((cv2.GaussianBlur(A, (0, 0), 2) - .5) * 3 + .5, 0, 1); save("part", bgr("#ff5a1f"), A, False); print("part", w, h, "at", x, y)
    save("mark_empty", over(c, bgr("#12263f"), cv2.dilate(ora, np.ones((9, 9))).clip(0, 1)), al, False)
    # ---- the full logo: each letter rebuilt from its own cream face, with the outline and the diagonal block shadow of the artwork
    U = 2; g = cv2.resize(cv2.imread(H + "/brand/logo-full.webp").astype("f4"), None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); navy, cream, blue, yel, ora = [bgr(v) for v in ("#12263f", "#fcebcb", "#2f67bf", "#f5b73c", "#ff5a1f")]
    L = np.stack([((g - p) ** 2).sum(-1) for p in (navy, cream, blue, yel, ora)], -1).argmin(-1); soft = lambda m: cv2.GaussianBlur(m.astype("f4"), (0, 0), 1.1)
    def block(m, line, depth):                                                                    # outline, then the outline pushed down and to the right
        o = cv2.dilate(m.astype("u1"), ell(int(round(line * U)))); r = o.copy()
        for k in range(1, int(depth * U) + 1): r[k:, k:] |= o[:-k, :-k]
        return r > 0
    n, C, S = comps(L == 1); I = sorted([i for i in range(1, n) if S[i, 4] > 4000 * U and S[i, 0] > 10], key=lambda i: S[i, 0]); whole = np.zeros(L.shape + (3,), "f4") + cream; pos = {}
    n0, C0, S0 = comps(L == 0); J = sorted([i for i in range(1, n0) if S0[i, 4] > 4000 and S0[i, 1] > 1480], key=lambda i: S0[i, 0])
    # panel: blue and yellow field with frame and shadow, without letters
    field = np.zeros(L.shape, "u1"); X0, Y0, X1, Y1, R = 352 * U, 311 * U, 1620 * U, 899 * U, 66 * U; cv2.rectangle(field, (X0 + R, Y0), (X1 - R, Y1), 1, -1); cv2.rectangle(field, (X0, Y0 + R), (X1, Y1 - R), 1, -1); [cv2.circle(field, q, R, 1, -1) for q in ((X0 + R, Y0 + R), (X1 - R, Y0 + R), (X0 + R, Y1 - R), (X1 - R, Y1 - R))]
    fr = block(field, 14, 0); sh = np.zeros_like(fr); k = 28 * U; sh[k:, k:] = fr[:-k, :-k]; yy = np.mgrid[:L.shape[0], :L.shape[1]][0]; inn = np.where((yy < 709 * U)[..., None], blue, np.where((yy > 722 * U)[..., None], yel, navy)); pc = over(np.zeros_like(whole) + navy, inn, soft(field)); pa = soft(fr | sh)
    pos["panel"] = save("logo_panel", pc, pa); whole = over(whole, pc, pa); names = "S T O R Y".split() + [f"n{i}" for i in range(len(J))]
    big = np.zeros(L.shape, bool)
    for i in I: big |= block(C == i, 14, 47 - 14)
    for nm, i in zip(names, I): m = C == i; b = block(m, 14, 47 - 14); c = over(np.zeros_like(whole) + navy, cream, soft(m)); pos[nm] = save("logo_" + nm, c, soft(b)); 
    for i in I: whole = over(whole, navy, soft(block(C == i, 14, 47 - 14)))
    for i in I: whole = over(whole, cream, soft(C == i))
    for nm, i in zip(names[5:], J): m = soft(C0 == i); pos[nm] = save("logo_" + nm, navy, m); whole = over(whole, navy, m)
    whole = over(whole, ora, soft(L == 4)); d = np.abs(whole - g).max(-1); print("logo rebuilt, share of pixels that differ visibly from the original:", round(float((d > 40).mean()) * 100, 2), "%"); 
    import json; json.dump({k: [int(x) for x in v] for k, v in pos.items()}, open(O + "/logo.json", "w")); print(pos)
