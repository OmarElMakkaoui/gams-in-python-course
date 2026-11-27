import pandas as _pd
check(isinstance(yearly, _pd.DataFrame) and len(yearly) == 2, "`yearly` should have one row per year.")
check({"log_no2", "wind"} <= set(yearly.columns), "`yearly` needs at least the mean of `log_no2` and of `wind`.")
check(abs(yearly["wind"].iloc[1] - pollution.loc[pollution.year == 2025, "wind"].mean()) < 1e-9, "Each row should hold yearly means.")
__success__ = "Good. Keep those two yearly averages in mind."
