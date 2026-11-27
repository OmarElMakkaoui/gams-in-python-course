import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

# Fit the GAM with 50 basis functions and lam = 0.0001
gam_mod_sk = LinearGAM(s(0, n_splines=50, lam=0.0001)).fit(X, y)

# Effective degrees of freedom
print("EDoF:", round(gam_mod_sk.statistics_["edof"], 1))

# Visualize the model
plot_gam(gam_mod_sk, X, y, residuals=True)
