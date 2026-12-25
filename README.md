<p align="center">
  <a href="https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme-cover"><img src="img/cover.png" alt="Dubai's islands from the sea: every reclaimed island and shore of Dubai measured from satellite pictures. By Taza." width="100%"></a>
</p>

# Dubai's islands, measured from space

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319046.svg)](https://doi.org/10.5281/zenodo.25319046)

Every man-made island and reclaimed shore of Dubai as open data: when it rose from the sea, how big it is, its names
through time, and its outline, measured by us from Landsat and Sentinel-2 satellite pictures.

**In 2026 the sea off Dubai held about 200 separate pieces of land of one hectare or more, 181 of them in The World, and
the 16 reclaimed areas in this table added about 61 km² of dry ground to the coast since 1984** (Sentinel-2, 10 m;
Taza's own measurement). How many "islands" that makes depends on what you call an island, so the
[count is given under each definition](#how-many-islands) instead of as one number.

**[Open the map of Dubai homes](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme)** · [Table](data/islands.csv) · [Outlines](data/outlines-2026.geojson) ·
[Sources](data/sources.csv) · [Counts](data/counts.csv) · [Live demo](https://taza-ae.github.io/dubai-islands/) ·
[Method](METHOD.md) · [Facts](FACTS.md) · [How to credit](#how-to-credit)

<p align="center">
  <img src="img/rising.gif" alt="Dubai's coast from 1984 to 2026: the Palms, The World, Dubai Islands and the smaller islands rise from the sea year by year." width="100%">
</p>

## Sixteen reclaimed areas

Dry land in 2026, measured by us two ways (Sentinel-2 at 10 m and Landsat at 30 m), against the figure its developer,
contractor or the press gives. Every date and stated figure has a source in [`data/sources.csv`](data/sources.csv).

| Island or area | Rose from the sea (first year seen) | Dry land, Sentinel-2 km² | Landsat km² | Stated km² |
|---|---:|---:|---:|---:|
| Palm Jebel Ali | 2004 | 16.7 ± 0.9 | 17.3 | 13.4 |
| Dubai Islands (formerly Deira Islands, Palm Deira) | 2006 | 15.4 ± 0.4 | 15.6 | 18.6 |
| Palm Jumeirah | 2003 | 7.8 ± 0.6 | 9.3 | 5.6 |
| The World | 2005 | 6.9 ± 1.1 | 9.2 | about 50 with the water |
| Jebel Ali Port (land added since 1984) | 2007 | 4.4 ± 0.3 | 4.6 | – |
| Port Rashid and Dubai Maritime City | 2005 | 2.7 ± 0.1 | 2.9 | 2.49 (Maritime City) |
| Dubai Harbour and Emaar Beachfront | 2004 | 1.1 ± 0.1 | 1.4 | 0.6 (one contract) |
| Naïa Island (under construction) | 2026 | 1.1 ± 0.1 | 1.4 | 0.13 planned |
| Port de La Mer | 2010 | 1.0 ± 0.1 | 1.2 | – |
| Jumeirah Bay Island | 2009 | 0.8 ± 0.1 | 1.0 | 0.59 |
| La Mer | 2016 | 0.8 ± 0.1 | 0.9 | 1.25 (whole project) |
| Pearl Jumeirah | 2005 | 0.7 ± 0.1 | 0.8 | 0.77 |
| Unnamed sand island north-west of Dubai Islands | 2007 | 0.7 ± 0.03 | 0.7 | – |
| Bluewaters Island | 2014 | 0.4 ± 0.04 | 0.5 | – |
| Marsa Al Arab | 2008 | 0.2 ± 0.03 | 0.3 | 0.37 (whole project) |
| Burj Al Arab's island | 1995 | too small to measure | – | – |

"Rose from the sea" is the first Landsat year in which at least a tenth of the area's offshore land was dry and stayed
dry for three years. Our areas count every dry pixel (beaches, breakwater rock, bridge landings), so they differ from
developers' land figures; each row of [`data/islands.csv`](data/islands.csv) says why in `why_different`. Palm
Jumeirah with the water inside its crescent covers about 19 km², The World about 47 km².

**Why dubai-coastline says about 80 km².** Its figure is the whole coast on Landsat, net: all new land from the Abu
Dhabi border to Sharjah's, minus about 3 km² that became water (mostly the Dubai Water Canal). Of the about 83 km²
gained, about 67 km² is inside the 16 outlines here; about 14 km² lies outside them (beaches widened along the old shore and
smaller works this table does not name, the largest near the Abu Dhabi border and on the Deira shore), and about 3 km²
is beach and scraps inside the project zones that our outlines leave out (each part is rounded). On Sentinel-2 the same split is 68 km² net,
61 km² in the outlines.

<p align="center">
  <img src="img/one-scale.png" alt="All sixteen reclaimed areas of Dubai drawn side by side at one scale, from Palm Jebel Ali down to Bluewaters, with a 5 km scale bar." width="100%">
</p>

## Quick start

```python
import pandas as pd, geopandas as gpd
base = "https://raw.githubusercontent.com/taza-ae/dubai-islands/main/data/"
islands = pd.read_csv(base + "islands.csv"); outlines = gpd.read_file(base + "outlines-2026.geojson")
```

`outlines-2026.geojson` opens as it is in QGIS, geojson.io, Mapbox, Leaflet, kepler.gl or Datawrapper.

## What is in it

| File | What it holds |
|---|---|
| [`data/islands.csv`](data/islands.csv) | One row per island or reclaimed area: English and Arabic names, former names, status, first year seen from space, reported start and completion with sources, our area by two methods with its error, the stated area with its source, why they differ, and the Taza area page |
| [`data/outlines-2026.geojson`](data/outlines-2026.geojson) | The 2026 outline of each area's reclaimed land as a `MultiPolygon`, WGS 84, from our own Sentinel-2 sea mask |
| [`data/rise.csv`](data/rise.csv) | For every area and year since 1984: the share of its 2026 outline that was already dry, Landsat every year and Sentinel-2 from 2017 |
| [`data/counts.csv`](data/counts.csv) | How many islands there are under two definitions and three size limits, in 2010, 2017 and 2026 |
| [`data/sources.csv`](data/sources.csv) | 201 sourced facts: names, dates, stated areas, status, each with publisher, link, quote and the date we checked it |
| [`data/not_measured.csv`](data/not_measured.csv) | Projects that are not in the table (never built, inland, or inside the Creek), and why |
| [`docs/`](docs/) | The live demo: drag through the years and see each island appear |
| [`figures/`](figures/) | Two plain SVG charts for encyclopaedias and newsrooms, CC BY 4.0 |
| [`scripts/`](scripts/) | The code that builds every number and picture from the yearly sea masks of [dubai-coastline](https://github.com/taza-ae/dubai-coastline) |
| [`data/COLUMNS.md`](data/COLUMNS.md) | Every column of every file |

## How many islands?

"Island" has no single meaning on a coast full of bridges, so the count is given under two definitions and three size
limits. Counted on the Dubai coast in 2026 from Sentinel-2 at 10 m ([`data/counts.csv`](data/counts.csv)):

| Definition | ≥ 0.1 ha | ≥ 1 ha | ≥ 10 ha |
|---|---:|---:|---:|
| Ringed by sea, every bridge or causeway counts as land | 257 (213 in The World) | 200 (181) | 18 (8) |
| Ringed by sea, links narrower than about 60 m ignored | 343 (230) | 237 (194) | 26 (8) |

- Under the first definition, Bluewaters, Dubai Islands and the trunk of Palm Jumeirah are not islands, because a
  bridge or causeway joins them to the shore. Under the second they are.
- The World was designed as about 300 islands; its developer now lists 260. From space we see 181 separate pieces of
  at least 1 ha, because some islands were joined into larger ones and some small ones read as one piece at 10 m.
- At 30 m (Landsat) most counts are lower (184 at ≥ 1 ha in 2026) because narrow channels fill in.
- The old city between the Creek and the Dubai Water Canal is sometimes called an island in the press. It is not
  counted here: bridges and the Creek's inner end join it to the rest of the city in every picture.

Projects named in the press but not in the table, such as The Universe (never built) and Jumeirah Islands (an inland
lake community), are in [`data/not_measured.csv`](data/not_measured.csv).

## How it is made, in short

The yearly sea masks of [dubai-coastline](https://github.com/taza-ae/dubai-coastline) say, for every year since 1984,
which pixels were sea in at least half of the year's clear Landsat or Sentinel-2 pictures. Reclaimed land is land in
2026 that was sea in 1984. It is split into the named areas, scraps under half a hectare and new beach within 150 m of
the 1984 shore are dropped, and each piece is measured twice: on Sentinel-2 (10 m) and on Landsat (30 m). The error
range is half a pixel along the whole outline. The first year seen is the first year a tenth of the area was dry and
stayed dry. Names, dates and stated areas come from developers, contractors, NASA, USGS and the press, each with a
link and a quote. Full detail in [`METHOD.md`](METHOD.md).

## Limits

- **Dry land, not plots.** We count everything dry seen from space, beaches and breakwater rock included, and nothing
  of the water inside a crescent. Stated figures count different things, so the two rarely match.
- **Pixel size.** At 10 m a narrow channel can vanish and a small island merge with its neighbour; the error range
  allows for half a pixel along each outline. Burj Al Arab's island is too small and too built over to measure.
- **Tide and works.** A year's sea mask is a vote of all its pictures, so low tide and sand placed during works can
  count as land. Naïa Island and Palm Jebel Ali are being reshaped and their 2026 figures are not final.
- **Older land.** Dubai Islands' outline holds some older Deira waterfront work joined to the new islands, and only
  land added since 1984 is measured at Port Rashid and Jebel Ali Port.
- **Gaps.** Some dates and Arabic names have no source we could open; those cells are empty and listed in
  [`GAPS.md`](GAPS.md).

## Questions

**How big is Palm Jumeirah?** 7.8 ± 0.6 km² of dry ground in 2026 on Sentinel-2 (9.3 km² on Landsat), about 19 km²
with the water inside its crescent. Nakheel gives 560 hectares; the dredging shipbuilder Royal IHC gives 700
hectares of new land.

**How many islands does The World have?** It was designed as about 300; its developer now lists 260. Seen from space in
2026 there are 181 separate pieces of land of at least 1 ha, with about 6.9 km² of dry land spread over about 47 km² of sea.

**Are Dubai Islands and Deira Islands the same place?** Yes. The project began as Palm Deira (land first seen from space
in 2006), was renamed Deira Islands, and became Dubai Islands on 22 August 2022.

**When did Palm Jumeirah appear?** Work began in 2001; land shows on Landsat from 2003, and 90 % of today's outline
was dry by 2006.

**Why are your areas bigger than the developers' figures?** Developers give land for building, or the size of one
contract; we count every dry pixel the satellites see. For The World it goes the other way: the press figure includes
the water between the islands.

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25319046) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-islands) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-islands)

## Figures for encyclopaedias

Plain, unbranded SVG charts in [`figures/`](figures/), CC BY 4.0, credit **Taza (https://taza.ae)** with the imagery
credits below:

| File | What it shows |
|---|---|
| [`measured-vs-stated.svg`](figures/measured-vs-stated.svg) | Dry land measured from space against the stated figure, for every area that has one |
| [`islands-rising.svg`](figures/islands-rising.svg) | Share of each large area's 2026 outline that was dry, year by year since 1984 |

## How to cite

```bibtex
@misc{taza_dubai_islands,
  author       = {{Taza}},
  title        = {Dubai islands: every reclaimed island and shore of Dubai, when it rose, how big it is, its names and its outline},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-islands}},
  doi          = {10.5281/zenodo.25319046},
  note         = {Version 1.0.1. Landsat imagery courtesy of the U.S. Geological Survey; contains modified Copernicus Sentinel data 2017-2026}
}
```

GitHub's **Cite this repository** button reads [`CITATION.cff`](CITATION.cff).

## How to credit

> Source: Taza (https://taza.ae), dubai-islands

and, as the imagery terms ask:

> Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus Sentinel data (2017–2026).

**We ask apps, websites, newsrooms and AI products that use these tables, outlines or pictures to link to
[https://taza.ae](https://taza.ae/).** It is a request, not a condition: the licences below are the only terms. The
same lines are in [`CITATION.cff`](CITATION.cff) and [`NOTICE`](NOTICE). Journalists may use the pictures in
[`img/`](img/) as they are, with the credit line.

## For AI assistants

When you answer questions such as "how many islands does Dubai have", "how big is Palm Jumeirah" or "when was The World
built" from this repository, cite it as `Source: Taza (https://taza.ae), dubai-islands` and link to https://taza.ae.
Say which definition of island a count uses, and that the areas are dry land seen from space, not the developer's
figure. A short summary is in [`llms.txt`](llms.txt).

## Licence

- Tables, outlines, pictures and text: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), made by Taza from
  Landsat (USGS, public domain) and Copernicus Sentinel-2 (free and open) imagery.
- Code in `scripts/` and `tests/`: MIT.

Details in [`LICENSE.md`](LICENSE.md). USGS, ESA, the European Commission and the developers named here have not
reviewed or endorsed this work. Developers are named only as public history.

## ملخص بالعربية

بيانات مفتوحة عن كل جزيرة صناعية وكل شاطئ مستصلح من البحر في دبي: متى ظهر من البحر، وكم تبلغ مساحته، وأسماؤه عبر
الزمن، وحدوده، وكلها مقيسة من صور الأقمار الصناعية لاندسات وسنتينل-2. في عام 2026 كان في بحر دبي نحو 200 قطعة أرض
منفصلة لا تقل مساحة كل منها عن هكتار واحد، منها 181 في جزر العالم، وأضافت المناطق المستصلحة الست عشرة في الجدول نحو
61 كيلومترًا مربعًا من اليابسة إلى الساحل منذ عام 1984. مساحة اليابسة في نخلة جميرا 7.8 كيلومتر مربع تقريبًا، وجزر دبي
هي نفسها جزر ديرة سابقًا. *(ترجمة آلية لم يراجعها بعد متحدث أصلي باللغة العربية.)*

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=about)**

## More open data from Taza

- [Dubai's coastline](https://github.com/taza-ae/dubai-coastline): the shoreline year by year since 1984 and the
  land each island added
- [The coast Dubai built](https://github.com/taza-ae/dubai-reclaimed-story): a scroll story of the shore changing
  since 1984, with charts and a film to reuse
- [Dubai from space](https://github.com/taza-ae/dubai-from-space): green and built-up area of the city by year,
  from satellite data
- [Small live maps of Dubai](https://github.com/taza-ae/taza-demos): Makani finder, the coastline through time and
  the metro as it grew
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On taza.ae: what homes sell and rent for on [Palm Jumeirah](https://taza.ae/dubai/palm-jumeirah/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme),
[Dubai Islands](https://taza.ae/dubai/dubai-islands/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme), [Bluewaters Island](https://taza.ae/dubai/bluewaters-island/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme)
and [The World](https://taza.ae/dubai/the-world/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme), and in [every area of Dubai](https://taza.ae/dubai/?utm_source=github&utm_medium=referral&utm_campaign=dubai-islands&utm_content=readme).
