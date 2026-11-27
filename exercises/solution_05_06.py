import pandas as pd
from pygam import LinearGAM, s
from gamtools import concurvity

mpg = pd.read_csv("data/mpg.csv")
X = mpg[["length", "width", "height", "weight"]]
y = mpg["hw_mpg"]

mod = LinearGAM(s(0) + s(1) + s(2) + s(3)).gridsearch(X, y, progress=False)

# Check pairwise concurvity
concurvity(mod, X, full=False)
