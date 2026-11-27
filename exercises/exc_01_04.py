import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

# Fit the model with a smooth term for times
gam_mod = LinearGAM(___).fit(X, y)

# Print the pseudo R-squared
print("Pseudo R-squared:", round(gam_mod.statistics_["pseudo_r2"]["___"], 3))

# Plot the results
plot_gam(gam_mod, X, y, residuals=True)
