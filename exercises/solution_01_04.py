import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = LinearGAM(s(0)).fit(X, y)

print("Pseudo R-squared:", gam_mod.statistics_["pseudo_r2"]["explained_deviance"])
plot_gam(gam_mod, X, y, residuals=True)
