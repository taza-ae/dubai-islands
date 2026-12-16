"""Two neutral SVG charts for figures/ (CC BY 4.0)."""
import sys, csv, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
REPO = sys.argv[1]
T = list(csv.DictReader(open(os.path.join(REPO, 'data/islands.csv'), encoding='utf-8')))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'svg.fonttype': 'none'})
# 1. measured vs stated
rows = [r for r in T if r['area_official_km2']]
rows.sort(key=lambda r: float(r['area_km2']))
fig, ax = plt.subplots(figsize=(8, 5.2))
y = range(len(rows))
ax.barh([i + 0.2 for i in y], [float(r['area_km2']) for r in rows], 0.38, color='#2f6f9f', label='Measured: land seen by Sentinel-2, 2026')
ax.errorbar([float(r['area_km2']) for r in rows], [i + 0.2 for i in y], xerr=[float(r['area_error_km2']) for r in rows], fmt='none', ecolor='#123', lw=1)
ax.barh([i - 0.2 for i in y], [float(r['area_official_km2'].split(';')[0]) for r in rows], 0.38, color='#e0b25a', label='Stated by the developer or press (first figure)')
ax.set_yticks(list(y)); ax.set_yticklabels([r['name_en'] for r in rows])
ax.set_xscale('log'); ax.set_xlabel('km² (log scale)')
ax.set_title("Dubai's reclaimed islands: measured land vs stated area", loc='left', fontsize=12)
ax.legend(loc='lower right', frameon=False, fontsize=9)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.text(0.01, 0.01, 'Source: Taza (https://taza.ae), dubai-islands. Contains modified Copernicus Sentinel data. CC BY 4.0', fontsize=7, color='#555')
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(REPO, 'figures/measured-vs-stated.svg')); plt.close(fig)
# 2. rise
R = {}
for r in csv.DictReader(open(os.path.join(REPO, 'data/rise.csv'))):
    if r['source'] == 'landsat': R.setdefault(r['id'], []).append((int(r['year']), float(r['dry_share_offshore_part'] or r['dry_share'])))
fig, ax = plt.subplots(figsize=(8, 4.6))
cols = ['#1b4f8a', '#2f8fb0', '#4fb7a0', '#c49a3a', '#9a5a9a', '#6a6a6a']
for (iid, lab), c in zip([('palm-jumeirah', 'Palm Jumeirah'), ('palm-jebel-ali', 'Palm Jebel Ali'), ('the-world', 'The World'),
                          ('dubai-islands', 'Dubai Islands'), ('bluewaters', 'Bluewaters Island'), ('naia-island', 'Naïa Island')], cols):
    xs, ys = zip(*sorted(R[iid])); ax.plot(xs, [v * 100 for v in ys], color=c, lw=2, label=lab)
ax.set_ylabel("% of the 2026 outline (offshore part) that was dry"); ax.set_ylim(0, 105); ax.set_xlim(1984, 2026)
ax.set_title("How Dubai's islands rose from the sea (Landsat, yearly)", loc='left', fontsize=12)
ax.legend(frameon=False, fontsize=9, loc='upper left'); ax.grid(axis='y', color='#ddd', lw=0.6)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.text(0.01, 0.01, 'Source: Taza (https://taza.ae), dubai-islands. Landsat courtesy of the U.S. Geological Survey. CC BY 4.0', fontsize=7, color='#555')
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(REPO, 'figures/islands-rising.svg')); plt.close(fig)
