check("lm_mod" in globals(), "Fit a model called `lm_mod`.")
check(len(lm_mod.terms) == 2 and lm_mod.terms[0]._name == "linear_term", "`lm_mod` should contain a single linear term.")
check("predict" in __code__, "Draw the line with the model's predictions.")
check("explained_deviance" in __code__, "Print the pseudo R-squared stored in the model's statistics.")
__success__ = "Great! The straight line clearly misses the shape of the data."
