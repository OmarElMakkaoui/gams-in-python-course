import pandas as pd
from pygam import LinearGAM, s, te

meuse = pd.read_csv("data/meuse.csv")

dummies = pd.get_dummies(meuse["ffreq"].astype(str), prefix="ffreq", dtype=float)
X_sep = pd.concat([meuse[["dist"]], dummies], axis=1)
y = meuse["copper"]
mod_sep = LinearGAM(s(0, by=1) + s(0, by=2) + s(0, by=3)).gridsearch(X_sep, y, progress=False)

# Factor codes 0, 1, 2 for the flooding classes
X_fs = meuse[["dist"]].assign(ffreq_code=meuse["ffreq"] - 1)

# Factor-smooth interaction
mod_fs = LinearGAM(te(0, 1, dtype=["numerical", "categorical"])).gridsearch(X_fs, y, progress=False)

print("Separate smooths AIC:", round(mod_sep.statistics_["AIC"], 1))
print("Factor-smooth AIC:   ", round(mod_fs.statistics_["AIC"], 1))
