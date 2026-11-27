---
title: '6 - Spatial GAMs and Surfaces'
description:
  'Smooths can have more than one dimension. Using soil pollution data from the Netherlands, you will fit two-dimensional smooths over space, plot them as contour maps and 3D surfaces, and learn where those surfaces can no longer be trusted.'
prev: /chapter5
next: /chapter7
type: chapter
locked: true
id: 6
---

<exercise id="1" title="Two-dimensional smooths and spatial data" type="slides">

<slides source="chapter6_01">
</slides>

</exercise>

<exercise id="2" title="Modeling soil pollution in the Netherlands">

Let's model spatial data using the `meuse` dataset (from the R package [`sp`](https://www.rdocumentation.org/packages/sp/topics/meuse)). It contains measurements of heavy metal concentrations in the soil along the river Meuse in the Netherlands, along with the coordinates of each sample (`x`, `y`), the distance to the river (`dist`), the elevation (`elev`) and land use (`landuse`).

**Instructions**
- Inspect the data with `.head()` and `.info()`.
- Fit a GAM where `cadmium` is a two-dimensional smooth of `x` and `y`, with a tensor product term `te(0, 1)`.
- Print the summary and the number of coefficients.

<codeblock id="06_02">

- A smooth of two columns together is `te(0, 1)`.
- `len(mod2d.coef_)` counts the coefficients.

</codeblock>

How many coefficients does the 2D smooth use?

<choice>
<opt text="20">

That is the default for a one-dimensional smooth.

</opt>
<opt text="100" correct="true">

Correct: by default each margin of `te()` has 10 basis functions, and the tensor product combines them into 10 x 10 = 100. Together with the intercept, the model has 101 coefficients. 2D smooths need many parameters!

</opt>
<opt text="2">

That would be a linear model of x and y.

</opt>
</choice>

</exercise>

<exercise id="3" title="Adding more variables to predict soil pollution">

Now let's add the distance to the river and the elevation to the spatial model.

**Instructions**
- Fit a model of `cadmium` with a 2D smooth of `x` and `y`, plus one-dimensional smooths of `dist` and `elev`.
- Print the summary.

<codeblock id="06_03">

With `X = meuse[["x", "y", "dist", "elev"]]`, the model is `te(0, 1) + s(2) + s(3)`.

</codeblock>

What happened to the spatial smooth compared with the previous model?

<choice>
<opt text="Its effective degrees of freedom dropped from about 30 to about 12" correct="true">

Right. Distance to the river and elevation explain much of the spatial pattern, so the 2D smooth no longer needs to be as complex.

</opt>
<opt text="It became more wiggly">

Check the EDoF column: it is lower than before.

</opt>
<opt text="It disappeared from the model">

It is still in the model, and still significant.

</opt>
</choice>

</exercise>

<exercise id="4" title="Plotting and interpreting GAM interactions" type="slides">

<slides source="chapter6_04">
</slides>

</exercise>

<exercise id="5" title="Plotting the model surface">

Let's look at the spatial model. `plot_gam()` draws two-dimensional terms as **contour maps** (filled colours with contour lines), with the sampled locations as dots.

**Instructions**
- Plot all the terms of `mod2da`.

<codeblock id="06_05">

`plot_gam(mod2da, X)` plots every term, including the 2D one.

</codeblock>

Looking at the `s(dist)` panel, where is cadmium pollution highest?

<choice>
<opt text="Far from the river">

The curve falls quickly as distance increases.

</opt>
<opt text="Right next to the river" correct="true">

Yes. Heavy metals are deposited by the river during floods, so the soil closest to the river is the most polluted.

</opt>
</choice>

</exercise>

<exercise id="6" title="Customizing 3D plots">

`vis_gam()` from `gamtools` (modelled on R's `vis.gam()`) plots model predictions over any two variables, holding the others at typical values. With `plot_type="persp"` it draws a 3D surface. `theta` rotates the plot horizontally and `phi` tilts it vertically.

**Instructions**
- Make a 3D plot of the predictions of `mod2d` over `x` and `y`.
- Make the same plot rotated with `theta=135`.
- Make it once more, seen from higher up with `phi=60`.

<codeblock id="06_06">

- `vis_gam(mod2d, X, view=("x", "y"), plot_type="persp")`.
- Add `theta=135`, or `phi=60`.

</codeblock>

</exercise>

<exercise id="7" title="Extrapolation in surface plots">

A 2D smooth produces predictions everywhere, even far from any data, where they are pure extrapolation. The `too_far` argument of `vis_gam()` hides predictions that are farther than a given distance from the nearest data point (as a fraction of the plotting range, like in mgcv).

**Instructions**
- Make contour plots of `mod2d` over `x` and `y` with `too_far` set to 0.05, 0.1 and 0.25.
- The data points are added on top of each plot.

<codeblock id="06_07">

`vis_gam(mod2d, X, view=("x", "y"), plot_type="contour", too_far=0.1)`.

</codeblock>

Which `too_far` value hides the most of the map?

<choice>
<opt text="0.05" correct="true">

Correct: the smaller the distance, the closer to the data a prediction has to be to be shown. Choose a value that keeps the area your data actually represent.

</opt>
<opt text="0.25">

0.25 allows predictions far from the data, so it hides the least.

</opt>
</choice>

</exercise>
