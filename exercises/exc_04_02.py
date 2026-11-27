import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")
X = mpg[["weight", "rpm", "price", "comp_ratio", "width"]]
y = mpg["hw_mpg"]

mod_hwy = ___
___
