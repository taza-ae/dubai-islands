"""docs/index.html: the GitHub Pages demo (year slider over the coast, the islands table, all outlines at one scale)."""
import csv, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO
rows = list(csv.DictReader(open(os.path.join(REPO, 'data/islands.csv'), encoding='utf-8')))
keep = ['id', 'name_en', 'name_ar', 'former_names', 'status', 'first_year_seen', 'mostly_there_year', 'reclamation_start_reported',
        'area_km2', 'area_error_km2', 'area_landsat_km2', 'footprint_km2', 'area_official', 'why_different', 'taza_page']
data = [{k: r[k] for k in keep} for r in rows]
years = sorted(int(f[:-4]) for f in os.listdir(os.path.join(REPO, 'docs/frames')) if f.endswith('.png'))
shutil.copy(os.path.join(REPO, 'img/one-scale.png'), os.path.join(REPO, 'docs/one-scale.png'))
html = open(os.path.join(REPO, 'scripts/demo_template.html'), encoding='utf-8').read()
html = html.replace('/*DATA*/', json.dumps(data, ensure_ascii=False)).replace('/*YEARS*/', json.dumps(years))
open(os.path.join(REPO, 'docs/index.html'), 'w', encoding='utf-8').write(html)
print('docs/index.html', len(html) // 1024, 'KB')
