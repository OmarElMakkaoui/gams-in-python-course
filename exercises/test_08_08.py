import numpy as _np
_ref = [log_mod2.partial_dependence(term=i, X=customer)[0] - log_mod2.partial_dependence(term=i, X=X).mean() for i in range(7)]
check(len(contrib) == 7, "Compute one contribution per term (7 terms).")
check(_np.allclose(contrib, _ref, atol=1e-6), "Each value is the customer's partial dependence for that term minus the mean partial dependence over `X`.")
__success__ = "Excellent! You can explain exactly why the model rates this customer highly."
