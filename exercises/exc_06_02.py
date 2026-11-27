import pandas as pd
from pygam import LinearGAM, s, te
from gamtools import plot_gam, vis_gam

meuse = pd.read_csv("data/meuse.csv")

# Inspect the data
print(meuse.___())
meuse.info()

# Fit the 2D model
X = meuse[["x", "y"]]
mod2d = LinearGAM(___).gridsearch(X, meuse["cadmium"], progress=False)

# Inspect the model
mod2d.summary()
print("Number of coefficients:", len(mod2d.coef_))
