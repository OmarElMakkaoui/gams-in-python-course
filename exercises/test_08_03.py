check(sorted(t.feature for t in log_mod2.terms if not t.isintercept) == list(range(7)), "Include a smooth for each of the 7 columns: `s(0) + s(1) + ... + s(6)`.")
__success__ = "Great! Now find the terms without significance codes."
