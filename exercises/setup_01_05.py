import pandas as pd
from pygam import LinearGAM, s
mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]
gam_mod = LinearGAM(s(0)).fit(X, y)
