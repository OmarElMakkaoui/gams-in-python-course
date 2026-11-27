check("gam_mod" in globals(), "Fit a model called `gam_mod`.")
check(gam_mod.terms[0]._name == "spline_term", "`gam_mod` should use a smooth term of `times`.")
check("explained_deviance" in __code__, "Print the pseudo R-squared.")
__success__ = "Excellent! The smooth follows the dip and rebound of the crash data."
