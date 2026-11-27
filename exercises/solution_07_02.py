import pandas as pd
from pygam import LinearGAM, s, te

meuse = pd.read_csv("data/meuse.csv")

# One indicator column per flooding class
dummies = pd.get_dummies(meuse["ffreq"].astype(str), prefix="ffreq", dtype=float)
X = pd.concat([meuse[["dist"]], dummies], axis=1)
print(X.columns.tolist())
y = meuse["copper"]

# Separate smooths of distance for each class
mod_sep = LinearGAM(s(0, by=1) + s(0, by=2) + s(0, by=3)).gridsearch(X, y, progress=False)

# Examine the summary
mod_sep.summary()
