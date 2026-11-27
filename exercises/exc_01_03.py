import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

lm_mod = ___

plt.scatter(mcycle["times"], mcycle["accel"], facecolors="none", edgecolors="k")
plt.plot(mcycle["times"], ___, lw=2)
plt.xlabel("times (ms)"); plt.ylabel("accel (g)")
print("Pseudo R-squared:", ___)
