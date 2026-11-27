check("lm_mod" in globals(), "Did you fit `lm_mod`?")
check(len(lm_mod.terms) == 2 and lm_mod.terms[0]._name == "linear_term", "`lm_mod` should contain one linear term: `l(0)`.")
check("plt.scatter" in __code__, "Use `plt.scatter()` to plot the data.")
__success__ = "Great! The straight line clearly misses the shape of the data. Let's see if a GAM does better."
