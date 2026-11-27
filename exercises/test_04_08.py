c = __code__.replace(" ", "")
check(c.count("terms=[0]") == 2, "Plot only the weight term (term 0) in both plots.")
check("shade=False" in c, "Draw the first interval as dashed lines.")
check("shift=True" in c, "Shift the second plot to the scale of highway mpg.")
__success__ = "Well done! Shifting puts the effect on the scale of highway mpg."
