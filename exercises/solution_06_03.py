import pandas as pd
from pygam import LinearGAM, s, te
from gamtools import plot_gam, vis_gam

meuse = pd.read_csv("data/meuse.csv")

# Fit the model
X = meuse[["x", "y", "dist", "elev"]]
mod2da = LinearGAM(te(0, 1) + s(2) + s(3)).gridsearch(X, meuse["cadmium"], progress=False)

# Inspect the model
mod2da.summary()
