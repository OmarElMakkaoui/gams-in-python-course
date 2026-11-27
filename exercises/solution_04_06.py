import pandas as pd
from pygam import LinearGAM, s, l

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

import matplotlib.pyplot as plt
gam_mod = LinearGAM(s(0)).gridsearch(X, y, progress=False)

# Grid of times
XX = gam_mod.generate_X_grid(term=0)

# Partial effect and 95% confidence interval
pdep, ci = gam_mod.partial_dependence(term=0, X=XX, width=0.95)

# Partial residuals: data minus everything except this term
partial_res = y - gam_mod.predict(X) + gam_mod.partial_dependence(term=0, X=X)

plt.fill_between(XX[:, 0], ci[:, 0], ci[:, 1], color="#ec625D", alpha=0.3)
plt.plot(XX[:, 0], pdep, color="k", lw=2)
plt.scatter(mcycle["times"], partial_res, facecolors="none", edgecolors="grey", s=14)
plt.xlabel("times"); plt.ylabel("s(times)")
