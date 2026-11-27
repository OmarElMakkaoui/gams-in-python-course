check(dummies.shape[1] == 3 and set(np.unique(dummies.values)) <= {0.0, 1.0}, "`dummies` should hold one 0/1 column per drive type.")
check(sorted(t.by for t in mod_by.terms if not t.isintercept) == [1, 2, 3], "`mod_by` needs one smooth of weight per indicator column.")
check(all(t.feature == 0 for t in mod_by.terms if not t.isintercept), "Each smooth should be a smooth of weight (column 0).")
__success__ = "Excellent! Each drive type gets its own weight curve."
