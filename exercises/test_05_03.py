check([t.n_coefs for t in mod2.terms if not t.isintercept] == [4, 4, 12, 4], "Give x2 12 basis functions and keep 4 for the others.")
check("gam_check(mod2" in __code__.replace(" ", ""), "Check the new model.")
__success__ = "Fixed! The smooth of x2 now captures the double hump."
