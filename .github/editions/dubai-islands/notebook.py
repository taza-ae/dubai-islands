# %% [markdown]
# # Dubai islands: starter notebook
#
# Every man-made island and reclaimed shore of Dubai, measured from Landsat and Sentinel-2 satellite pictures by
# [Taza](https://taza.ae/): when each rose from the sea, how big it is, and how that compares with the stated figure.
#
# GitHub: [taza-ae/dubai-islands](https://github.com/taza-ae/dubai-islands) ·
# Prices and rents of homes on the islands: [taza.ae](https://taza.ae/)

# %%
import glob

import matplotlib.pyplot as plt
import pandas as pd

RELEASE = "https://raw.githubusercontent.com/taza-ae/dubai-islands/v1.0.0/data/"
CREDIT = "Source: Taza (https://taza.ae), dubai-islands. Landsat: USGS. Contains modified Copernicus Sentinel data."


def path(name):
    """Find a file of the dataset on Kaggle; elsewhere read it from the GitHub release."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    return hits[0] if hits else RELEASE + name


islands = pd.read_csv(path("islands.csv"))
rise = pd.read_csv(path("rise.csv"))
counts = pd.read_csv(path("counts.csv"))
islands[["name_en", "first_year_seen", "area_km2", "area_landsat_km2", "area_official_km2"]]

# %% [markdown]
# ## How many islands?
#
# The answer depends on the definition: bridges counted as land, or links narrower than about 60 m ignored, and on
# the smallest piece you count.

# %%
counts[(counts.year == 2026) & (counts.source == "Sentinel-2")].pivot(index="definition", columns="min_size_ha", values="count")

# %% [markdown]
# ## Rising from the sea
#
# Share of each large area's 2026 outline that was already dry, year by year (Landsat, 30 m).

# %%
big = islands.sort_values("area_km2", ascending=False).id.head(6)
names = dict(zip(islands.id, islands.name_en))
fig, ax = plt.subplots(figsize=(10, 5))
for i in big:
    s = rise[(rise.id == i) & (rise.source == "landsat")]
    ax.plot(s.year, s.dry_share * 100, label=names[i])
ax.set_ylabel("% of the 2026 outline dry")
ax.legend(frameon=False)
ax.set_title("Dubai's islands rising from the sea")
fig.text(0.01, 0.01, CREDIT, fontsize=7, color="grey")
plt.show()

# %% [markdown]
# ## Measured from space against the stated area

# %%
s = islands.dropna(subset=["area_official_km2"]).copy()
s["stated_km2"] = s.area_official_km2.astype(str).str.split(";").str[0].astype(float)
s[["name_en", "area_km2", "stated_km2", "why_different"]]
