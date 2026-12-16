import sys, json; sys.path.insert(0,'.')
from common import *
from shapely.geometry import shape, box, mapping
cz = {f['properties']['zone']: shape(f['geometry']) for f in json.load(open(ZONES_FILE))['features']}
# (id, geometry): coastline project zones reused where they exist, boxes drawn by us elsewhere
Z = [
 ('palm-jumeirah', cz['palm-jumeirah']),
 ('palm-jebel-ali', cz['palm-jebel-ali']),
 ('the-world', cz['the-world']),
 ('dubai-islands', cz['dubai-islands']),
 ('bluewaters', cz['bluewaters']),
 ('dubai-harbour', cz['dubai-harbour']),
 ('jumeirah-bay', box(55.219, 25.2065, 55.245, 25.226)),
 ('pearl-jumeirah', box(55.217, 25.192, 55.247, 25.2065)),
 ('la-mer', box(55.231, 25.222, 55.256, 25.2375)),
 ('port-de-la-mer', box(55.240, 25.2375, 55.266, 25.251)),
 ('burj-al-arab', box(55.181, 25.138, 55.1885, 25.1445)),
 ('marsa-al-arab', box(55.184, 25.1445, 55.197, 25.152)),
 ('jumeirah-3-reclamation', box(55.188, 25.160, 55.222, 25.1905)),
 ('offshore-north', box(55.205, 25.340, 55.250, 25.3595)),
 ('port-rashid-maritime-city', cz['port-rashid-maritime-city']),
 ('jebel-ali-port', cz['jebel-ali-port']),
]
def zones():
    out, used = [], None
    for zid, g in Z:
        if used is not None: g = g.difference(used)
        used = g if used is None else used.union(g)
        out.append((zid, g))
    return out
def masks(res):
    from rasterio.features import rasterize
    from shapely.ops import transform as st
    tr, w, h = grid(res); t = TO_XY.transform
    return [(z, rasterize([(st(t, g), 1)], out_shape=(h, w), transform=tr, fill=0, dtype='u1').astype(bool)) for z, g in zones()]
