import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = ___

print("Chosen lam:", ___)
print("EDoF:", ___)
plot_gam(gam_mod, X, y, residuals=True)
