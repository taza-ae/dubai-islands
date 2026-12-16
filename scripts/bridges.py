import sys; sys.path.insert(0,'.')
from common import *
def bridge_mask(sea, res, max_w=150, min_sea_ha=0.5):
    """Land lying between two separate pieces of sea, less than max_w metres across: bridges, causeways, dams.
    Two pieces of sea are separate when no sea pixel path (4-connected) joins them."""
    lab, n = ndi.label(sea)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    keep = sizes * res * res >= min_sea_ha * 1e4; keep[0] = False
    lab = np.where(keep[lab], lab, 0)
    d = int(round(max_w / 2 / res))
    # nearest sea label and distance, and the second nearest different label
    dist, idx = ndi.distance_transform_edt(lab == 0, return_indices=True)
    near = lab[tuple(idx)]
    # mask out each label in turn is too slow; use dilation of label image by max and min
    from scipy.ndimage import grey_dilation
    fp = np.ones((2*d+1, 2*d+1), bool)
    yy, xx = np.mgrid[-d:d+1, -d:d+1]; fp = (yy**2 + xx**2) <= d*d
    big = np.where(lab > 0, lab, 0)
    mx = grey_dilation(big, footprint=fp)
    mn = -grey_dilation(np.where(lab > 0, -lab, -(10**9)), footprint=fp)
    two = (mx > 0) & (mn < 10**9) & (mx != mn)
    return two & ~sea
if __name__ == '__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    y, src = int(sys.argv[1]), sys.argv[2]; res = 10 if src=='sentinel2' else 30
    sea, _ = load(y, src)
    b = bridge_mask(sea, res)
    np.save(f'bridges_{y}_{src}.npy', b)
    bl, bn = ndi.label(b); print('bridge pieces', bn)
    img = np.zeros(sea.shape + (3,), 'f4'); img[sea] = (0.75,0.85,0.95); img[~sea] = (0.86,0.83,0.76)
    img[ndi.binary_dilation(b, iterations=6)] = (1,0,0)
    fig, ax = plt.subplots(figsize=(24,22), dpi=70); ax.imshow(img); ax.axis('off')
    for i, sl in enumerate(ndi.find_objects(bl)):
        ax.text(sl[1].stop+5, sl[0].start, str(i+1), fontsize=7, color='darkred')
    plt.savefig(f'bridges_{y}_{src}.png', bbox_inches='tight')
