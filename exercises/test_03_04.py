bys = sorted(t.by for t in mod_by.terms if not t.isintercept)
check(bys == [1, 2, 3], "`mod_by` should be `s(0, by=1) + s(0, by=2) + s(0, by=3)`.")
check(all(t.feature == 0 for t in mod_by.terms if not t.isintercept), "Each smooth should be a smooth of weight, column 0.")
__success__ = "Excellent! Each drive type gets its own weight curve."
