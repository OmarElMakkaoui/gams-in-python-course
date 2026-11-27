import pandas as pd
from pygam import LinearGAM, s, te

meuse = pd.read_csv("data/meuse.csv")

X = meuse[["x", "y", "elev"]]
y = meuse["cadmium"]

# Three-way tensor product of x, y and elev
tensor_mod = LinearGAM(te(0, 1, 2, n_splines=5)).gridsearch(X, y, progress=False)

# Summarize
tensor_mod.summary()
