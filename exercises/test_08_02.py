from pygam import LogisticGAM as _L
check(isinstance(log_mod, _L), "Fit `log_mod` with `LogisticGAM`.")
check("predict_proba" in __code__, "Use `predict_proba()` to get the probability.")
__success__ = "Well done! Your first logistic GAM."
