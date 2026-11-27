import pandas as pd
from pygam import LinearGAM, s, f
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")

# Convert categories to integer codes
mpg["fuel_code"] = mpg["fuel"].astype("category").cat.codes
mpg["drive_code"] = mpg["drive"].astype("category").cat.codes
mpg["style_code"] = mpg["style"].astype("category").cat.codes
print(dict(enumerate(mpg["fuel"].astype("category").cat.categories)))

# Fit the model
X = mpg[["weight", "length", "price", "fuel_code", "drive_code", "style_code"]]
y = mpg["city_mpg"]
mod_city2 = LinearGAM(s(0) + s(1) + s(2) + f(3) + f(4) + f(5)).gridsearch(X, y, progress=False)

# Plot the model
plot_gam(mod_city2, X, y, residuals=True)
