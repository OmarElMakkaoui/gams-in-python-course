import numpy as np
import matplotlib.pyplot as plt

# A fine grid of times to draw smooth curves
XX = gam_mod.generate_X_grid(term=0)

# Model matrix: one column per basis function (+ the intercept)
B = gam_mod._modelmat(XX).toarray()

# Weight each basis function by its coefficient
weighted = B * gam_mod.coef_

for j in range(weighted.shape[1] - 1):          # skip the intercept column
    plt.plot(XX[:, 0], weighted[:, j], lw=1)
plt.plot(XX[:, 0], weighted.sum(axis=1), color="k", lw=3, label="sum = fitted smooth")
plt.scatter(mcycle["times"], mcycle["accel"], s=8, color="grey")
plt.legend(); plt.xlabel("times"); plt.ylabel("accel")
