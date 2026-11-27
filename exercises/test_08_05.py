c = __code__.replace(" ", "")
check(c.count("plot_gam(log_mod2") >= 2, "Make two plots of `log_mod2`.")
check("trans=expit" in c, "The second plot needs the logistic function as its transformation.")
check("shift=True" in c, "Center the probability-scale plot on the average prediction.")
__success__ = "Nice! Probabilities are much easier to explain than log-odds."
