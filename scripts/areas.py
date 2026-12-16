"""Two measurements of each 2026 outline: Sentinel-2 10 m and Landsat 30 m, and the Sentinel-2 spread 2024-2026."""
import sys, csv; sys.path.insert(0,'.')
from common import *
M = dict(np.load(os.path.join(WORK, 'outline_masks_2026.npz')))
b30, _ = load(1984, 'landsat')
stats = {r['zone']: r for r in csv.DictReader(open(os.path.join(WORK, 'outline_stats_2026.csv')))}
s2 = {y: load(y, 'sentinel2')[0] for y in (2024, 2025, 2026)}
ls = {y: load(y, 'landsat')[0] for y in (2024, 2025, 2026)}
b10 = np.repeat(np.repeat(b30, 3, 0), 3, 1)
rows = []
for z, m in M.items():
    near = ndi.binary_dilation(m, iterations=3)  # the outline and 30 m around it
    h, w = b30.shape
    m30 = ndi.binary_dilation(m[:h*3, :w*3].reshape(h, 3, w, 3).any(axis=(1, 3)), iterations=1)
    a_s2 = {y: float((~s2[y] & near & b10[:near.shape[0], :near.shape[1]]).sum() * 100 / 1e6) for y in s2}
    a_ls = {y: float((~ls[y] & m30 & b30).sum() * 900 / 1e6) for y in ls}
    rows.append(dict(zone=z, s2_2026=round(a_s2[2026], 3), s2_2025=round(a_s2[2025], 3), s2_2024=round(a_s2[2024], 3),
                     landsat_2026=round(a_ls[2026], 3), landsat_2025=round(a_ls[2025], 3), outline_km2=stats[z]['area_km2'],
                     perimeter_km=stats[z]['perimeter_km'], hull_km2=stats[z]['hull_km2'], parts=stats[z]['parts']))
    print(rows[-1])
with open(os.path.join(WORK, 'areas2.csv'), 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
