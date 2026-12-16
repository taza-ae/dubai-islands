"""2026 reclaimed-land outlines per project (Sentinel-2, 10 m), plus perimeter and outer footprint."""
import sys, json, csv; sys.path.insert(0,'.')
from zones import *
from rasterio.features import shapes
from shapely.geometry import shape as sh, mapping, MultiPolygon
from shapely.ops import unary_union, transform as st
Y = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
base30, _ = load(1984, 'landsat'); base10 = np.repeat(np.repeat(base30, 3, 0), 3, 1)
sea, _ = load(Y, 'sentinel2'); b = base10[:sea.shape[0], :sea.shape[1]]
tr, w, h = grid(10)
dist84 = ndi.distance_transform_edt(b) * 10  # metres to the nearest 1984 land
feats, stats = [], []
masks_out = {}
SEEDS = {'burj-al-arab': (55.1853, 25.1412)}
for z, m in masks(10):
    rec = ~sea & m & b
    l, n = ndi.label(rec); sz = np.bincount(l.ravel()); sz[0] = 0
    rec = (sz >= 50)[l] & (l > 0)   # parts under 0.5 ha (slivers of beach, piers) are left out
    # beach that grew along the old shore is not a project: keep parts that reach at least 150 m from the 1984 land
    l, n = ndi.label(rec)
    if n:
        far = ndi.maximum(dist84, l, index=np.arange(1, n + 1)) >= 150
        rec = np.concatenate([[False], far])[l]
    if z in SEEDS:  # keep only the piece of land at a named point
        l, n = ndi.label(rec); r0, c0 = ll_to_rc(10, *SEEDS[z])
        k = l[max(r0-3,0):r0+4, max(c0-3,0):c0+4].max()
        rec = (l == k) & (k > 0)
    masks_out[z] = rec
    if rec.sum() == 0: continue
    polys = [sh(g) for g, v in shapes(rec.astype('u1'), mask=rec, transform=tr) if v == 1]
    u = unary_union(polys)
    area = u.area
    perim = u.length
    hull = u.convex_hull.area
    simp = u.simplify(5)
    ll = st(TO_LL.transform, simp)
    ll = st(lambda x, y, z=None: (np.round(x, 6), np.round(y, 6)), ll)
    nparts = len(u.geoms) if hasattr(u, 'geoms') else 1
    feats.append({'type': 'Feature', 'properties': {'id': z, 'year': Y, 'source': 'Sentinel-2 (Copernicus), 10 m', 'area_km2': round(area / 1e6, 3), 'parts': nparts}, 'geometry': mapping(ll)})
    stats.append(dict(zone=z, area_km2=round(area/1e6, 4), perimeter_km=round(perim/1e3, 2), hull_km2=round(hull/1e6, 3), parts=nparts))
    print(stats[-1], flush=True)
json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(WORK, f'outlines_{Y}.geojson'), 'w'), separators=(',', ':'))
with open(os.path.join(WORK, f'outline_stats_{Y}.csv'), 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(stats[0])); wr.writeheader(); wr.writerows(stats)

np.savez_compressed(os.path.join(WORK, f'outline_masks_{Y}.npz'), **masks_out)
