import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod_k5 = LinearGAM(s(0, n_splines=5)).fit(X, y)
gam_mod_k30 = LinearGAM(s(0, n_splines=30)).fit(X, y)

for m in (gam_mod_k5, gam_mod_k30):
    print("EDoF:", round(m.statistics_["edof"], 1))
    plot_gam(m, X, y, residuals=True)
