"""Shared grid and loaders. The grid is the one of taza-ae/dubai-coastline (UTM 40N, 10 m and 30 m)."""
import numpy as np, json, math, os
from scipy import ndimage as ndi
from pyproj import Transformer
# Yearly sea masks made by taza-ae/dubai-coastline (scripts/build.py run): set COAST_CACHE to its cache folder.
COAST_CACHE = os.environ.get("COAST_CACHE", os.path.join(os.path.dirname(__file__), "..", "..", "dubai-coastline", "cache"))
YEARS = os.path.join(COAST_CACHE, "years")
ZONES_FILE = os.environ.get("COAST_ZONES", os.path.join(COAST_CACHE, "..", "zones.geojson"))
WORK = os.environ.get("WORK", os.path.join(os.path.dirname(__file__), "..", "work"))
os.makedirs(WORK, exist_ok=True)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
AOI = (54.88, 24.92, 55.42, 25.36); EPSG = 32640
def grid(res):
    from rasterio.transform import from_origin
    t = Transformer.from_crs(4326, EPSG, always_xy=True)
    xs, ys = [], []
    for lon in (AOI[0], AOI[2]):
        for lat in (AOI[1], AOI[3]):
            x, y = t.transform(lon, lat); xs.append(x); ys.append(y)
    x0 = math.floor(min(xs)/30)*30; y1 = math.ceil(max(ys)/30)*30
    x1 = math.ceil(max(xs)/30)*30; y0 = math.floor(min(ys)/30)*30
    return from_origin(x0, y1, res, res), int((x1-x0)/res), int((y1-y0)/res)
def load(y, src):
    p = os.path.join(YEARS, f"{y}-{src}.npz")
    if not os.path.exists(p): return None, None
    z = np.load(p); sh = tuple(z["shape"])
    sea = np.unpackbits(z["sea"])[: sh[0]*sh[1]].reshape(sh).astype(bool)
    return sea, z["freq"].astype("f4")
TO_LL = Transformer.from_crs(EPSG, 4326, always_xy=True)
TO_XY = Transformer.from_crs(4326, EPSG, always_xy=True)
def rc_to_ll(res, r, c):
    tr, w, h = grid(res)
    x = tr.c + (c+0.5)*res; y = tr.f - (r+0.5)*res
    return TO_LL.transform(x, y)
def ll_to_rc(res, lon, lat):
    tr, w, h = grid(res); x, y = TO_XY.transform(lon, lat)
    c, r = ~tr * (x, y); return int(r), int(c)
def rgb_crop(year, src, lon, lat, half_m, out, overlay=None):
    from PIL import Image
    res = 10 if src == 'sentinel2' else 30
    a = np.load(os.path.join(YEARS, f"{year}-{src}.rgb.npy"), mmap_mode='r')
    r, c = ll_to_rc(res, lon, lat); k = int(half_m/res)
    r0, c0 = max(r-k,0), max(c-k,0)
    sub = np.nan_to_num(np.asarray(a[:, r0:r+k, c0:c+k]).astype('f4')).transpose(1,2,0)
    sub = np.clip(sub/0.25, 0, 1)**0.8
    im = (sub*255).astype('u1')
    if overlay is not None:
        ov = overlay[r0:r+k, c0:c+k]
        edge = ov & ~ndi.binary_erosion(ov)
        im[edge] = (255,40,40)
    Image.fromarray(im).resize((im.shape[1]*max(1,600//im.shape[1]), im.shape[0]*max(1,600//im.shape[1])), 0).save(out)
