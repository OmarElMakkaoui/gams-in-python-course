import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = LinearGAM(s(0)).fit(X, y)
print(___)

gam_mod_s1 = ___
gam_mod_s2 = ___

plot_gam(gam_mod_s1, X, y, residuals=True)
plot_gam(gam_mod_s2, X, y, residuals=True)
