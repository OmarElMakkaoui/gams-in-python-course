import pandas as pd
from pygam import LinearGAM, s, f
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")

import numpy as np
import matplotlib.pyplot as plt

# One 0/1 indicator column per drive type
dummies = pd.get_dummies(mpg["drive"], dtype=float)
X = pd.concat([mpg[["weight"]], dummies], axis=1)
print(X.columns.tolist())          # column 0 = weight, 1..3 = indicators
y = mpg["city_mpg"]

# One smooth of weight per drive type
mod_by = LinearGAM(s(0, by=1) + s(0, by=2) + s(0, by=3)).gridsearch(X, y, progress=False)

# Predicted curve for each drive type
w = np.linspace(mpg["weight"].min(), mpg["weight"].max(), 100)
for j, drive in enumerate(dummies.columns, start=1):
    grid = np.zeros((100, 4)); grid[:, 0] = w; grid[:, j] = 1
    pred = mod_by.predict(grid)
    ci = mod_by.confidence_intervals(grid, width=0.95)
    line, = plt.plot(w, pred, lw=2, label=drive)
    plt.fill_between(w, ci[:, 0], ci[:, 1], color=line.get_color(), alpha=0.15)
plt.scatter(mpg["weight"], y, s=8, color="grey")
plt.ylim(5, 55); plt.xlabel("weight"); plt.ylabel("city_mpg"); plt.legend(title="drive")
