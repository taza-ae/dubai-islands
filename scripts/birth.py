"""Year each 30 m pixel of land added since 1984 became dry for good (Landsat). 0 = sea or land already in 1984."""
import sys; sys.path.insert(0,'.')
from common import *
years = [y for y in range(1984, 2027) if load(y, 'landsat')[0] is not None]
L = np.stack([~load(y, 'landsat')[0] for y in years])   # land per year
birth = np.zeros(L.shape[1:], 'i2')
base = L[0]
# dry from year i onward, allowing one wet year (a cloudy or wet season) after it
for i in range(len(years) - 1, 0, -1):
    rest = L[i:]
    ok = rest.mean(axis=0) >= 0.9 if len(rest) > 2 else rest.all(axis=0)
    birth = np.where(ok & L[i] & ~base, years[i], birth)
np.save(os.path.join(WORK, 'birth30.npy'), birth)
for y in (1990, 2000, 2003, 2005, 2008, 2010, 2015, 2020, 2026):
    print(y, round(((birth > 0) & (birth <= y)).sum() * 900 / 1e6, 1))
