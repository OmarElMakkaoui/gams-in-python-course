t = tensor_mod.terms[0]
check(t.istensor and [x.feature for x in t._terms] == [0, 1, 2], "Use `te(0, 1, 2, n_splines=5)`.")
check(t.n_coefs == 125, "Use 5 basis functions per variable: `n_splines=5`.")
__success__ = "Well done! 125 basis functions for one term."
