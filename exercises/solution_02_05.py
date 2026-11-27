import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

# Let pyGAM choose the smoothing parameter
gam_mod = LinearGAM(s(0)).gridsearch(X, y, progress=False)

print("Chosen lam:", gam_mod.lam)
print("EDoF:", round(gam_mod.statistics_["edof"], 1))

plot_gam(gam_mod, X, y, residuals=True)
