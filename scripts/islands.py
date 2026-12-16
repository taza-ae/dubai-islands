import sys; sys.path.insert(0,'.')
from common import *
from skimage.morphology import disk
from bridges import bridge_mask
def islands(year, src, cut_m=0, crossings=False):
    res = 10 if src == 'sentinel2' else 30
    sea, _ = load(year, src)
    if sea is None: return None
    land = ~sea
    if crossings:
        land = land & ~bridge_mask(sea, res)
    core = ndi.binary_opening(land, structure=disk(max(1, int(round(cut_m / res))))) if cut_m > 0 else land
    lab, n = ndi.label(core)
    olab, on = ndi.label(land)
    has = np.zeros(on + 1, bool); has[np.unique(olab[core])] = True; has[0] = False
    lost = (olab > 0) & ~has[olab]
    if lost.any():
        ll, ln = ndi.label(lost); lab = np.where(ll > 0, ll + n, lab); n += ln
    rest = (~sea) & (lab == 0)
    if rest.any():
        idx = ndi.distance_transform_edt(lab == 0, return_distances=False, return_indices=True)
        lab = np.where(rest, lab[tuple(idx)], lab)
    sizes = np.bincount(lab.ravel(), minlength=n + 1); sizes[0] = 0
    edge = np.unique(np.concatenate([lab[-1], lab[:, -1]])); edge = edge[edge > 0]
    main = edge[np.argmax(sizes[edge])]
    return lab, res, main, sizes
