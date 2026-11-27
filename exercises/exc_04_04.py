import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, s, l
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

lm_mod = ___
gam_mod = ___

for name, mod in [("linear", lm_mod), ("GAM", gam_mod)]:
    print(name, "AIC:", ___, " pseudo R2:", ___)
