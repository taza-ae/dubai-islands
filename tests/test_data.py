"""Data checks: columns described, values sane, files agree with each other, every date and figure sourced."""
import csv, json, os, re

ROOT = os.path.join(os.path.dirname(__file__), "..")
D = os.path.join(ROOT, "data")


def rows(name):
    with open(os.path.join(D, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


ISL = rows("islands.csv")
SRC = rows("sources.csv")
COLUMNS = open(os.path.join(D, "COLUMNS.md"), encoding="utf-8").read()
URLS = {r["source_url"] for r in SRC}


def test_every_column_described():
    for name in ("islands.csv", "rise.csv", "counts.csv", "sources.csv", "not_measured.csv"):
        for col in rows(name)[0]:
            assert f"`{col}`" in COLUMNS, (name, col)


def test_ids_unique_and_match_outlines():
    ids = [r["id"] for r in ISL]
    assert len(ids) == len(set(ids)) == 16
    geo = json.load(open(os.path.join(D, "outlines-2026.geojson"), encoding="utf-8"))
    assert sorted(f["properties"]["id"] for f in geo["features"]) == sorted(ids)
    for f in geo["features"]:
        assert f["geometry"]["type"] in ("Polygon", "MultiPolygon")
        for lon, lat in _points(f["geometry"]):
            assert 54.88 <= lon <= 55.42 and 24.92 <= lat <= 25.36


def _points(g):
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    for p in polys:
        for ring in p:
            yield from ring


def test_areas_sane():
    for r in ISL:
        a, e, l = float(r["area_km2"]), float(r["area_error_km2"]), float(r["area_landsat_km2"])
        assert 0 < a < 30 and 0 <= e < a + 0.05 and 0 < l < 30, r["id"]
        assert float(r["footprint_km2"]) >= 0 and int(r["parts_2026"]) >= 1


def test_years_in_order():
    for r in ISL:
        f, m = int(r["first_year_seen"]), int(r["mostly_there_year"])
        assert 1984 <= f <= m <= 2026, r["id"]


def test_every_reported_value_has_a_source():
    for r in ISL:
        for value, src in (("reclamation_start_reported", "reclamation_start_source"),
                           ("reclamation_end_reported", "reclamation_end_source"),
                           ("milestone", "milestone_source"),
                           ("area_official", "area_official_source")):
            if r[value]:
                assert r[src], (r["id"], value)
                for u in r[src].split("; "):
                    assert u in URLS, (r["id"], u)
            else:
                assert not r[src], (r["id"], src)


def test_official_km2_parse():
    for r in ISL:
        if r["area_official_km2"]:
            n = [float(x) for x in r["area_official_km2"].split("; ")]
            assert len(n) == len(r["area_official_source"].split("; "))
            assert all(0 < x < 100 for x in n)


def test_sources_complete():
    for r in SRC:
        assert r["source_url"].startswith("https://"), r
        assert r["publisher"] and r["quote"] and re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["checked"]), r


def test_rise_shares():
    ids = {r["id"] for r in ISL}
    for r in rows("rise.csv"):
        assert r["id"] in ids
        assert 0 <= float(r["dry_share"]) <= 1
        assert r["source"] in ("landsat", "sentinel2")


def test_counts_consistent():
    c = rows("counts.csv")
    for r in c:
        assert int(r["count_in_the_world"]) <= int(r["count"])
    key = lambda r: (r["year"], r["source"], r["definition"])
    groups = {}
    for r in c:
        groups.setdefault(key(r), []).append(r)
    for g in groups.values():
        g.sort(key=lambda r: float(r["min_size_ha"]))
        n = [int(r["count"]) for r in g]
        assert n == sorted(n, reverse=True)


def test_taza_links_and_company_sentence():
    for r in ISL:
        assert not r["taza_page"] or r["taza_page"].startswith("https://taza.ae/dubai/")
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    assert "Taza is a Dubai company that makes a free map of Dubai homes and publishes open data and tools about the city." in readme
