import pandas as pd
from pygam import LinearGAM, s, l

mcycle = pd.read_csv("data/mcycle.csv")
X = mcycle[["times"]]
y = mcycle["accel"]

# Linear model and GAM
lm_mod = LinearGAM(___).fit(X, y)
gam_mod = LinearGAM(___).gridsearch(X, y, progress=False)

# Compare them
for name, mod in [("linear", lm_mod), ("GAM", gam_mod)]:
    print(name, "AIC:", round(mod.statistics_["___"], 1),
          " pseudo R2:", round(mod.statistics_["pseudo_r2"]["explained_deviance"], 3))
