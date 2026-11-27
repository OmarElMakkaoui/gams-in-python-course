import pandas as pd
from pygam import LinearGAM, s, te

meuse = pd.read_csv("data/meuse.csv")

dummies = pd.get_dummies(meuse["ffreq"].astype(str), prefix="ffreq", dtype=float)
X_sep = pd.concat([meuse[["dist"]], dummies], axis=1)
y = meuse["copper"]
mod_sep = LinearGAM(s(0, by=1) + s(0, by=2) + s(0, by=3)).gridsearch(X_sep, y, progress=False)

X_fs = meuse[["dist"]].assign(ffreq_code=meuse["ffreq"] - 1)
mod_fs = LinearGAM(te(0, 1, dtype=["numerical", "categorical"])).gridsearch(X_fs, y, progress=False)

import numpy as np
import matplotlib.pyplot as plt

d = np.linspace(0, meuse["dist"].max(), 100)

def grid_sep(k):          # k = 1, 2, 3
    g = np.zeros((100, 4)); g[:, 0] = d; g[:, ___] = 1
    return g

def grid_fs(k):
    g = np.zeros((100, 2)); g[:, 0] = d; g[:, 1] = ___
    return g

fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for ax, model, make, title in [(axes[0], mod_sep, grid_sep, "Separate smooths"),
                               (axes[1], mod_fs, grid_fs, "Factor-smooth")]:
    for k in [1, 2, 3]:
        ax.plot(d, model.predict(make(k)), lw=2, label="ffreq %d" % k)
    ax.scatter(meuse["dist"], meuse["copper"], s=8, c=meuse["ffreq"], cmap="tab10", vmin=1, vmax=10, alpha=0.6)
    ax.set_title(title); ax.set_xlabel("dist"); ax.legend()
axes[0].set_ylabel("copper")
