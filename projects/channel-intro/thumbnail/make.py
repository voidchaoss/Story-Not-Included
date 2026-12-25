"""Set the words on the thumbnail picture, in the reference typography. Run: python make.py"""
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "../../../.claude/skills/video-production-workflow/assets/fonts")
W, T, CREAM = 2160, 3840, (246, 236, 217)
raw = np.asarray(Image.open(f"{H}/picture.webp").convert("RGB")).copy()
# the small star at the bottom right, taken out at the user's request: blue paper from just above it, blended to the shading around the spot
CX, CY, R, UP = 937, 1812, 56, 150
m = np.zeros((2 * R + 9,) * 2, np.uint8); cv2.circle(m, (R + 4, R + 4), R, 255, -1); k = R + 4
raw = cv2.seamlessClone(raw[CY - UP - k:CY - UP + k + 1, CX - k:CX + k + 1].copy(), raw, m, (CX, CY), cv2.NORMAL_CLONE)
pic = Image.fromarray(raw).resize((W, T), Image.LANCZOS)

def line(words, font, width=None, height=None, base=0, x=None):
    """Ink of one line: fitted to a width, or to a capital height, standing on the baseline."""
    f = ImageFont.truetype(f"{F}/{font}", 1000); a, b, c, d = f.getbbox(words, anchor="ls")
    s = 1000 * (width / (c - a) if width else height / -b); f = ImageFont.truetype(f"{F}/{font}", round(s)); a, b, c, d = f.getbbox(words, anchor="ls")
    m = Image.new("L", (W, T)); left = (W - (c - a)) / 2 - a if x is None else x - a
    ImageDraw.Draw(m).text((left, base), words, font=f, fill=255, anchor="ls"); print(words, "x", round(left + a), "-", round(left + c), "y", round(base + b), "-", round(base + d)); return m

ink = Image.fromarray(np.maximum(line("MISSING?", "Anton-Regular.ttf", width=1890, base=1270), line("what’s", "VoiceSerif-600i.ttf", height=340, base=712)))
a = np.asarray(ink, np.float32)[..., None] / 255
sh = lambda r, dy, o: np.roll(np.asarray(ink.filter(ImageFilter.GaussianBlur(r)), np.float32), dy, 0)[..., None] / 255 * o
o = np.asarray(pic, np.float32); o = o * (1 - sh(46, 26, .34)) * (1 - sh(10, 8, .22))          # a soft shadow, as in the film on dark pictures
g = np.random.default_rng(4); n = Image.fromarray((g.normal(0, 1, (T // 2, W // 2)) * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, T), Image.BICUBIC)
paper = np.array(CREAM, np.float32) * (1 + (np.asarray(n, np.float32)[..., None] - 128) / 128 * .05)   # the film's grain, so the letters sit in the same paper
o = o * (1 - a) + paper * a
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(f"{H}/thumbnail.jpg", quality=92, subsampling=0, optimize=True)
