# Columns

All files are UTF-8. Areas are in km². Coordinates are WGS 84 longitude and latitude. Credit:
`Source: Taza (https://taza.ae), dubai-islands`.

## islands.csv

One row per island or reclaimed area, 16 rows.

| Column | Meaning |
|---|---|
| `id` | Short id, also in `outlines-2026.geojson` and `rise.csv` |
| `name_en` | English name in common use |
| `name_ar` | Arabic name as written on an official or press page; empty if none was found (see `GAPS.md`) |
| `former_names` | Earlier names with the year they were used |
| `kind` | What it is: island joined by a bridge, reclaimed peninsula, archipelago, port land… |
| `status` | State in December 2026, in plain words, from the sources |
| `first_year_seen` | First Landsat year in which at least 10 % of the area's offshore part was dry, holding for three years |
| `mostly_there_year` | The same with 90 % |
| `reclamation_start_reported` | Start of reclamation as a source reports it, in its own precision (year, month or "planned") |
| `reclamation_start_source` | Link to that source |
| `reclamation_end_reported` | End of reclamation, or the year work paused, as reported |
| `reclamation_end_field` | What the end date is: `reclamation_complete`, `paused`, `planned_completion`… |
| `reclamation_end_source` | Link to that source |
| `milestone` | One other dated event: opening, renaming, relaunch, announcement |
| `milestone_source` | Link to that source |
| `area_km2` | Dry land in 2026 that was sea in 1984, Sentinel-2 at 10 m (method 1) |
| `area_error_km2` | Half a pixel along the whole outline: perimeter × 5 m |
| `area_landsat_km2` | The same land on Landsat at 30 m (method 2) |
| `footprint_km2` | Convex hull of the outline, water inside a crescent or between islands included |
| `parts_2026` | Separate pieces of land in the outline |
| `area_official` | Area as stated, in the source's own words and unit, with the publisher |
| `area_official_km2` | The same converted to km²; several figures are separated by `; ` |
| `area_official_source` | Links, in the same order |
| `why_different` | Why our area and the stated one differ |
| `taza_page` | The taza.ae area page for the same place, where one exists |

## outlines-2026.geojson

A `FeatureCollection` of 16 `Polygon` or `MultiPolygon` features, simplified by 5 m.

| Property | Meaning |
|---|---|
| `id`, `name_en`, `name_ar` | As in `islands.csv` |
| `year` | 2026 |
| `area_km2`, `area_error_km2` | As in `islands.csv` |
| `what` | What the outline holds |
| `resolution_m` | Pixel size the outline was traced from (10) |
| `credit` | Credit line |

## rise.csv

| Column | Meaning |
|---|---|
| `id` | Area id |
| `year` | Year of the sea mask, 1984 and 1986–2026 |
| `source` | `landsat` (30 m, every year) or `sentinel2` (10 m, from 2017) |
| `dry_share` | Share of the 2026 outline that was dry that year, 0 to 1 |
| `dry_share_offshore_part` | The same for the part of the outline at least 150 m from the 1984 shore; empty where there is no such part |

## counts.csv

| Column | Meaning |
|---|---|
| `year`, `source`, `resolution_m` | Sea mask used |
| `definition` | `ringed by sea, every link counts as land` or `ringed by sea, links narrower than about 60 m ignored` |
| `min_size_ha` | Smallest piece counted: 0.1, 1 or 10 hectares |
| `count` | Pieces of land ringed by sea on the Dubai coast (54.90–55.345 °E), the mainland excluded |
| `count_in_the_world` | Of those, pieces inside The World |
| `area_km2` | Their total area |

## sources.csv

One row per sourced fact, 201 rows.

| Column | Meaning |
|---|---|
| `island` | Island or project the fact is about |
| `field` | What the fact is: `name_ar`, `reclamation_start`, `area_stated`, `islands_count`… |
| `value`, `unit` | The fact as the source gives it |
| `source_title` | Title of the page, with its date where it has one |
| `source_url` | Link |
| `publisher` | Who published it |
| `quote` | The words the fact rests on, kept short |
| `checked` | Date we opened the page |
| `note` | Conflicts, weak sources (Wikipedia is marked), conversions |

## not_measured.csv

| Column | Meaning |
|---|---|
| `name` | Project name |
| `what` | What it is and why it is not in `islands.csv` |
| `source` | Link |
