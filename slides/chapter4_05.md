---
type: slides
---

# Visualizing GAMs

Notes: Visualizing GAMs is a key part of understanding them. In this lesson we'll learn to make partial effect plots, and to show uncertainty and the data behind them.

---

# Partial effect plots

![Partial effect plots of three smooths](assets/images/partial-effects.png)

Notes: The plots of the smooths in a GAM are called partial effect plots. Each one shows how the prediction changes with one variable, with all the others held fixed. Because the model is additive, the model's prediction is the sum of these effects plus the intercept.

---

# By hand with pyGAM

```python
XX = gam_mod.generate_X_grid(term=0)
pdep, ci = gam_mod.partial_dependence(term=0, X=XX, width=0.95)

plt.plot(XX[:, 0], pdep)
plt.fill_between(XX[:, 0], ci[:, 0], ci[:, 1], alpha=0.3)
```

Notes: pyGAM gives us the ingredients for these plots. generate_X_grid creates a fine grid of values for one term, and partial_dependence returns the effect of that term along the grid. With width equal to 0.95, it also returns a 95 percent confidence interval. We then draw them with matplotlib.

---

# With the course helper

```python
from gamtools import plot_gam
plot_gam(gam_mod, X, y, residuals=True)
```

![plot_gam with residuals](assets/images/showing-data.png)

Notes: To save typing, this course provides plot_gam, which works like the plot function of R's mgcv package. It draws each term with its confidence band and a rug of the data along the x axis. With residuals=True it adds the partial residuals: the data points with the effects of the other terms removed. They show how well the smooth follows the data.

---

# Selecting terms

```python
plot_gam(mod_hwy, X, y, terms=[0, 2])
```

Notes: In a model with many terms, we can draw a subset of them with the terms argument, giving the positions of the terms we want.

---

# Showing uncertainty

![Shaded and dashed confidence intervals](assets/images/shading-se.png)

```python
plot_gam(mod, X, y, shade=False)    # dashed lines
plot_gam(mod, X, y, shift=True)     # add the intercept
```

Notes: By default the 95 percent confidence interval is drawn as a shaded band; shade=False draws dashed lines instead. Partial effects are centered around zero. With shift=True, the intercept is added so that the y axis is on the scale of the response, which is often easier to read.
