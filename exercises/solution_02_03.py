import pandas as pd
from pygam import LinearGAM, s
from gamtools import plot_gam

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

gam_mod = LinearGAM(s(0)).fit(X, y)

# Extract the smoothing parameter
print("Default lam:", gam_mod.lam)

# Fix the smoothing parameter at 1000
gam_mod_s1 = LinearGAM(s(0, lam=1000)).fit(X, y)

# Fix the smoothing parameter at 0.0001
gam_mod_s2 = LinearGAM(s(0, lam=0.0001)).fit(X, y)

# Plot both models
plot_gam(gam_mod_s1, X, y, residuals=True)
plot_gam(gam_mod_s2, X, y, residuals=True)
