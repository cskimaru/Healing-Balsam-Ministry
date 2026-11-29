"""Softens a bright image (poster, banner) into the site's palette: moss/sage greens, honey gold, misty blues.
Skin tones and browns are left almost untouched.
Usage: python3 tools/soften_image.py INPUT OUTPUT [width]"""
import sys, numpy as np
from PIL import Image
def soften(img):
    hsv = np.asarray(img.convert('RGB').convert('HSV')).astype(float)
    H, S, V = hsv[..., 0]*360/255, hsv[..., 1]/255, hsv[..., 2]/255
    def band(lo, hi, feather=8):   # smooth 0..1 weight for hue range
        return np.clip(np.minimum(H-lo, hi-H)/feather + .5, 0, 1)
    g, y, b = band(75, 170), band(40, 72), band(175, 260)
    o = np.clip(1-g-y-b, 0, 1)
    tH = g*(135+(H-120)*.25) + y*(41+(H-55)*.2) + b*(178+(H-215)*.3) + o*H
    tS = S*(g*.48 + y*.62 + b*.38 + o*.85)
    tV = g*np.clip(V*.92+.05, 0, 1) + y*V*.9 + b*V + o*V
    out = np.stack([(tH % 360)*255/360, np.clip(tS, 0, 1)*255, np.clip(tV, 0, 1)*255], -1).astype('uint8')
    return Image.fromarray(out, 'HSV').convert('RGB')
if __name__ == '__main__':
    im = soften(Image.open(sys.argv[1]))
    if len(sys.argv) > 3:
        w = int(sys.argv[3]); im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(sys.argv[2], quality=80)
