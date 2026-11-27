import pandas as pd
from pygam import LinearGAM, s
from gamtools import concurvity

mpg = pd.read_csv("data/mpg.csv")
X = mpg[["length", "width", "height", "weight"]]
y = mpg["hw_mpg"]

mod = ___
___
