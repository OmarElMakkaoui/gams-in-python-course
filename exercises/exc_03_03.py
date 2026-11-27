import pandas as pd
from pygam import LinearGAM, s, f
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")

for col in ["fuel", "drive", "style"]:
    mpg[col + "_code"] = ___

X = mpg[["weight", "length", "price", "fuel_code", "drive_code", "style_code"]]
y = mpg["city_mpg"]
mod_city2 = ___

print(dict(enumerate(mpg["fuel"].astype("category").cat.categories)))
plot_gam(mod_city2, X, y, residuals=True)
