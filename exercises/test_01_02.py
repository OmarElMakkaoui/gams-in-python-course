check("mcycle" in globals(), "Did you create the `mcycle` DataFrame?")
check(isinstance(mcycle, pd.DataFrame), "`mcycle` should be a pandas DataFrame read with `pd.read_csv()`.")
check(list(mcycle.columns) == ["times", "accel"], "Did you read the file `data/mcycle.csv`?")
__success__ = "Well done! You have the motorcycle crash data loaded and ready to model."
