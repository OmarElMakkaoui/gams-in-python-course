from pygam import LogisticGAM as _L
check(isinstance(log_mod, _L), "`log_mod` should be a logistic GAM, not a linear one.")
check(len([t for t in log_mod.terms if not t.isintercept]) == 1, "`log_mod` needs a single smooth of `mortgage_age`.")
import numpy as _np
check(abs(float(_np.ravel(_np.asarray(typical, dtype=float))[0]) - csale["mortgage_age"].median()) < 1e-9, "`typical` should hold the median mortgage age, as a 2-D input (one row, one column).")
check("predict_proba" in __code__, "Ask the model for a probability, not a class.")
__success__ = "Well done! Your first logistic GAM."
