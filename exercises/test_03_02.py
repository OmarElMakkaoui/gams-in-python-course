check("mod_city" in globals(), "Did you fit `mod_city`?")
names = [t._name for t in mod_city.terms if not t.isintercept]
check(names == ["spline_term"] * 3, "`mod_city` should contain three smooth terms: `s(0) + s(1) + s(2)`.")
check(sorted(t.feature for t in mod_city.terms if not t.isintercept) == [0, 1, 2], "Use one smooth for each of the columns 0, 1 and 2.")
__success__ = "Great! Three smooth terms, added together."
