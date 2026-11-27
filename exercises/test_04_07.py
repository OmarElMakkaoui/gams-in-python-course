c = __code__.replace(" ", "")
check(c.count("plot_gam(") == 2, "Make two plots.")
check("residuals=True" in c, "Show the partial residuals.")
check("terms=[2]" in c, "The second plot should only show the price term (term 2).")
__success__ = "Nice! Price has a wide confidence band that easily contains a flat line."
