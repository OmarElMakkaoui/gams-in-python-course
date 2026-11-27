import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod_sk = LinearGAM(s(0, n_splines=50, lam=0.0001)).fit(X, y)

print("EDoF:", gam_mod_sk.statistics_["edof"])
plot_gam(gam_mod_sk, X, y, residuals=True)
