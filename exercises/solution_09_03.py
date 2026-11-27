import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

pollution = pd.read_csv("data/pollution.csv")
X = pollution[["t", "wind", "temp"]]
y = pollution["log_no2"]

mod = LinearGAM(s(0, n_splines=8) + s(1) + s(2)).gridsearch(X, y, progress=False)
plot_gam(mod, X, residuals=False)
