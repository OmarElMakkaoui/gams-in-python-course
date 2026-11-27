check("mod_hwy" in globals() and len(mod_hwy.terms) == 6, "Fit `mod_hwy` with one smooth per column.")
check("summary()" in __code__, "Print the model summary.")
__success__ = "Good! Now read the EDoF column to answer the question."
