"""One trading stamp, sharper than any single one in the photograph: the sheet in loc_2016647326.tif shows the same printed stamp many times.
Each whole stamp is flattened, lined up with the others and averaged, which removes the film grain and keeps the print. Nothing is drawn."""
import sys, cv2, numpy as np
P = sys.argv[1]; A = cv2.imread(f"{P}/assets/raw/loc_2016647326.tif", 0)[3590:4000, 1930:2580].astype("f4") / 255
G = [[(73, 30), (68, 87), (61, 155), (55, 228), (50, 298), (44, 368)], [(176, 23), (170, 83), (164, 153), (157, 226), (150, 295), (143, 367)], [(287, 37), (284, 97), (277, 170), (272, 238), (263, 310)], [(394, 58), (390, 122), (385, 192), (381, 250)], [(500, 82), (498, 145), (492, 210)]]
H = [[(50, 28), (100, 21), (175, 21), (287, 36), (394, 58), (500, 81)], [(50, 92), (100, 83), (175, 84), (284, 98), (390, 122), (498, 146)], [(60, 157), (110, 154), (164, 155), (277, 170), (385, 195), (490, 220)], [(55, 230), (110, 225), (157, 227), (272, 241), (381, 268)], [(50, 300), (100, 295), (150, 296), (263, 311)], [(44, 372), (100, 366), (143, 368)]]
gx = lambda i, y: np.interp(y, [p[1] for p in G[i]], [p[0] for p in G[i]])
def hy(j, x): q = np.polyfit([p[0] for p in H[j]], [p[1] for p in H[j]], 2 if len(H[j]) < 5 else 3); return np.polyval(q, x)
W, HH = 960, 600; u, v = np.meshgrid(np.linspace(0, 1, W), np.linspace(0, 1, HH)); cells = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1), (2, 1), (0, 2), (1, 2), (0, 3), (0, 4)]; T = []
for c, r in cells:
    y = np.full_like(u, (hy(r, G[c][0][0]) + hy(r + 1, G[c][0][0])) / 2)
    for _ in range(12): x = gx(c, y) * (1 - u) + gx(c + 1, y) * u; y = hy(r, x) * (1 - v) + hy(r + 1, x) * v
    q = cv2.remap(A, x.astype("f4"), y.astype("f4"), cv2.INTER_CUBIC); lo = cv2.GaussianBlur(q, (0, 0), 130); T.append(q - lo + .5)
m = np.zeros((HH, W), "u1"); m[50:-50, 60:-60] = 255; ref = T[5]; crit = (3, 80, 1e-6)
for it in range(4):
    al = []
    for q in T:
        try: cc, M = cv2.findTransformECC(cv2.GaussianBlur(ref, (0, 0), 7), cv2.GaussianBlur(q, (0, 0), 7), np.eye(2, 3, dtype="f4"), cv2.MOTION_AFFINE, crit, m, 5)
        except cv2.error: cc, M = 0, None
        if M is None or cc < .25: continue
        al.append((cc, cv2.warpAffine(q, M, (W, HH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)))
    ref = sum(c * a for c, a in al) / sum(c for c, _ in al); print(it, len(al), " ".join(f"{c:.2f}" for c, _ in al))
b = ref + 1.3 * (ref - cv2.GaussianBlur(ref, (0, 0), 6)); lo, hi = np.percentile(b, (1, 97)); b = np.clip((b - lo) / (hi - lo), 0, 1); cv2.imwrite(sys.argv[2], (b * 255).astype("u1"))
cv2.imwrite(sys.argv[2].replace(".png", "_one.png"), (np.clip(T[5], 0, 1) * 255).astype("u1"))
