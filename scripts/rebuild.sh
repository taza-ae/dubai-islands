#!/bin/sh
# Rebuild every table, outline and picture of this repository.
# Needs the yearly sea masks of taza-ae/dubai-coastline: run its `python scripts/build.py run` first, then point
# COAST_CACHE at its cache folder (default: ../dubai-coastline/cache next to this repository).
set -e
cd "$(dirname "$0")/.."
python scripts/outlines.py          # 2026 outlines of reclaimed land per area (Sentinel-2, 10 m)
python scripts/areas.py             # second measurement on Landsat (30 m)
python scripts/rise.py              # share of each outline dry, year by year
python scripts/counts.py            # island counts under two definitions
python scripts/birth.py             # year each pixel became land, for the animation
python scripts/build_table.py       # data/*.csv and data/outlines-2026.geojson
python scripts/plate.py img/one-scale.png
python scripts/rising.py img/rising.gif
python scripts/figures.py .
python scripts/demo.py
