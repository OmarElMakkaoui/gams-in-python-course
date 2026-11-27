c = __code__.replace(" ", "")
check("trans=expit" in c, "Use `trans=expit` for the probability scale.")
check("shift=True" in c, "Use `shift=True` to center on the average prediction.")
__success__ = "Nice! Probabilities are much easier to explain than log-odds."
