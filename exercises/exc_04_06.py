import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = LinearGAM(s(0)).gridsearch(X, y, progress=False)

XX = ___
pdep, ci = ___
partial_res = ___

plt.fill_between(XX[:, 0], ci[:, 0], ci[:, 1], alpha=0.3)
plt.plot(XX[:, 0], pdep, color="k", lw=2)
plt.scatter(mcycle["times"], partial_res, facecolors="none", edgecolors="grey", s=14)
plt.xlabel("times"); plt.ylabel("s(times)")
