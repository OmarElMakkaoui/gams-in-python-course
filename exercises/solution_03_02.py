import pandas as pd
from pygam import LinearGAM, s, f
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")

X = mpg[["weight", "length", "price"]]
y = mpg["city_mpg"]
mod_city = LinearGAM(s(0) + s(1) + s(2)).gridsearch(X, y, progress=False)

plot_gam(mod_city, X, y, residuals=True)
