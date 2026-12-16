"""All outlines at one scale (img/one-scale.png): every 2026 outline drawn at 25 m per pixel, largest first."""
import sys, csv, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WORK
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]
M = dict(np.load(os.path.join(WORK, 'outline_masks_2026.npz')))
T = {r['id']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(OUT)), 'data', 'islands.csv'), encoding='utf-8'))}
ZID = {'naia-island': 'jumeirah-3-reclamation', 'unnamed-offshore-north': 'offshore-north'}
SHORT = {'unnamed-offshore-north': 'Unnamed sand island', 'port-rashid-maritime-city': 'Maritime City (Port Rashid)',
         'jebel-ali-port': 'Jebel Ali Port (since 1984)', 'dubai-harbour': 'Dubai Harbour', "burj-al-arab": "Burj Al Arab's island"}
F = "/System/Library/Fonts/HelveticaNeue.ttc"   # the pictures use Helvetica Neue; elsewhere DejaVu Sans stands in
def font(s, b=True):
    if os.path.exists(F): return ImageFont.truetype(F, s, index=1 if b else 0)
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf", s)
S = 2.5  # 10 m pixels per output pixel -> 25 m per pixel
INK, BG2, SAND, MINT, MUTED = (12, 33, 60), (9, 62, 96), (243, 231, 200), (127, 214, 194), (160, 190, 210)
items = []
for iid, r in T.items():
    m = M[ZID.get(iid, iid)]
    rr, cc = np.where(m); sub = m[rr.min():rr.max() + 1, cc.min():cc.max() + 1]
    im = Image.fromarray((sub * 255).astype('u1')).resize((max(1, round(sub.shape[1] / S)), max(1, round(sub.shape[0] / S))), Image.LANCZOS)
    items.append((float(r['area_km2']), iid, r, im))
items.sort(key=lambda t: -t[0])
W, pad, gap = 1800, 60, 46
rows, cur, x, rh = [], [], pad, 0
for it in items:
    w = max(it[3].width, 150, int(ImageDraw.Draw(Image.new('RGB',(9,9))).textlength(SHORT.get(it[1], it[2]['name_en']), font=font(19))) + 6)
    if x + w > W - pad and cur: rows.append((cur, rh)); cur, x, rh = [], pad, 0
    cur.append(it); x += w + gap; rh = max(rh, it[3].height)
rows.append((cur, rh))
H = 190 + sum(rh + 92 for _, rh in rows) + 90
img = Image.new('RGB', (W, H), INK)
g = np.linspace(0, 1, H)[:, None, None]
img = Image.fromarray((np.array(INK) * (1 - g) + np.array(BG2) * g).astype('u1').repeat(W, axis=1))
d = ImageDraw.Draw(img)
d.text((pad, 50), "Dubai's man-made islands and reclaimed land, all at one scale", font=font(40), fill=(255, 255, 255))
d.text((pad, 104), "Land added since 1984 at each project, seen by Sentinel-2 in 2026 (10 m pixels). 1 pixel = 25 m.", font=font(24, False), fill=MUTED)
y = 175
for cur, rh in rows:
    x = pad
    for area, iid, r, im in cur:
        w = max(im.width, 150, int(d.textlength(SHORT.get(iid, r['name_en']), font=font(19))) + 6)
        ox, oy = x + (w - im.width) // 2, y + rh - im.height
        glow = Image.new('L', img.size, 0); glow.paste(im, (ox, oy)); glow = glow.filter(ImageFilter.GaussianBlur(6))
        img.paste(Image.new('RGB', img.size, MINT), (0, 0), glow.point(lambda v: v * 0.35))
        img.paste(Image.new('RGB', im.size, SAND), (ox, oy), im)
        name = SHORT.get(iid, r['name_en'])
        d = ImageDraw.Draw(img)
        tw = d.textlength(name, font=font(19))
        d.text((x + (w - tw) / 2, y + rh + 12), name, font=font(19), fill=(255, 255, 255))
        from decimal import Decimal, ROUND_HALF_UP
        q = Decimal('0.01') if area < 1 else Decimal('0.1')
        val = f"{Decimal(r['area_km2']).quantize(q, ROUND_HALF_UP)} km²"
        if float(r['area_error_km2']) >= float(r['area_km2']): val = 'too small to measure'
        tw = d.textlength(val, font=font(18, False)); d.text((x + (w - tw) / 2, y + rh + 38), val, font=font(18, False), fill=MINT)
        x += w + gap
    y += rh + 92
# scale bar
d.line([(pad, H - 50), (pad + 200, H - 50)], fill=SAND, width=4)
d.text((pad + 215, H - 63), "5 km", font=font(20), fill=SAND)
d.text((W - pad - 360, H - 63), "Source: Taza (https://taza.ae), dubai-islands", font=font(18, False), fill=MUTED)
img.save(OUT, optimize=True)
print(img.size)
