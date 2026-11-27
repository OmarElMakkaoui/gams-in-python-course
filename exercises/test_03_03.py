check(mpg["style_code"].nunique() == 5 and mpg["style_code"].min() == 0, "Each `_code` column should hold integer codes 0, 1, 2, ...")
names = sorted((t._name, t.feature) for t in mod_city2.terms if not t.isintercept)
check(names == [("factor_term", 3), ("factor_term", 4), ("factor_term", 5), ("spline_term", 0), ("spline_term", 1), ("spline_term", 2)],
      "Use smooths for the three numeric columns and factor terms for the three codes.")
__success__ = "Well done! Smooth and categorical terms in one model."
