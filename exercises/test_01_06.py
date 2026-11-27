check("weighted" in globals() and weighted.shape == (100, 21), "`weighted` should be `B * gam_mod.coef_`, a 100 x 21 matrix.")
check(np.allclose(weighted.sum(axis=1), gam_mod.predict(XX)), "The weighted basis functions should add up to the model prediction. Did you multiply by `gam_mod.coef_`?")
__success__ = "Exactly: the thick black curve, the sum of the weighted basis functions, is the GAM's prediction."
