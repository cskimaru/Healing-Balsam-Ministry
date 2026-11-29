"""Recolours the original Healing Balsam logo into the site's soft palette (same design, softer colours).
Usage: python3 tools/recolour_logo.py assets/img/prophecy-studies.webp  (writes assets/img/logo-soft*.webp/png)"""
import sys, numpy as np
from PIL import Image, ImageDraw
src = Image.open(sys.argv[1]).convert('RGB')
if src.size != (512, 512):                      # crop the round logo from the prophecy poster
    cx, cy, r = 122, 112, 104
    src = src.crop((cx-r, cy-r, cx+r, cy+r)).resize((512, 512), Image.LANCZOS)
hsv = np.asarray(src.convert('HSV')).astype(float)
H, S, V = hsv[..., 0]*360/255, hsv[..., 1]/255, hsv[..., 2]/255
green  = (H > 70) & (H < 170)
yellow = (H >= 30) & (H <= 70)
blue   = (H >= 170) & (H < 260)
# greens -> moss / sage (hue ~135, much less saturation, slightly lifted)
H = np.where(green, 135 + (H-120)*.25, H)
S = np.where(green, S*.46, S)
V = np.where(green, np.clip(V*.92+.06, 0, 1), V)
# bright yellow -> muted honey gold
H = np.where(yellow, 41 + (H-50)*.2, H)
S = np.where(yellow, S*.62, S)
V = np.where(yellow, V*.86, V)
# globe blue -> soft misty blue-green
H = np.where(blue, 175 + (H-210)*.3, H)
S = np.where(blue, S*.35, S)
# everything else just a little softer
other = ~(green | yellow | blue)
S = np.where(other, S*.7, S)
out = np.stack([(H % 360)*255/360, np.clip(S, 0, 1)*255, np.clip(V, 0, 1)*255], -1).astype('uint8')
img = Image.fromarray(out, 'HSV').convert('RGB')
m = Image.new('L', (2048, 2048), 0); ImageDraw.Draw(m).ellipse((0, 0, 2047, 2047), fill=255)
img.putalpha(m.resize((512, 512), Image.LANCZOS))
d = 'assets/img/'
img.save(d+'logo-soft-512.png', optimize=True)
img.resize((160, 160), Image.LANCZOS).save(d+'logo-soft.webp', quality=90)
img.resize((192, 192), Image.LANCZOS).quantize(colors=160, method=Image.FASTOCTREE).save(d+'icon-192.png', optimize=True)
img.quantize(colors=200, method=Image.FASTOCTREE).save(d+'icon-512.png', optimize=True)
img.resize((48, 48), Image.LANCZOS).save(d+'favicon.png', optimize=True)
a = Image.new('RGBA', (180, 180), (251, 250, 246, 255)); a.alpha_composite(img.resize((160, 160), Image.LANCZOS), (10, 10))
a.convert('RGB').save(d+'apple-touch-icon.png', optimize=True)
print('done')
