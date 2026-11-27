check(lm_mod.terms[0]._name == "linear_term", "`lm_mod` should use a linear term, `l(0)`.")
check(gam_mod.terms[0]._name == "spline_term", "`gam_mod` should use a smooth term, `s(0)`.")
check('"AIC"' in __code__ or "'AIC'" in __code__, 'Print `statistics_["AIC"]` for both models.')
__success__ = "Well done! Lower AIC: the GAM wins by a wide margin."
