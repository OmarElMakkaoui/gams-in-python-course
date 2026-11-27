check(len(prob) == 7 and 0 <= min(prob) and max(prob) <= 1, "`prob` should hold the 7 probabilities from `predict_proba()`.")
check(ci.shape == (7, 2), "`ci` should come from `confidence_intervals(X_new, width=0.95)`.")
__success__ = "Well done! Predictions with honest uncertainty."
