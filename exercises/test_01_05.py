check("coef_" in __code__, "Print `gam_mod.coef_`.")
check("len(gam_mod.coef_)" in __code__.replace(" ", ""), "Use `len(gam_mod.coef_)` to count the coefficients.")
__success__ = "Nice! 21 coefficients: 20 for the basis functions of s(0) and 1 for the intercept."
