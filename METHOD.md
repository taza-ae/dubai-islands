# Method

How every number, outline and picture in this repository is made, and where it can be wrong.

## 1. The pictures underneath

Nothing here is traced by hand, and nothing is copied from commercial maps or OpenStreetMap. Every outline and area
comes from the yearly **sea masks** of [taza-ae/dubai-coastline](https://github.com/taza-ae/dubai-coastline):

- For each year from 1984 (1985 has no clear picture) every clear Landsat 4, 5, 7, 8 and 9 scene of Dubai (30 m pixels)
  and, from 2017, every clear Sentinel-2 scene (10 m pixels) is turned into a water map with the MNDWI and NDWI water
  indices.
- A pixel is **sea** in a year when it was water in at least half of that year's clear scenes and is connected to the
  open Gulf. Boats, waves and most of the tide average out; lakes, pools and the inner lagoons of closed marinas are not
  sea.
- Everything is on one grid: UTM zone 40N (EPSG:32640), box 54.88–55.42 °E, 24.92–25.36 °N.

The method of those masks, with its own checks, is in the coastline repository's `METHOD.md`.

## 2. What counts as reclaimed land

Reclaimed land is **land in 2026 that was sea in 1984** (the 1984 Landsat mask, resampled to 10 m for Sentinel-2). It
is cut into the named areas with the project zones of dubai-coastline (Palms, The World, Dubai Islands, Bluewaters,
Dubai Harbour, Port Rashid and Maritime City, Jebel Ali Port) and with plain boxes drawn by us for the smaller areas
(Jumeirah Bay, Pearl Jumeirah, La Mer, Port de La Mer, Burj Al Arab, Marsa Al Arab, Naïa Island and the unnamed
sand island). A pixel belongs to the first zone that holds it. The zones are rough working boxes, not community or plot
boundaries, and are not published as data.

Two filters keep the outlines to the projects themselves:

- **Scraps under half a hectare** (50 Sentinel-2 pixels), such as piers and slivers of beach, are dropped.
- **Beach growth along the old shore** is dropped: a piece is kept only if some part of it lies at least 150 m from the
  1984 land. A beach that widened by sand drift or nourishment stays out; an island or peninsula built into the sea
  stays in.

For Burj Al Arab only the piece of land at the hotel's position is kept.

The outlines in `data/outlines-2026.geojson` are these pieces, traced from the Sentinel-2 2026 mask, simplified by 5 m
and given in WGS 84 longitude and latitude to six decimals.

## 3. Two measurements of each area

| Column | How |
|---|---|
| `area_km2` | Sentinel-2 2026 (10 m): dry pixels inside the outline and 30 m around it that were sea in 1984 |
| `area_error_km2` | Half a pixel (5 m) along the whole outline, perimeter × 5 m |
| `area_landsat_km2` | Landsat 2026 (30 m): dry pixels in the outline's 30 m cells and one cell around them that were sea in 1984 |
| `footprint_km2` | Convex hull of the outline: the area with the water between the parts (inside a crescent, between islands) |
| `parts_2026` | Separate pieces in the outline |

Landsat reads higher on narrow features because a 30 m pixel that is part land, part water often reads as land. Landsat
reads higher in every row: by 1 to 8 % for the large, solid areas (Dubai Islands, Palm Jebel Ali, Jebel Ali Port, Port
Rashid), by about a fifth for Palm Jumeirah's narrow fronds, and by about a third for The World's many small islands
and channels and for small areas whose edge is long for their size.

The **stated area** is the figure a developer, contractor or newspaper gives, with its link in `area_official_source`.
It is converted to km² (1 ha = 0.01 km², 1 sq ft = 0.0929 m²) but never adjusted. `why_different` says, row by row,
what the stated figure counts that ours does not, or the other way round:

- **water inside a crescent or between islands**: The World's "more than 5,000 hectares" is close to its footprint;
- **unfinished parts**: Dubai Islands' 18.6 km² is the plan for five finished islands;
- **one contract, not the whole**: Van Oord's 60 ha at Dubai Harbour;
- **beaches and breakwater rock**, which we count and developers usually do not;
- **tide and works in progress**: sand placed during works counts as land in the year it is there;
- **pixel size**: the error range above.

### Against dubai-coastline's 80 km²

dubai-coastline gives about 80 km² of land added since 1984 (Landsat, 2026). That is the net change over its whole
study box: about 83 km² gained minus about 3 km² turned to water, mostly by the Dubai Water Canal. The 16 outlines
hold about 67 km² of the gain on Landsat (61 km² on Sentinel-2). The rest is about 14 km² outside the project zones
(beach that widened along the old shore, about 6 km², and smaller works not in this table) and about 3 km² inside the
zones that the filters of section 2 drop. Sentinel-2 splits the same way: 68 km² net, 73 km² gained, 61 km² in the
outlines. Each part is rounded on its own.

## 4. When each area rose from the sea

`data/rise.csv` gives, for each area and year, the share of its 2026 outline that was already dry, and the same share
for the **offshore part**, the part at least 150 m from the 1984 shore. The offshore share is used for the dates so that
a beach that widened years earlier does not make an island look older than it is.

- `first_year_seen`: the first Landsat year in which at least 10 % of the offshore part was dry and stayed at or above
  10 % for three years in a row.
- `mostly_there_year`: the same with 90 %.

These are dates **seen from space**, from yearly masks, so they lag the start of dredging by up to a year and say
nothing about buildings. Reported start and completion dates are separate columns, each with its source.

## 5. Counting islands

`data/counts.csv` counts every separate piece of land ringed by sea on the Dubai coast (centre between 54.90 °E, near
the Abu Dhabi border, and 55.345 °E, Al Mamzar), the mainland excluded, under two definitions:

1. **Every link counts as land.** Pieces of the land mask as they are; a bridge or causeway that reads as land joins
   an island to the shore.
2. **Links narrower than about 60 m ignored.** Land is opened with a 30 m disk, and land between two separate bodies of
   sea within 150 m of each other is treated as a crossing. A piece cut off this way is an island; land that disappears
   in the opening goes back to its nearest piece, so no area is lost.

Each is given for pieces of at least 0.1, 1 and 10 hectares, for 2026 (Sentinel-2 and Landsat), 2017 (Sentinel-2) and
2010 (Landsat), with the share in The World. The longitude limits are a rough stand-in for the emirate's coast, not a
legal border.

## 6. Names, dates and stated figures

Names in English and Arabic, former names, status, reported dates and stated areas were collected from developers'
and contractors' pages, NASA Earth Observatory, USGS EROS, the official news agency WAM and newspapers. Each fact in
`data/sources.csv` has the publisher, the link, a short quote of the words it rests on, and the date we checked it.
Wikipedia is used only where nothing else was found, and says so in `note`. Facts we could not find stay empty and are
listed in [`GAPS.md`](GAPS.md). Developers are named only as public history.

## 7. Pictures

- `img/rising.gif` and `docs/frames/`: every Landsat year since 1984, land added since 1984 drawn in the colour of the
  year it became dry for good.
- `img/one-scale.png`: every 2026 outline at 25 m per pixel, largest first, so their sizes compare directly.
- `figures/*.svg`: plain charts from `data/islands.csv` and `data/rise.csv`.
- `img/cover.png` and `.github/social-preview.png`: the real outlines with an illustrated octopus mascot; the outlines
  are data, the octopus is art.

## 8. Rebuild

```sh
pip install -r scripts/requirements.txt
COAST_CACHE=../dubai-coastline/cache sh scripts/rebuild.sh
```

`COAST_CACHE` is the cache folder that `python scripts/build.py run` of dubai-coastline leaves behind (a few GB);
`COAST_ZONES` may point at its `zones.geojson` if it is not next to the cache. Intermediate files go to `work/`
(not committed), or to the folder in `WORK`. The script order and what each step writes are in
[`scripts/rebuild.sh`](scripts/rebuild.sh).

## 9. Limits

- **Burj Al Arab's island** is too small and too built over: the tower, its shadow and the 2016 deck read as sea in
  most pictures, so its 0.01 km² is far below its real size. Use its dates, not its area.
- **Marsa Al Arab's first year (2008)** is earlier than the project (announced 2017) because a small part of its
  outline was already dry in 2008; its later rise is the project.
- **Naïa Island** is under construction: in 2026 the works area is far larger than the 13 ha planned island.
- **Palm Jebel Ali** is being reshaped since 2024; its outline includes sand placed for that work.
- **Dubai Islands** holds some older Deira waterfront work joined to the new land.
- **Port Rashid and Jebel Ali Port** were partly built before 1984; only land added since is measured.
- **The unnamed sand island** north-west of Dubai Islands has been bare sand since 2007; no source we found names it.
- **Counts** move with pixel size and with how bridges are treated; that is why there are two definitions and three
  size limits.
