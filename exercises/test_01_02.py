check("t_min" in globals(), "Store the answer in `t_min`.")
check(abs(float(t_min) - 21.2) < 1e-9, "`t_min` should be the value of `times` where `accel` is lowest.")
__success__ = "Well done! The strongest deceleration happens about 21 ms after impact."
