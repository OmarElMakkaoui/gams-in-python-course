import numpy as _np
_ref = _np.array([mod.predict(_np.column_stack([_np.full(len(Xa), t), Xa[:, 1], Xa[:, 2]])).mean() for t in grid])
check(_np.shape(avg) == (50,), "`avg` needs one value per point of `grid`.")
check(_np.allclose(avg, _ref), "For each time in `grid`, replace the time column of every row of `Xa` by that time, predict, and take the mean.")
check(_np.shape(sub) == (50,) and _np.allclose(sub, _ref), "`sub` is missing a piece: pyGAM's intercept is not the fiche's alpha, because its curves are not centered. Add the average contribution of each nuisance curve over `X`.")
__success__ = "Proposition 4, checked numerically: one subtraction does the work of 36,500 predictions."
