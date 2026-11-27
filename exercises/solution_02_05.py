import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = LinearGAM(s(0)).gridsearch(X, y, progress=False)

print("Chosen lam:", gam_mod.lam)
print("EDoF:", gam_mod.statistics_["edof"])
plot_gam(gam_mod, X, y, residuals=True)
