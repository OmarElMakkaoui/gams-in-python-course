check(sorted(X.columns) == ["length", "price", "weight"], "`X` should hold the weight, length and price columns.")
names = [t._name for t in mod_city.terms if not t.isintercept]
check(names == ["spline_term"] * 3 and sorted(t.feature for t in mod_city.terms if not t.isintercept) == [0, 1, 2],
      "`mod_city` should have one smooth for each column of `X`.")
__success__ = "Great! Three smooth terms, added together."
