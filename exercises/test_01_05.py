check(int(n_coef) == 21, "`n_coef` should be the total number of coefficients of `gam_mod`.")
check(int(n_basis) == 20, "`n_basis` should be the number of basis functions of the smooth term (look at `gam_mod.terms`).")
__success__ = "Nice! 21 coefficients: 20 for the basis functions and 1 for the intercept."
