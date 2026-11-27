check(lm_mod.terms[0]._name == "linear_term", "`lm_mod` should be a linear model.")
check(gam_mod.terms[0]._name == "spline_term", "`gam_mod` should use a smooth term.")
check("AIC" in __code__, "Print the AIC of both models.")
__success__ = "Well done! Lower AIC: the GAM wins by a wide margin."
