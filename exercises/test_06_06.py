c = __code__.replace(" ", "")
check(c.count('plot_type="persp"') == 3, 'Use `plot_type="persp"` in all three plots.')
check("theta=135" in c, "Rotate the second plot with `theta=135`.")
check("phi=60" in c, "Tilt the third plot with `phi=60`.")
__success__ = "Well done! Rotating a 3D surface helps you see its shape."
