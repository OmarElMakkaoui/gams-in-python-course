import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

lm_mod = LinearGAM(l(0)).fit(X, y)

plt.scatter(mcycle["times"], mcycle["accel"], facecolors="none", edgecolors="k")
plt.plot(mcycle["times"], lm_mod.predict(X), lw=2)
plt.xlabel("times (ms)"); plt.ylabel("accel (g)")
print("Pseudo R-squared:", lm_mod.statistics_["pseudo_r2"]["explained_deviance"])
