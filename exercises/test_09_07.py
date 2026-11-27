import numpy as _np
_a = mod.predict(_np.column_stack([grid, _np.full(50, 3.0), _np.full(50, 15.0)]))
check(_np.allclose(at_reference(mod, 3, 15), _a), "`at_reference()` should predict along `grid` with wind and temperature held at the given values, in the column order t, wind, temp.")
__success__ = "Proposition 5: the reference moves the whole curve, never its shape."
