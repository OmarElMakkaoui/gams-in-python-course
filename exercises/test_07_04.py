check(grid_sep(2)[:, 2].sum() == 100 and grid_sep(2)[:, 1].sum() == 0, "`grid_sep(k)` should set column `k` to 1.")
check((grid_fs(3)[:, 1] == 2).all(), "`grid_fs(k)` should set column 1 to `k - 1`.")
__success__ = "Great! Frequently flooded land is the most polluted near the river."
