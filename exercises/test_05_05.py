check(sorted(t.feature for t in mod.terms if not t.isintercept) == [0, 1, 2, 3], "Fit one smooth per column.")
check("full=True" in __code__.replace(" ", ""), "Ask for the overall concurvity of each term.")
__success__ = "Good! Weight is the most redundant with the other size variables."
