#!/usr/bin/env python3
"""
يولّد أصول الشعار للموقع من source/logo-512.png (خلفية بيضاء مصمتة):
- شعار شفاف: تُزال الخلفية البيضاء المتصلة (المناطق البيضاء الكبيرة)، مع إبقاء البياض الصغير داخل الرسم وتنعيم الحواف.
- favicon وapple-touch-icon وصورة المشاركة og-image 1200x630.
"""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
CO = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))["company"]
SITE = os.path.join(HERE, "..", "GitHubPages")
OUT = os.path.join(SITE, "shared", "img")
os.makedirs(OUT, exist_ok=True)

src = Image.open(os.path.join(HERE, "source", "logo-512.png")).convert("RGB")
a = np.asarray(src).astype(np.float64)
m = a.min(axis=2)

white = m >= 240
lab, n = ndimage.label(white)
sizes = ndimage.sum(white, lab, range(1, n + 1))
bg = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 400])

band = ndimage.binary_dilation(bg, iterations=3) & ~bg
alpha = np.ones(m.shape)
alpha[bg] = 0.0
soft = np.clip((255 - m) / 70.0, 0, 1)
alpha[band] = np.maximum(soft[band], 0.0)
rgb = a.copy()
ab = np.clip(alpha, 1e-3, 1)[..., None]
fix = np.clip((a - (1 - ab) * 255) / ab, 0, 255)
rgb[band] = fix[band]
logo = Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA")
logo.save(os.path.join(OUT, "logo-512.png"), optimize=True)
logo.resize((192, 192), Image.LANCZOS).save(os.path.join(OUT, "logo-192.png"), optimize=True)
logo.resize((96, 96), Image.LANCZOS).save(os.path.join(OUT, "logo-96.png"), optimize=True)
logo.resize((32, 32), Image.LANCZOS).save(os.path.join(OUT, "favicon-32.png"))
logo.resize((48, 48), Image.LANCZOS).save(os.path.join(SITE, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

ap = Image.new("RGBA", (180, 180), (255, 255, 255, 255))
ap.alpha_composite(logo.resize((150, 150), Image.LANCZOS), (15, 15))
ap.convert("RGB").save(os.path.join(OUT, "apple-touch-icon.png"))

W, H = 1200, 630
yy, xx = np.mgrid[0:H, 0:W].astype(float)
t = np.clip(xx / W * 0.75 + yy / H * 0.25, 0, 1)[..., None]
c1, c2 = np.array([27, 16, 56.]), np.array([15, 61, 122.])
bgimg = Image.fromarray((c1 * (1 - t) + c2 * t).astype(np.uint8), "RGB").convert("RGBA")
bgimg.alpha_composite(logo.resize((470, 470), Image.LANCZOS), (90, 80))

def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

d = ImageDraw.Draw(bgimg)
d.text((620, 220), CO["name_en"], font=font(66), fill=(255, 255, 255))
d.rectangle((624, 320, 744, 324), fill=(123, 211, 72))
d.text((622, 350), CO["tagline_en"], font=font(44), fill=(207, 220, 245))
bgimg.convert("RGB").save(os.path.join(OUT, "og-image.png"), optimize=True)
print("logo assets done")
