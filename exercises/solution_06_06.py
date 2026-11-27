import pandas as pd
from pygam import LinearGAM, s, te
from gamtools import plot_gam, vis_gam

meuse = pd.read_csv("data/meuse.csv")

X = meuse[["x", "y"]]
mod2d = LinearGAM(te(0, 1)).gridsearch(X, meuse["cadmium"], progress=False)

# 3D perspective plot
vis_gam(mod2d, X, view=("x", "y"), plot_type="persp")

# Rotate the same plot
vis_gam(mod2d, X, view=("x", "y"), plot_type="persp", theta=135)

# View from higher up
vis_gam(mod2d, X, view=("x", "y"), plot_type="persp", phi=60)
