import pandas as pd
from pygam import LinearGAM, s, f
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")

X = ___
y = mpg["city_mpg"]
mod_city = ___

plot_gam(mod_city, X, y, residuals=True)
