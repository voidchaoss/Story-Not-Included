"""Own package labels and shop window pictures for the 3D props. python labels.py LABDIR WINDIR RAWDIR"""
import sys, os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
LAB, WIN, RAW = sys.argv[1:4]; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts"); ft = lambda n, s: ImageFont.truetype(f"{F}/{n}.ttf", s)
INK, CREAM, MANILA, GREEN, SAGE = "#17271f", "#efe8d8", "#d9b982", "#0f9d58", "#9fb0a4"
def t(d, xy, s, f, z, c): d.text(xy, s, font=ft(f, z), fill=c, anchor="mm")
def can(n, bg, band, word, small, ink):
    W, H = 2000, 900; im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im); d.rectangle((0, 250, W, 650), fill=band); d.rectangle((0, 40, W, 60), fill=ink); d.rectangle((0, H-60, W, H-40), fill=ink)
    for x in (250, 750, 1250, 1750): t(d, (x, 440), word, "Ultra-400", 116 if len(word) < 7 else 92, bg if band != CREAM else ink); t(d, (x, 150), small, "BarlowCondensed-700", 70, ink); d.ellipse((x-70, 690, x+70, 830), fill=band); t(d, (x, 760), "No. 2", "Yellowtail-400", 60, bg if band != CREAM else ink)
    im.save(f"{LAB}/{n}.png")
can("can1", CREAM, INK, "CORN", "WHOLE KERNEL", INK); can("can2", "#c9b07c", CREAM, "SOUP", "TOMATO", INK); can("can3", SAGE, INK, "PEAS", "SWEET GARDEN", INK)
def face(n, w, h, bg, rows, bars=()):
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im); [d.rectangle(b[:4], fill=b[4]) for b in bars]; [t(d, *r) for r in rows]; im.save(f"{LAB}/{n}.png")
face("milk_f", 660, 1200, CREAM, [((330, 520), "MILK", "Ultra-400", 190, CREAM), ((330, 800), "one quart", "Yellowtail-400", 130, INK), ((330, 200), "GRADE A", "BarlowCondensed-700", 96, INK)], [(0, 380, 660, 660, INK)]); face("milk_s", 660, 1200, CREAM, [((330, 800), "fresh", "Yellowtail-400", 150, INK)], [(0, 380, 660, 660, INK)])
face("cer_f", 960, 1410, "#c9b07c", [((480, 330), "CORN", "Ultra-400", 235, INK), ((480, 560), "FLAKES", "Ultra-400", 175, INK), ((480, 1010), "crisp!", "Yellowtail-400", 230, CREAM)], [(0, 770, 960, 1250, INK)]); face("cer_s", 330, 1410, "#b89f6c", [], [(0, 770, 330, 1250, INK)])
face("soap_f", 780, 1050, SAGE, [((390, 330), "SOAP", "Ultra-400", 190, INK), ((390, 620), "FLAKES", "Ultra-400", 130, CREAM), ((390, 880), "family size", "Yellowtail-400", 120, INK)], [(0, 500, 780, 740, INK)]); face("soap_s", 300, 1050, "#8fa196", [], [(0, 500, 300, 740, INK)])
def duo(n, box):
    a = cv2.imread(f"{RAW}/loc_{n}.tif", 0).astype("f4")/255; h, w = a.shape; a = a[int(box[1]*h):int(box[3]*h), int(box[0]*w):int(box[2]*w)]; lo, hi = np.percentile(a, (1, 99)); a = np.clip((a-lo)/(hi-lo), 0, 1)[..., None]; p = lambda c: np.array([int(c[i:i+2], 16) for i in (5, 3, 1)], "f4"); return p("#1b2a22")*(1-a) + p("#fff3d8")*a
def win(n, src, box, w, h): cv2.imwrite(f"{WIN}/{n}.png", cv2.resize(duo(src, box), (w, h), interpolation=cv2.INTER_AREA))
win("win_l", "2017657570", (.03, .05, .46, .93), 1000, 1240); win("win_r", "2017657526", (.44, .05, .97, .95), 1000, 1240); win("door", "2017657528", (.06, .05, .60, .95), 430, 1800)
