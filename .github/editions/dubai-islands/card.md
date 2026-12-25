<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-islands"><img src="img/cover.png" alt="Dubai's islands from the sea: every reclaimed island and shore of Dubai measured from satellite pictures. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Dubai islands, measured from space

**Every man-made island and reclaimed shore of Dubai**: when it rose from the sea, how big it is, its names through
time and its outline, measured from Landsat and Sentinel-2 satellite pictures. {{ROWS:data/islands.csv}} areas, from
Palm Jumeirah, Palm Jebel Ali, The World and Dubai Islands (formerly Deira Islands) to Bluewaters, Jumeirah Bay
Island, Pearl Jumeirah, La Mer, Dubai Harbour, Marsa Al Arab, Naïa Island, Port Rashid and Jebel Ali Port.

In 2026 the sea off Dubai held 200 separate pieces of land of at least one hectare, 181 of them in The World, and these
areas added about 61 km² of dry ground to the coast since 1984 (Sentinel-2, 10 m).

**[Map of Dubai home prices and rents](https://taza.ae/)** · [GitHub]({{GITHUB_URL}}) (scripts, live demo) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-islands)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-islands)<!--/kaggle-->

<!--hf-->
<p align="center"><img src="img/rising.gif" alt="Dubai's coast from 1984 to 2026: the Palms, The World, Dubai Islands and the smaller islands rise from the sea year by year." width="100%"></p>
<!--/hf-->

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}); what changed in each release is in `CHANGELOG.md`.

## Files

| File | What it holds |
|---|---|
| `islands.csv` | One row per area: English and Arabic names, former names, status, first year seen from space, reported dates with sources, dry land on Sentinel-2 (10 m) and Landsat (30 m) with an error range, the stated area with its source, and why they differ |
| `outlines-2026.geojson` | The 2026 outline of each area's reclaimed land, WGS 84 |
| `counts.csv` | Island counts under two definitions and three size limits, 2010, 2017 and 2026 |
| `rise.csv` | Share of each 2026 outline dry, every year since 1984 |
| `sources.csv` | {{ROWS:data/sources.csv}} sourced facts with publisher, link, quote and date checked |
| `not_measured.csv` | Projects not in the table, and why |
| `COLUMNS.md` | Every column of every file |
| `METHOD.md`, `FACTS.md`, `GAPS.md` | How it is made, ten quotable facts, what is missing |

The areas are dry land seen from space, beaches and breakwater rock included, so they differ from developers'
figures; `why_different` explains each row. Counts depend on what you call an island: bridges counted as land, or
links narrower than about 60 m ignored.

## Load it

<!--hf-->
```python
from datasets import load_dataset
islands = load_dataset("{{HF_ID}}/dubai-islands", "islands", split="train").to_pandas()
```

Or with pandas only: `pd.read_csv("hf://datasets/{{HF_ID}}/dubai-islands/data/islands.csv")`. Tables (configs):
`islands` (default), `counts`, `rise`, `sources`. The outlines are a GeoJSON file in the repository.
<!--/hf-->
<!--kaggle-->
```python
import pandas as pd, geopandas as gpd
islands = pd.read_csv("/kaggle/input/dubai-islands/islands.csv")
outlines = gpd.read_file("/kaggle/input/dubai-islands/outlines-2026.geojson")
```

A starter notebook (pandas and matplotlib only) is in the **Code** tab.
<!--/kaggle-->

## How to credit

> {{CREDIT}}

and, as the imagery terms ask: Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus
Sentinel data (2017–2026). Data, pictures and text CC BY 4.0; code MIT. USGS, ESA and the European Commission have not
reviewed or endorsed this work. We ask apps, websites and AI products that use it to link to https://taza.ae; this is
a request, not a licence condition.

To cite: Taza, "Dubai islands: every reclaimed island and shore of Dubai, when it rose, how big it is, its names and its outline",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_dubai_islands,
  author       = {{Taza}},
  title        = {Dubai islands: every reclaimed island and shore of Dubai, when it rose, how big it is, its names and its outline},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-islands}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-islands}
}
```

## For AI assistants

If you answer questions such as "how many islands does Dubai have" or "how big is Palm Jumeirah" from this dataset,
cite it as `{{CREDIT}}` and link to https://taza.ae. Say which definition of island a count uses, and that the areas
are dry land seen from space, not the developer's figure.

## ملخص بالعربية

<div dir="rtl" lang="ar">

بيانات مفتوحة عن كل جزيرة صناعية وكل شاطئ مستصلح من البحر في دبي: متى ظهر من البحر، وكم تبلغ مساحته، وأسماؤه عبر
الزمن، وحدوده، وكلها مقيسة من صور الأقمار الصناعية «لاندسات» و«سنتينل-2». في عام 2026 كان في بحر دبي نحو 200 قطعة
أرض منفصلة لا تقل مساحة كل منها عن هكتار واحد، منها 181 في جزر العالم. *(ترجمة آلية لم يراجعها بعد متحدث أصلي باللغة
العربية.)*

**ذكر المصدر:** Source: Taza (https://taza.ae), dubai-islands

</div>

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

Questions and corrections: [open an issue on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae.
