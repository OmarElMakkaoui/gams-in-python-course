# gam_mod = LinearGAM(s(0)).fit(X, y) is already in your workspace
import numpy as np

XX = gam_mod.generate_X_grid(term=0)
B = gam_mod._modelmat(XX).toarray()
weighted = B * gam_mod.coef_

for j in range(weighted.shape[1] - 1):
    plt.plot(XX[:, 0], weighted[:, j], lw=1)
plt.plot(XX[:, 0], weighted.sum(axis=1), color="k", lw=3, label="sum")
plt.scatter(mcycle["times"], mcycle["accel"], s=8, color="grey")
plt.legend(); plt.xlabel("times"); plt.ylabel("accel")
