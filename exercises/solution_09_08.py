# mod, X, y, grid and at_reference() are already in your workspace

mod_int = LinearGAM(te(0, 1, n_splines=[8, 6]) + s(2)).gridsearch(X, y, progress=False)

diff_int = at_reference(mod_int, 3, 15) - at_reference(mod_int, 6, 5)
print(diff_int.min(), diff_int.max())
print("AIC additive:", mod.statistics_["AIC"], " interaction:", mod_int.statistics_["AIC"])
