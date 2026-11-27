check("XX" in globals() and XX.shape == (100, 1), "Create the grid with `gam_mod.generate_X_grid(term=0)`.")
check("ci" in globals() and ci.shape == (100, 2), "Use `width=0.95` to get the confidence interval.")
__success__ = "Great! You built a partial effect plot from scratch."
