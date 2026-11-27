check("gam_mod_k5" in globals() and gam_mod_k5.terms[0].n_coefs == 5, "`gam_mod_k5` should have 5 basis functions.")
check("gam_mod_k30" in globals() and gam_mod_k30.terms[0].n_coefs == 30, "`gam_mod_k30` should have 30 basis functions.")
__success__ = "Good job! Too few basis functions and the curve can't follow the data."
