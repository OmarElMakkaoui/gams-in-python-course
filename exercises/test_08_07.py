import numpy as _np
check(len(prob) == 7 and 0 <= min(prob) and max(prob) <= 1, "`prob` should hold one purchase probability per new customer.")
check(_np.allclose(prob, log_mod2.predict_proba(X_new)), "`prob` should be the model's predicted probabilities for `X_new`.")
check(_np.shape(ci) == (7, 2), "`ci` should have one row per customer, with lower and upper bounds.")
check(_np.allclose(ci, log_mod2.confidence_intervals(X_new, width=0.95)), "`ci` should be a 95% interval.")
__success__ = "Well done! Predictions with honest uncertainty."
