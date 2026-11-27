check(mod2d.terms[0].istensor and [t.feature for t in mod2d.terms[0]._terms] == [0, 1], "`mod2d` should be `LinearGAM(te(0, 1))`.")
__success__ = "Great! Your first spatial GAM."
