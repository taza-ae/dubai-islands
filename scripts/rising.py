"""img/rising.gif: Dubai's coast 1984-2026, land added since 1984 lit in the colour of its year (Landsat, 30 m)."""
import sys, os; sys.path.insert(0, '.')
from common import *
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
F = "/System/Library/Fonts/HelveticaNeue.ttc"   # the pictures use Helvetica Neue; elsewhere DejaVu Sans stands in
def font(s, b=True):
    if os.path.exists(F): return ImageFont.truetype(F, s, index=1 if b else 0)
    return ImageFont.truetype("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf", s)
birth = np.load(os.path.join(WORK, 'birth30.npy'))
base, _ = load(1984, 'landsat'); base = ~base
# crop: Palm Jebel Ali to Dubai Islands
r0, c0 = ll_to_rc(30, 54.93, 25.37); r1, c1 = ll_to_rc(30, 55.36, 24.955)
r0 = max(r0, 0)
birth = birth[r0:r1, c0:c1]; base = base[r0:r1, c0:c1]
# rotate so the coast runs left-right: the coast runs SW-NE at about 40 degrees
RAMP = [(0.0, (52, 98, 168)), (0.35, (64, 160, 196)), (0.7, (127, 214, 194)), (1.0, (248, 236, 196))]
def ramp(t):
    for (a, ca), (b, cb) in zip(RAMP, RAMP[1:]):
        if t <= b:
            u = (t - a) / (b - a); return tuple(round(x + (y - x) * u) for x, y in zip(ca, cb))
    return RAMP[-1][1]
SEA, LAND, INK = np.array((14, 46, 84)), np.array((58, 72, 92)), (12, 33, 60)
years = [y for y in range(1984, 2027) if y != 1985]
frames = []
LABELS = [('Palm Jebel Ali', 54.99, 25.06, -40, -10), ('Jebel Ali Port', 55.05, 25.05, 30, -20), ('Palm Jumeirah', 55.13, 25.148, -50, -6),
          ('The World', 55.17, 25.27, -30, -6), ('Naïa Island', 55.205, 25.18, -100, -4), ('Dubai Islands', 55.29, 25.35, -120, -6)]
h, w = birth.shape
k = 760 / w
for y in years + [2026] * 12:
    img = np.empty((h, w, 3), 'u1'); img[:] = SEA; img[base] = LAND
    for yy in range(1986, y + 1):
        m = birth == yy
        if m.any(): img[m] = ramp((yy - 1986) / 40)
    if y < 2026 or True:
        new = birth == y
        img[new] = (255, 255, 255)
    im = Image.fromarray(img).resize((round(w * k), round(h * k)), Image.LANCZOS)
    canvas = Image.new('RGB', (im.width, im.height + 70), INK); canvas.paste(im, (0, 70))
    d = ImageDraw.Draw(canvas)
    d.text((20, 14), str(y), font=font(40), fill=(255, 255, 255))
    added = ((birth > 0) & (birth <= y)).sum() * 900 / 1e6
    d.text((150, 18), "Dubai's coast", font=font(18), fill=(160, 190, 210))
    d.text((150, 40), f"new land since 1984 in this view: {added:.0f} km²", font=font(18, False), fill=(127, 214, 194))
    d.text((im.width - 205, im.height + 48), "Taza · taza.ae · Landsat", font=font(14, False), fill=(160, 190, 210))
    # year ramp
    for i in range(160):
        d.line([(560 + i, 30), (560 + i, 42)], fill=ramp(i / 159))
    d.text((520, 26), "1986", font=font(13, False), fill=(160, 190, 210)); d.text((726, 26), "2026", font=font(13, False), fill=(160, 190, 210))
    if y == 2026:
        for name, lon, lat, dx, dy in LABELS:
            rr, cc = ll_to_rc(30, lon, lat); px, py = (cc - c0) * k, (rr - r0) * k + 70
            d.text((px + dx, py + dy), name, font=font(15), fill=(255, 255, 255))
    frames.append(canvas.convert('P', palette=Image.ADAPTIVE, colors=64))
FR = os.path.join(os.path.dirname(os.path.dirname(OUT)), 'docs', 'frames'); os.makedirs(FR, exist_ok=True)
for y, fr in zip(years, frames): fr.save(os.path.join(FR, f'{y}.png'), optimize=True)
frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=[260] * (len(frames) - 1) + [1800], loop=0, optimize=True)
frames[-1].convert('RGB').save(OUT.replace('.gif', '-2026.png'))
print(len(frames), os.path.getsize(OUT) // 1024, 'KB', canvas.size)
