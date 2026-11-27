import pandas as pd
from pygam import LinearGAM, s, f
from gamtools import plot_gam

mpg = pd.read_csv("data/mpg.csv")

# Examine the data
print(mpg.___())
mpg.___()

# Fit the model: city_mpg ~ s(weight) + s(length) + s(price)
X = mpg[["weight", "length", "price"]]
y = mpg["city_mpg"]
mod_city = LinearGAM(___).gridsearch(X, y, progress=False)

# Plot the model
plot_gam(mod_city, X, y, residuals=True)
