import numpy as np
check("XX" in globals() and XX.shape[1] == 1, "`XX` should be a grid of times for term 0.")
check(ci.shape == (len(XX), 2), "Ask `partial_dependence()` for a 95% confidence interval too.")
expected = y - gam_mod.predict(X) + gam_mod.partial_dependence(term=0, X=X)
check(np.allclose(np.asarray(partial_res), np.asarray(expected)), "Partial residuals are the residuals plus the term's effect at each data point.")
__success__ = "Great! You built a partial effect plot from scratch."
