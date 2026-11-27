import pandas as pd
from pygam import LinearGAM, s, te

meuse = pd.read_csv("data/meuse.csv")

X = meuse[["x", "y", "elev"]]
y = meuse["cadmium"]

mod_add = LinearGAM(te(0, 1) + s(2)).gridsearch(X, y, progress=False)
mod_int = LinearGAM(te(0, 1, 2, n_splines=5)).gridsearch(X, y, progress=False)

# Main effects plus interaction
mod_both = LinearGAM(te(0, 1) + s(2) + te(0, 1, 2, n_splines=5)).gridsearch(X, y, progress=False)

for name, m in [("additive", mod_add), ("interaction", mod_int), ("both", mod_both)]:
    print("%-12s AIC = %6.1f   EDoF = %5.1f" % (name, m.statistics_["AIC"], m.statistics_["edof"]))
