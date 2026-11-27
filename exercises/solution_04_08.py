import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")
X = mpg[["weight", "rpm", "price", "comp_ratio", "width"]]
y = mpg["hw_mpg"]

mod_hwy = LinearGAM(s(0) + s(1) + s(2) + s(3) + s(4)).gridsearch(X, y, progress=False)

# Weight effect with a dashed confidence interval
plot_gam(mod_hwy, X, y, terms=[0], shade=False)

# Weight effect, shaded, shifted by the intercept
plot_gam(mod_hwy, X, y, terms=[0], shade=True, shift=True)
