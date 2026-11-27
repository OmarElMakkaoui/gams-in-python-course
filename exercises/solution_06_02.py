import pandas as pd
from pygam import LinearGAM, s, te
from gamtools import plot_gam, vis_gam

meuse = pd.read_csv("data/meuse.csv")

# Inspect the data
print(meuse.head())
meuse.info()

# Fit the 2D model
X = meuse[["x", "y"]]
mod2d = LinearGAM(te(0, 1)).gridsearch(X, meuse["cadmium"], progress=False)

# Inspect the model
mod2d.summary()
print("Number of coefficients:", len(mod2d.coef_))
