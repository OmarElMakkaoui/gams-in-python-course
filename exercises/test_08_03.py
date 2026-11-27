from pygam import LogisticGAM as _L
check(isinstance(log_mod2, _L), "`log_mod2` should be a logistic GAM.")
check(sorted(t.feature for t in log_mod2.terms if not t.isintercept) == list(range(7)), "`log_mod2` needs one smooth for each of the 7 columns of `X`.")
check("summary()" in __code__, "Print the model summary to read the p-values.")
__success__ = "Great! Now find the terms without significance codes."
