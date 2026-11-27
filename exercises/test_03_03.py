check("style_code" in mpg and mpg["style_code"].nunique() == 5, "Create `style_code` from the `style` column.")
check("drive_code" in mpg and mpg["drive_code"].nunique() == 3, "Create `drive_code` from the `drive` column.")
names = sorted((t._name, t.feature) for t in mod_city2.terms if not t.isintercept)
check(names == [("factor_term", 3), ("factor_term", 4), ("factor_term", 5), ("spline_term", 0), ("spline_term", 1), ("spline_term", 2)],
      "`mod_city2` should be `s(0) + s(1) + s(2) + f(3) + f(4) + f(5)`.")
__success__ = "Well done! Smooth and categorical terms in one model."
