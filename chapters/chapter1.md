---
title: '1 - Introduction to Generalized Additive Models'
description:
  'Discover why straight lines are not always enough. You will fit a linear model and a Generalized Additive Model to motorcycle crash data, see how much better the flexible model fits, and look inside it at the basis functions that make up a smooth curve.'
prev: null
next: /chapter2
type: chapter
id: 1
---

<exercise id="1" title="Introduction" type="slides">

<slides source="chapter1_01_introduction">
</slides>

</exercise>

<exercise id="2" title="How the exercises work">

Every exercise in this course has a code box like the one below. The code is real Python, and it runs **inside your browser**: press **Run Code** (or **Shift + Enter** inside the box) and the result appears in the dark **OUTPUT** panel, including plots.

The first run takes about 20 seconds because your browser downloads Python, numpy, pandas, matplotlib and [pyGAM](https://github.com/dswah/pyGAM). After that, runs are fast.

When an exercise has blanks written as `___`, replace them with your own code. **Submit** checks your answer, **Show hints** gives you a nudge, **Show solution** fills in the answer, and **Reset** brings back the starting code.

**Instructions**
- Load the `pandas` library with its usual alias `pd`.
- Read the motorcycle crash data from the file `"data/mcycle.csv"` with `pd.read_csv()`.
- Run the code and look at the first rows and the size of the data.

<codeblock id="01_02">

- Libraries are loaded with `import library as alias`, e.g. `import numpy as np`.
- `pd.read_csv("path/to/file.csv")` reads a CSV file into a DataFrame.

</codeblock>

How many observations (rows) does the `mcycle` data set contain?

<choice>
<opt text="2">

That is the number of columns: `times` and `accel`.

</opt>
<opt text="133" correct="true">

Right: `mcycle.shape` returns `(133, 2)`, so 133 measurements of 2 variables.

</opt>
<opt text="1000">

Look at the first number returned by `mcycle.shape`.

</opt>
</choice>

</exercise>

<exercise id="3" title="Motorcycle crash data: linear approach">

In this exercise, you will fit a linear model to a data set and visualize the results to see how well it captures relationships in the data. The data set, stored in a DataFrame named `mcycle`, contains measurements of acceleration of a crash-test dummy head during a motorcycle crash ([`MASS::mcycle`](https://www.rdocumentation.org/packages/MASS/topics/mcycle) in R). It has the acceleration (g) in the `accel` column and time (milliseconds) in the `times` column.

pyGAM is our modelling library. A model is described by **terms**: `l(0)` is a *linear* term for the first column of the predictors `X`, so `LinearGAM(l(0))` is exactly an ordinary linear regression.

**Instructions**
- Make a scatter plot of `accel` against `times` with `plt.scatter()`.
- Fit a linear model where `accel` is a linear function of `times` using the term `l(0)`.
- Run the code to see the fitted line drawn over the data.

<codeblock id="01_03">

- `plt.scatter(x, y)` plots `y` against `x`.
- `X` holds the predictor columns, so column `0` of `X` is `times`. A linear term for it is `l(0)`.

</codeblock>

Look at the plot. How well does the straight line describe the crash data?

<choice>
<opt text="Very well: the points sit close to the line">

Look again: the acceleration dips sharply, then rebounds and settles, but the line just drifts slowly upwards.

</opt>
<opt text="Poorly: the line misses the dip and rebound of the head acceleration" correct="true">

Exactly. The relationship is strongly non-linear, so a straight line cannot capture it. The pseudo R-squared printed in the output is below 0.1: the line explains less than 10% of the variation.

</opt>
</choice>

</exercise>

<exercise id="4" title="Motorcycle crash data: non-linear approach">

Now you will fit a non-linear model to the same `mcycle` data using a **smooth** term. In pyGAM, the term `s(0)` asks for a smooth, non-linear function of column `0`.

`plot_gam()` comes from `gamtools`, a small helper module made for this course. It draws each smooth like R's `plot.gam()`; `residuals=True` adds the data points around the curve.

**Instructions**
- Fit a model to the `mcycle` data where `accel` has a smooth, nonlinear relation to `times`.
- Print the pseudo R-squared of the model.
- Visualize the model fit using the provided call to `plot_gam()`.

<codeblock id="01_04">

- Swap the linear term `l(0)` for a smooth term `s(0)`.
- Model statistics live in the dictionary `gam_mod.statistics_`; the pseudo R-squared is `gam_mod.statistics_["pseudo_r2"]["explained_deviance"]`.

</codeblock>

The linear model explained about 9% of the variation in acceleration. How much does the GAM explain?

<choice>
<opt text="About 9%, the same as the linear model">

Check the printed pseudo R-squared: it is much larger.

</opt>
<opt text="About 50%">

Close, but check the printed value again.

</opt>
<opt text="About 79%" correct="true">

Yes! Swapping one straight line for a smooth curve takes us from about 9% to about 79% of the variation explained. This is the power of GAMs.

</opt>
</choice>

</exercise>

<exercise id="5" title="Parts of a non-linear function">

GAMs are made up of _basis functions_ that together compose the smooth terms in models. The `coef_` attribute holds the coefficients of these basis functions, followed by one coefficient for the intercept.

**Instructions**
- Print the model coefficients of `gam_mod`, which is already fitted for you.
- Print how many coefficients there are with `len()`.
- Use `gam_mod.terms` to see which terms the model contains.

<codeblock id="01_05">

- Coefficients are in `gam_mod.coef_`.
- The smooth `s(0)` uses 20 basis functions by default (its `n_splines` setting), and the model adds an intercept at the end.

</codeblock>

How many coefficients are there for the _basis functions_ that compose the smooth curve in this model?

<choice>
<opt text="1">

There is one coefficient for the intercept and more for the basis functions that make up the smooth term.

</opt>
<opt text="2">

That would be a straight line: an intercept and one slope.

</opt>
<opt text="20" correct="true">

Correct! The smooth is made up of 20 basis functions, each with its own coefficient. A GAM with just two variables can have many coefficients, which means it needs a bit more data than a linear model.

</opt>
<opt text="21">

Close. That's the number of coefficients in the model, but one of them is the intercept.

</opt>
</choice>

</exercise>

<exercise id="6" title="Seeing the basis functions">

To make the idea concrete, you can draw the basis functions yourself. `gam_mod._modelmat(X)` returns the *model matrix*: one column per basis function, evaluated at every value of `times`. Multiplying each column by its coefficient and adding everything up gives the fitted curve.

**Instructions**
- Compute the model matrix `B` for the grid of times `XX` (already prepared) and turn it into a regular array with `.toarray()`.
- Multiply each basis function by its coefficient: `B * gam_mod.coef_`.
- Run the code: the thin coloured curves are the weighted basis functions, and the thick black curve is their sum.

<codeblock id="01_06">

- `gam_mod._modelmat(XX).toarray()` gives a matrix with 21 columns (20 basis functions plus the intercept).
- Multiplying a matrix by a 1D array of the same length as its columns scales each column: `B * gam_mod.coef_`.

</codeblock>

What happens if you add up all the weighted basis functions (and the intercept)?

<choice>
<opt text="You get the fitted smooth curve" correct="true">

Yes. A smooth is literally a weighted sum of simple basis functions, and fitting the model means finding the weights.

</opt>
<opt text="You get a straight line">

Only if all the weights made the bumps cancel out. Here the sum follows the crash data closely.

</opt>
<opt text="You get the residuals">

Residuals are the differences between data and fit. The sum of weighted basis functions is the fit itself.

</opt>
</choice>

</exercise>
