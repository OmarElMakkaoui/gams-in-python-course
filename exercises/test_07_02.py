check(sorted(t.by for t in mod_sep.terms if not t.isintercept) == [1, 2, 3], "`mod_sep` should be `s(0, by=1) + s(0, by=2) + s(0, by=3)`.")
__success__ = "Well done! One distance curve per flooding class."
