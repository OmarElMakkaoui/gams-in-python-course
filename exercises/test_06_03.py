t = [x for x in mod2da.terms if not x.isintercept]
check(len(t) == 3 and t[0].istensor, "`mod2da` should be `te(0, 1) + s(2) + s(3)`.")
check([x.feature for x in t[1:]] == [2, 3], "Add smooths of columns 2 (dist) and 3 (elev).")
__success__ = "Well done! Distance and elevation take over part of the spatial pattern."
