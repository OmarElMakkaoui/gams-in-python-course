import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

pollution = pd.read_csv("data/pollution.csv")
X = pollution[["t", "wind", "temp"]]
y = pollution["log_no2"]

mod = ___
___
