# mod, X, y, grid and at_reference() are already in your workspace

mod_int = ___

diff_int = at_reference(mod_int, 3, 15) - at_reference(mod_int, 6, 5)
print(diff_int.min(), diff_int.max())
print("AIC additive:", mod.statistics_["AIC"], " interaction:", mod_int.statistics_["AIC"])
