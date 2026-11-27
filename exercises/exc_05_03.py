from pygam import LinearGAM, s
from gamtools import gam_sim, gam_check

dat = gam_sim(n=600, scale=0.6, seed=0)
X = dat[["x0", "x1", "x2", "x3"]]
y = dat["y"]

mod2 = ___
___
