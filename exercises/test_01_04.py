check("gam_mod" in globals(), "Did you fit `gam_mod`?")
check(gam_mod.terms[0]._name == "spline_term", "`gam_mod` should use a smooth term: `s(0)`.")
__success__ = "Excellent! The smooth follows the dip and rebound of the crash data."
