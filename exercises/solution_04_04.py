import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

lm_mod = LinearGAM(l(0)).fit(X, y)
gam_mod = LinearGAM(s(0)).gridsearch(X, y, progress=False)

for name, mod in [("linear", lm_mod), ("GAM", gam_mod)]:
    print(name, "AIC:", round(mod.statistics_["AIC"], 1),
          " pseudo R2:", round(mod.statistics_["pseudo_r2"]["explained_deviance"], 3))
