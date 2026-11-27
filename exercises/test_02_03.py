check(".lam" in __code__, "Print the smoothing parameter of `gam_mod`.")
check("gam_mod_s1" in globals() and abs(gam_mod_s1.terms[0].lam[0] - 1000) < 1e-9, "`gam_mod_s1` should use a smoothing parameter of 1000.")
check("gam_mod_s2" in globals() and abs(gam_mod_s2.terms[0].lam[0] - 0.0001) < 1e-12, "`gam_mod_s2` should use a smoothing parameter of 0.0001.")
__success__ = "Nice! A big lambda gives a stiff curve; a tiny lambda lets it chase the noise."
