from pygam import LinearGAM, s
from gamtools import gam_sim, gam_check

dat = gam_sim(n=600, scale=0.6, seed=0)
X = dat[["x0", "x1", "x2", "x3"]]
y = dat["y"]

# Fit the model with 4 basis functions per smooth
mod = LinearGAM(s(0, n_splines=4) + s(1, n_splines=4) +
                s(2, n_splines=4) + s(3, n_splines=4)).gridsearch(X, y, progress=False)

# Run the check function
gam_check(mod, X, y)
