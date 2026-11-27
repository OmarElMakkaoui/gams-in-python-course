check("mod_hwy" in globals() and len(mod_hwy.terms) == 6, "Fit `mod_hwy` with five smooth terms.")
check("summary()" in __code__, "Print the summary with `mod_hwy.summary()`.")
__success__ = "Good! Now read the EDoF column to answer the question."
