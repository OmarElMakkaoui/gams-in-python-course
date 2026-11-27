_terms = [t for t in mod.terms if not t.isintercept]
check(sorted(t.feature for t in _terms) == [0, 1, 2], "`mod` needs one smooth for each of `t`, `wind` and `temp`.")
check([t.n_coefs for t in _terms if t.feature == 0][0] <= 10, "The trend smooth has too many basis functions: with that many, it can follow the seasons, which temperature should explain. Keep it at 10 or fewer.")
check("plot_gam(mod" in __code__.replace(" ", ""), "Plot the partial effects of `mod`.")
__success__ = "Nice. One curve for what we want to study, two for what we want to remove."
