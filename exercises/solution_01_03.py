import pandas as pd
import matplotlib.pyplot as plt
from pygam import LinearGAM, l

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]   # predictors (column 0 is times)
y = mcycle["accel"]     # response

# Scatter plot of acceleration against time
plt.scatter(mcycle["times"], mcycle["accel"], facecolors="none", edgecolors="k")

# Fit a linear model: accel is a linear function of times
lm_mod = LinearGAM(l(0)).fit(X, y)

# Draw the fitted line
plt.plot(mcycle["times"], lm_mod.predict(X), color="#ec625D", lw=2)
plt.xlabel("times (ms)"); plt.ylabel("accel (g)")
print("Pseudo R-squared:", round(lm_mod.statistics_["pseudo_r2"]["explained_deviance"], 3))
