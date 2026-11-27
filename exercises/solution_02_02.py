import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

# Fit a GAM with 5 basis functions
gam_mod_k5 = LinearGAM(s(0, n_splines=5)).fit(X, y)

# Fit with 30 basis functions
gam_mod_k30 = LinearGAM(s(0, n_splines=30)).fit(X, y)

# Visualize the GAMs
plot_gam(gam_mod_k5, X, y, residuals=True)
plot_gam(gam_mod_k30, X, y, residuals=True)
