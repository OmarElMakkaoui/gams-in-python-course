import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = LinearGAM(s(0)).fit(X, y)
print(gam_mod.lam)

gam_mod_s1 = LinearGAM(s(0, lam=1000)).fit(X, y)
gam_mod_s2 = LinearGAM(s(0, lam=0.0001)).fit(X, y)

plot_gam(gam_mod_s1, X, y, residuals=True)
plot_gam(gam_mod_s2, X, y, residuals=True)
