import sys, csv; sys.path.insert(0,'.')
from zones import *
from islands import islands
W_LON, E_LON = 54.90, 55.345   # rough Dubai coast: Abu Dhabi side near Ghantoot to the tip of Al Mamzar
def centroids(lab, n, res):
    idx = np.arange(1, n + 1)
    rc = ndi.center_of_mass(np.ones_like(lab, bool), lab, idx)
    return {i: rc_to_ll(res, r, c) for i, (r, c) in zip(idx, rc)}
rows = []
world = dict(masks(10))['the-world']; world30 = dict(masks(30))['the-world']
for y, src in [(2026, 'sentinel2'), (2026, 'landsat'), (2010, 'landsat'), (2017, 'sentinel2')]:
    for defn, cut, cr in [('ringed by sea, every link counts as land', 0, False), ('ringed by sea, links narrower than about 60 m ignored', 30, True)]:
        lab, res, main, sizes = islands(y, src, cut, cr)
        n = lab.max(); cen = centroids(lab, n, res)
        wm = world if res == 10 else world30
        inw = np.bincount(lab[wm].ravel(), minlength=n + 1) > 0
        for thr_ha in (0.1, 1, 10):
            ok = [i for i in range(1, n + 1) if i != main and sizes[i] * res * res >= thr_ha * 1e4 and W_LON <= cen[i][0] <= E_LON]
            rows.append(dict(year=y, source=src, definition=defn, min_size_ha=thr_ha, count_dubai_coast=len(ok),
                             count_in_the_world=sum(1 for i in ok if inw[i]), area_km2=round(float(sum(sizes[i] for i in ok) * res * res / 1e6), 2)))
            print(rows[-1], flush=True)
with open(os.path.join(WORK, 'counts.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
