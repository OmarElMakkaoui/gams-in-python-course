check([t.n_coefs for t in mod.terms if not t.isintercept] == [4, 4, 4, 4], "`mod` should have a smooth of each column with 4 basis functions.")
check("gam_check(mod" in __code__.replace(" ", ""), "Run the diagnostics on `mod`.")
__success__ = "Good! Now read the k-index and p-value columns."
