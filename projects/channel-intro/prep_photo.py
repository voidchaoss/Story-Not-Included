"""Separates parts of the real photographs and prepares the living room. Run after cutout.py: python prep_photo.py"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); C = H + "/assets/cut/"; R = H + "/assets/raw/"
rd = lambda n: cv2.imread(C + n + ".webp", -1).astype("f4"); wr = lambda n, i: cv2.imwrite(C + n + ".webp", i.clip(0, 255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 93])
def poly(shape, pts, soft=1.2, k=16):
    m = np.zeros(shape[:2], "f4"); cv2.fillPoly(m, [np.round(np.array(pts, "f8") * k).astype("i4")], 1., cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), soft)
def smooth(P, n=3):
    P = np.array(P, "f8")
    for _ in range(n): Q = np.roll(P, -1, 0); P = np.stack([.75 * P + .25 * Q, .25 * P + .75 * Q], 1).reshape(-1, 2)
    return P
# the lid, taken off the yellow bowl along its lower rim
b = rd("bowl_yellow"); rim = [(-9, -9), (-9, 110), (60, 135), (108, 152), (124, 172), (143, 193), (200, 230), (300, 273), (400, 303), (500, 325), (600, 340), (700, 346), (780, 345), (850, 339), (920, 327), (1000, 303), (1030, 290), (1095, 240), (1095, -9)]
m = poly(b.shape, rim); lid = b.copy(); lid[..., 3] *= m; wr("lid", lid[:352]); print("lid", lid[:352].shape)
# the living room of 1955: without the slide's black edge. The framed picture on the wall is somebody's artwork, so it becomes blank paper
r = cv2.imread(R + "commons_134660747.jpg").astype("f4"); x0, y0, x1, y1 = 1176, 16, 1902, 1290
frame = poly(r.shape, [(1731, 286), (1873, 247), (1874, 470), (1735, 512)], .8)[..., None]; g = np.random.default_rng(3); paper = np.array([214, 230, 238], "f4") * (1 - .10 * np.linspace(0, 1, r.shape[0])[:, None, None]) + cv2.GaussianBlur(g.normal(0, 9, r.shape[:2]).astype("f4"), (0, 0), 1.2)[..., None]
r = r * (1 - frame) + paper * frame
tree = poly(r.shape, smooth([(1100, 380), (1195, 430), (1205, 500), (1200, 570), (1235, 600), (1262, 690), (1280, 790), (1262, 880), (1235, 960), (1268, 1010), (1262, 1060), (1215, 1110), (1185, 1150), (1240, 1165), (1235, 1190), (1100, 1200)], 2), .1) > .05
rr = cv2.inpaint(r.clip(0, 255).astype("u1"), tree.astype("u1"), 9, cv2.INPAINT_TELEA).astype("f4")[y0:y1, x0:x1]; k = 1.9; rr = cv2.resize(rr, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
dust = cv2.medianBlur(rr.clip(0, 255).astype("u1"), 5).astype("f4"); d = np.abs(rr - dust).max(-1, keepdims=True); rr = np.where(d > 42, dust, rr); rr = rr + .5 * (rr - cv2.GaussianBlur(rr, (0, 0), 2.2)); cv2.imwrite(C + "room.webp", rr.clip(0, 255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 92]); print("room", rr.shape)
# the party of 1958: print without the tablecloth's lettering, and the dealer on her own
p = cv2.imread(R + "flickr_9005266839.jpg").astype("f4"); k = 3; up = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); up = up + .35 * (up - cv2.GaussianBlur(up, (0, 0), 3))
cv2.imwrite(C + "party.webp", up[6 * k:398 * k, 2 * k:598 * k].clip(0, 255).astype("u1"), [cv2.IMWRITE_WEBP_QUALITY, 92])
D = [(400, 40), (414, 43), (425, 54), (429, 68), (425, 82), (418, 90), (416, 96), (424, 104), (431, 114), (436, 129), (437, 150), (429, 157), (431, 175), (430, 196), (431, 212), (436, 232), (439, 246), (424, 247), (414, 249), (411, 262), (407, 266), (405, 254), (392, 254), (389, 268), (384, 274), (375, 272), (377, 245), (379, 230), (372, 229), (355, 230), (335, 229), (318, 229), (310, 224), (307, 206), (302, 199), (300, 190), (305, 180), (314, 168), (325, 165), (338, 168), (350, 176), (361, 186), (370, 181), (381, 174), (384, 163), (383, 148), (383, 135), (384, 122), (385, 110), (385, 98), (381, 96), (381, 89), (377, 80), (379, 70), (380, 62), (376, 53), (381, 45), (390, 41)]
a = poly(up.shape, smooth(np.array(D) * k, 2), 2.2); o = np.dstack([up, a * 255]); o = o[38 * k:276 * k, 297 * k:442 * k].astype("f4"); h_ = o.shape[0]; o[..., 3] *= np.clip((h_ - np.arange(h_)) / (.20 * h_), 0, 1)[:, None] ** 1.2; wr("dealer", o)      # soft at the foot, where the table hid her; print("dealer", 145 * k, 238 * k)
# everyday objects: each loses a piece in the shape of the logo's orange part
t = cv2.imread(H + "/assets/brand/part.png", -1)[..., 3].astype("f4") / 255; f = .02
for n, cx, cy, size, rot in (("kettle", .60, .70, .34, -14), ("typewriter", .47, .60, .30, 10), ("camera", .66, .42, .33, 22), ("sewing", .52, .80, .30, -8), ("bulb", .60, .68, .27, 0), ("shoe", .50, .56, .33, 16)):
    q = rd(n); h, w = q.shape[:2]; s = size * w / t.shape[1]; M = cv2.getRotationMatrix2D((t.shape[1] / 2, t.shape[0] / 2), rot, s); M[:, 2] += (cx * w - t.shape[1] / 2, cy * h - t.shape[0] / 2); m = cv2.warpAffine(t, M, (w, h), flags=cv2.INTER_AREA)
    hole = q.copy(); hole[..., 3] *= 1 - m; wr(n + "_hole", hole); c = q.copy(); c[..., 3] *= m; ys, xs = np.where(m > .02); wr(n + "_piece", c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]); print(n, (w, h), "piece at", round((xs.min() + xs.max()) / 2 / w, 4), round((ys.min() + ys.max()) / 2 / h, 4), "w", round(np.ptp(xs) / w, 4), "cover", round(float((c[..., 3] > 200).sum() / (m > .8).sum()), 2))
