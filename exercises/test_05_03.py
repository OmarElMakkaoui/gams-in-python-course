check([t.n_coefs for t in mod2.terms if not t.isintercept] == [4, 4, 12, 4], "`mod2` should have 12 basis functions for x2 (column 2) and 4 for the others.")
check("gam_check(mod2" in __code__.replace(" ", ""), "Run `gam_check(mod2, X, y)`.")
__success__ = "Fixed! The smooth of x2 now captures the double hump."
