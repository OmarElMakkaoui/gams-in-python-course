check("gam_mod_sk" in globals(), "Did you fit `gam_mod_sk`?")
check(gam_mod_sk.terms[0].n_coefs == 50, "Use 50 basis functions: `n_splines=50`.")
check(abs(gam_mod_sk.terms[0].lam[0] - 0.0001) < 1e-12, "Use a smoothing parameter of 0.0001: `lam=0.0001`.")
__success__ = "Well done! Many basis functions and almost no penalty: a very wiggly, over-fitted curve."
