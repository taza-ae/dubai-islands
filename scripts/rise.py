"""Share of each project's 2026 outline that was land, year by year (Landsat 30 m and Sentinel-2 10 m)."""
import sys, csv; sys.path.insert(0,'.')
from common import *
M = dict(np.load(os.path.join(WORK, 'outline_masks_2026.npz')))
b30, _ = load(1984, 'landsat'); b10 = np.repeat(np.repeat(b30, 3, 0), 3, 1)
FAR = {}
for z, m in M.items():
    d = ndi.distance_transform_edt(b10[:m.shape[0], :m.shape[1]]) * 10
    FAR[z] = m & (d >= 150)   # the part of the outline at least 150 m out from the 1984 shore
rows = []
for y in range(1984, 2027):
    for src in ('landsat', 'sentinel2'):
        sea, _ = load(y, src)
        if sea is None: continue
        for z, m in M.items():
            out = {}
            for k, mm in (('share_of_2026_outline', m), ('share_offshore_part', FAR[z])):
                if src == 'landsat':
                    h, w = sea.shape
                    mm = mm[:h*3, :w*3].reshape(h, 3, w, 3).mean(axis=(1, 3)) >= 0.5
                out[k] = round(float((~sea)[mm].mean()), 3) if mm.any() else ''
            rows.append(dict(zone=z, year=y, source=src, **out))
with open(os.path.join(WORK, 'rise.csv'), 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
