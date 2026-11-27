check("gridsearch" in __code__, "Fit the model with `.gridsearch(X, y)`.")
check(abs(gam_mod.terms[0].lam[0] - 0.6) > 1e-6, "The smoothing parameter should have been chosen by `gridsearch()`.")
__success__ = "Great! gridsearch() picked the smoothing parameter for you."
