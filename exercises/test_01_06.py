check("B" in globals() and getattr(B, "shape", None) == (100, 21), "`B` should be the dense model matrix on the grid: 100 rows, 21 columns.")
check("weighted" in globals() and np.allclose(weighted.sum(axis=1), gam_mod.predict(XX)), "The weighted basis functions should add up to the model's prediction.")
__success__ = "Exactly: the thick black curve, the sum of the weighted basis functions, is the GAM's prediction."
