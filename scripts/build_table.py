"""Write data/islands.csv, data/not_measured.csv, data/rise.csv, data/counts.csv and data/outlines-2026.geojson."""
import csv, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WORK, REPO
from spec import SPEC, NOT_MEASURED
from notes import WHY
OUT = os.path.join(REPO, 'data')
src = list(csv.DictReader(open(os.path.join(OUT, 'sources.csv'), encoding='utf-8')))
def get(key):
    if not key: return None
    isl, field, pub = key
    hits = [r for r in src if r['island'] == isl and r['field'] == field]
    for where in ('publisher', 'source_title'):
        for r in hits:
            if pub.lower() in r[where].lower():
                return r
    raise KeyError(key)
rise = {}
for r in csv.DictReader(open(os.path.join(WORK, 'rise.csv'))):
    if r['source'] == 'landsat': rise.setdefault(r['zone'], {})[int(r['year'])] = float(r['share_offshore_part'] or r['share_of_2026_outline'])
def first(z, t):
    s = rise[z]; ys = sorted(s)
    for i, y in enumerate(ys):
        if all(s[q] >= t for q in ys[i:i + 3]): return y
A = {r['zone']: r for r in csv.DictReader(open(os.path.join(WORK, 'areas2.csv')))}
rows, used = [], []
for s in SPEC:
    z = s.get('zone', s['id']); a = A[z]
    def val(k):
        r = get(s.get(k))
        if r: used.append(r)
        return r
    st, en, ms = val('start'), val('complete'), val('opened')
    ar = val('name_ar')
    off = [(get(o[:3]), o[3]) for o in s['official']]
    for r, _ in off: used.append(r)
    A2 = float(a['s2_2026']); err = float(a['perimeter_km']) * 1000 * 5 / 1e6
    fy = first(z, 0.1)
    rows.append(dict(
        id=s['id'], name_en=s['name_en'], name_ar=(ar['value'].split(' / ')[0].split(' (')[0] if ar else ''),
        former_names=s['former'], kind=s['kind'], status=s['status'],
        first_year_seen=(fy if fy and fy > 1984 else 'before 1984'), mostly_there_year=first(z, 0.9),
        reclamation_start_reported=(st['value'] if st else ''), reclamation_start_source=(st['source_url'] if st else ''),
        reclamation_end_reported=(en['value'] if en else ''), reclamation_end_field=(en['field'] if en else ''), reclamation_end_source=(en['source_url'] if en else ''),
        milestone=(f"{ms['field'].replace('_', ' ')}: {ms['value']}" if ms else ''), milestone_source=(ms['source_url'] if ms else ''),
        area_km2=round(A2, 2), area_error_km2=round(max(err, 0.01), 2), area_landsat_km2=round(float(a['landsat_2026']), 2),
        footprint_km2=round(float(a['hull_km2']), 1), parts_2026=a['parts'],
        area_official=('; '.join(f"{r['value']} {r['unit']} ({r['publisher']})" for r, _ in off)),
        area_official_km2=('; '.join(f"{k:g}" for _, k in off)), area_official_source=('; '.join(r['source_url'] for r, _ in off)),
        why_different=WHY[s['id']], taza_page=s['taza']))
with open(os.path.join(OUT, 'islands.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
nm = []
for name, what, key in NOT_MEASURED:
    r = get(key); used.append(r); nm.append(dict(name=name, what=what, source=r['source_url']))
with open(os.path.join(OUT, 'not_measured.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(nm[0])); w.writeheader(); w.writerows(nm)
print(len(rows), 'rows')
for r in rows: print(r['id'], r['first_year_seen'], r['mostly_there_year'], r['reclamation_start_reported'], '|', r['area_km2'], '±', r['area_error_km2'], r['area_landsat_km2'], '|', r['area_official_km2'])

Z = {'jumeirah-3-reclamation': 'naia-island', 'offshore-north': 'unnamed-offshore-north'}
T = {r['id']: r for r in rows}
rr = [dict(id=Z.get(r['zone'], r['zone']), year=r['year'], source=r['source'], dry_share=r['share_of_2026_outline'],
           dry_share_offshore_part=r['share_offshore_part']) for r in csv.DictReader(open(os.path.join(WORK, 'rise.csv')))]
with open(os.path.join(OUT, 'rise.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rr[0])); w.writeheader(); w.writerows(rr)
g = json.load(open(os.path.join(WORK, 'outlines_2026.geojson')))
for f in g['features']:
    iid = Z.get(f['properties']['id'], f['properties']['id']); r = T[iid]
    f['properties'] = {'id': iid, 'name_en': r['name_en'], 'name_ar': r['name_ar'], 'year': 2026, 'area_km2': float(r['area_km2']),
                       'area_error_km2': float(r['area_error_km2']), 'what': 'land that was sea in 1984, seen dry in most clear Sentinel-2 scenes of 2026',
                       'resolution_m': 10, 'credit': 'Source: Taza (https://taza.ae), dubai-islands. Contains modified Copernicus Sentinel data 2026'}
g['name'] = 'dubai-islands-outlines-2026'
json.dump(g, open(os.path.join(OUT, 'outlines-2026.geojson'), 'w'), ensure_ascii=False, separators=(',', ':'))
cr = list(csv.DictReader(open(os.path.join(WORK, 'counts.csv'))))
with open(os.path.join(OUT, 'counts.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['year', 'source', 'resolution_m', 'definition', 'min_size_ha', 'count', 'count_in_the_world', 'area_km2']); w.writeheader()
    for r in cr:
        w.writerow(dict(year=r['year'], source='Sentinel-2' if r['source'] == 'sentinel2' else 'Landsat', resolution_m=10 if r['source'] == 'sentinel2' else 30,
                        definition=r['definition'], min_size_ha=r['min_size_ha'], count=r['count_dubai_coast'], count_in_the_world=r['count_in_the_world'],
                        area_km2=round(float(r['area_km2']), 2)))
