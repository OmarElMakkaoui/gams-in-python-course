import pandas as pd
from pygam import LinearGAM, s, te
from gamtools import plot_gam, vis_gam

meuse = pd.read_csv("data/meuse.csv")

X = meuse[["x", "y"]]
mod2d = LinearGAM(te(0, 1)).gridsearch(X, meuse["cadmium"], progress=False)

for dist in [0.05, 0.1, 0.25]:
    # Contour plot hiding predictions too far from the data
    ax = vis_gam(mod2d, X, view=("x", "y"), plot_type="contour", too_far=dist)
    # Overlay the data
    ax.scatter(meuse["x"], meuse["y"], s=6, color="k")
    ax.set_title("too_far = %s" % dist)
