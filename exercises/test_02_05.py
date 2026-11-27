check("gridsearch" in __code__, "Let pyGAM choose the smoothing parameter.")
check(abs(gam_mod.terms[0].lam[0] - 0.6) > 1e-6, "The smoothing parameter should have been chosen automatically.")
__success__ = "Great! The smoothing parameter was picked for you."
