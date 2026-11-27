import numpy as _np
_gw = mod.partial_dependence(term=1, X=X); _gt = mod.partial_dependence(term=2, X=X)
check(len(_np.ravel(g_wind)) == len(X) and len(_np.ravel(g_temp)) == len(X), "`g_wind` and `g_temp` need one value per day.")
check(_np.allclose(_np.ravel(g_wind) - _np.mean(g_wind), _gw - _gw.mean()) and _np.allclose(_np.ravel(g_temp) - _np.mean(g_temp), _gt - _gt.mean()), "Use the estimated wind and temperature curves of `mod`, evaluated on every day of `X`.")
check(abs(_np.mean(g_wind)) < 1e-8 and abs(_np.mean(g_temp)) < 1e-8, "pyGAM's curves are not centered. As in Definition 2, each nuisance curve must average to zero over the data, or you also remove part of the level.")
__success__ = "Exactly. Now compare the drop between years before and after adjustment."
