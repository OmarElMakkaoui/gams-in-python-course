---
type: slides
---

# Plotting and interpreting GAM interactions

Notes: Interactions are harder to visualize than 1D smooths. Here we'll learn ways to plot them.

---

# Contour plots

```python
plot_gam(mod2da, X)
```

![Contour plot of a 2D smooth](assets/images/contour.png)

Notes: plot_gam draws a 2D term as a contour map, like a topographic map. Colours and contour lines show the size of the effect; warm colours are high values. Dots show where data were sampled.

---

# 3D surfaces with vis_gam()

```python
vis_gam(mod2d, X, view=("x", "y"), plot_type="persp", theta=-60, phi=30)
```

![3D perspective plot](assets/images/persp.png)

Notes: vis_gam draws model predictions over two variables, holding all other variables at their median, or most common value. With plot_type persp, it draws a 3D surface. theta rotates the plot around the vertical axis and phi changes the viewing angle from above.

---

# Contours with vis_gam()

```python
vis_gam(mod2d, X, view=("x", "y"), plot_type="contour")
```

![Contour plot from vis_gam](assets/images/vis-contour.png)

Notes: With plot_type contour, vis_gam makes a map of predictions. Unlike plot_gam, which shows one term alone, vis_gam shows the whole model's prediction, including the intercept and other terms.

---

# Too far from the data

```python
vis_gam(mod2d, X, view=("x", "y"), plot_type="contour", too_far=0.1)
```

![Contour plot hiding extrapolation](assets/images/toofar.png)

Notes: Surfaces are drawn over a rectangle, but data rarely fill a rectangle. Far from the data, predictions are extrapolations and can be wild. The too_far argument hides predictions farther from the nearest data point than a fraction of the plot's range. Here the river-shaped sampling area becomes obvious.
