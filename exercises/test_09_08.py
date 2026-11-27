_te = [t for t in mod_int.terms if t.istensor]
check(len(_te) == 1 and sorted(t.feature for t in _te[0]._terms) == [0, 1], "`mod_int` needs a tensor product smooth of time and wind.")
check(sorted(t.feature for t in mod_int.terms if not t.isintercept and not t.istensor) == [2], "Keep a separate smooth of temperature.")
__success__ = "With an interaction, the adjusted curve depends on the reference you pick."
