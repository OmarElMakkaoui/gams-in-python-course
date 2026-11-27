c = __code__.replace(" ", "")
check("residuals=True" in c, "Show the partial residuals with `residuals=True`.")
check("terms=[2]" in c, "The second plot should only show term 2: `terms=[2]`.")
__success__ = "Nice! Price has a wide confidence band that easily contains a flat line."
