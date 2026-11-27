check(len([t for t in mod_both.terms if not t.isintercept]) == 3, "`mod_both` should be `te(0, 1) + s(2) + te(0, 1, 2, n_splines=5)`.")
__success__ = "Excellent! The interaction improves the model beyond the main effects."
