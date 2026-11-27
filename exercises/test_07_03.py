t = mod_fs.terms[0]
check(t.istensor and [x.dtype for x in t._terms] == ["numerical", "categorical"], 'Use `te(0, 1, dtype=["numerical", "categorical"])`.')
__success__ = "Nice! Two ways to let a smooth depend on a category."
