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

Every exercise has a code box like the one below. The code is real Python and it runs **inside your browser**: press **Run Code** (or **Shift + Enter** in the box) and the result appears in the **OUTPUT** panel, plots included. The first run takes about 20 seconds while your browser loads Python, numpy, pandas, matplotlib and pyGAM; after that, runs are fast.

Replace each `___` with your own code. **Submit** checks your answer, **Show hints** gives a nudge, **Show solution** fills in the answer and **Reset** restores the starting code. Each exercise lists the functions you need under **Reference**: follow the links to their documentation.

The data, `mcycle`, are measurements of the head acceleration of a crash-test dummy during a motorcycle crash ([`MASS::mcycle`](https://www.rdocumentation.org/packages/MASS/topics/mcycle) in R): `times` in milliseconds after impact, and `accel` in g.

**Instructions**
- Find the time (in ms) at which the head acceleration is at its lowest, and store it in `t_min`.

<codeblock id="01_02" refs="read_csv idxmin">

Find the row label of the minimum of `accel`, then look up `times` in that row.

</codeblock>

At what moment is the deceleration strongest?

<choice>
<opt text="Right at impact (about 2 ms)">

At the start, the acceleration is still close to zero.

</opt>
<opt text="About 21 ms after impact" correct="true">

Right: the head reaches about -134 g at 21.2 ms, then rebounds. Keep this dip and rebound in mind for the next exercises.

</opt>
<opt text="At the end of the recording">

By the end, the acceleration has settled back around zero.

</opt>
</choice>

</exercise>

<exercise id="3" title="Motorcycle crash data: linear approach">

In this exercise, you will fit a linear model to the `mcycle` data and see how well it captures the relationship between `accel` and `times`.

pyGAM describes a model as a sum of **terms**. `l(i)` is a linear term for column `i` of the predictors `X`, so a model with a single linear term is an ordinary linear regression. Fitted pyGAM models store summary numbers in their `statistics_` dictionary.

**Instructions**
- Fit `lm_mod`, a model where `accel` is a linear function of `times`.
- Draw the fitted line over the data using the model's predictions.
- Print the model's pseudo R-squared (the share of variation explained).

<codeblock id="01_03" refs="LinearGAM l predict statistics_ scatter">

- `LinearGAM(terms).fit(X, y)` fits a model.
- The pseudo R-squared is stored under the `"pseudo_r2"` key of `statistics_`; print it to see its parts.

</codeblock>

Look at the plot. How well does the straight line describe the crash data?

<choice>
<opt text="Very well: the points sit close to the line">

Look again: the acceleration dips sharply, then rebounds and settles, but the line just drifts slowly upwards.

</opt>
<opt text="Poorly: the line misses the dip and rebound" correct="true">

Exactly. The relationship is strongly non-linear: the line explains less than 10% of the variation.

</opt>
</choice>

</exercise>

<exercise id="4" title="Motorcycle crash data: non-linear approach">

Now fit a non-linear model to the same data. In pyGAM, `s(i)` is a **smooth** term: a flexible, non-linear function of column `i`.

`plot_gam()` comes from `gamtools`, a small module written for this course: it draws each smooth with its confidence band, and `residuals=True` adds the data.

**Instructions**
- Fit `gam_mod`, where `accel` is a smooth function of `times`.
- Print its pseudo R-squared.

<codeblock id="01_04" refs="LinearGAM s statistics_ plot_gam">

Swap the linear term of the previous exercise for a smooth one.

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

Yes! Swapping one straight line for a smooth curve takes us from about 9% to about 79% of the variation explained.

</opt>
</choice>

</exercise>

<exercise id="5" title="Parts of a non-linear function">

GAMs are made up of _basis functions_ that together compose the smooth terms. Each basis function has a coefficient; the model's coefficients are in `coef_`, and the terms (with their settings) in `terms`.

**Instructions**
- `gam_mod` from the previous exercise is already fitted.
- Store the total number of coefficients of the model in `n_coef`.
- Store the number of basis functions of the smooth term in `n_basis`, reading it from the model rather than typing a number.

<codeblock id="01_05" refs="LinearGAM s">

- Each term in `gam_mod.terms` knows how many coefficients it uses (`n_coefs`).
- The default number of basis functions is an argument of `s()`.

</codeblock>

Why does the model have one more coefficient than the smooth has basis functions?

<choice>
<opt text="The extra coefficient is the intercept" correct="true">

Correct. 20 basis functions for the smooth plus 1 intercept. A GAM with a single predictor already has many coefficients, so it needs more data than a linear model.

</opt>
<opt text="The extra coefficient is the smoothing parameter">

The smoothing parameter is not a coefficient: it controls how the coefficients are estimated.

</opt>
<opt text="pyGAM adds a linear term automatically">

Look at `gam_mod.terms`: there is only the smooth and the intercept.

</opt>
</choice>

</exercise>

<exercise id="6" title="Seeing the basis functions">

Let's draw the basis functions themselves. Internally, pyGAM builds a **model matrix**: one column per basis function, evaluated at each value of the predictor. `gam_mod._modelmat(X)` returns it as a sparse matrix. Each column times its coefficient is a weighted basis function, and their sum is the fitted curve.

**Instructions**
- Compute `B`, the model matrix on the grid `XX`, as a regular (dense) array.
- Compute `weighted`, every basis function multiplied by its coefficient.

<codeblock id="01_06" refs="LinearGAM generate_X_grid">

- Sparse matrices from scipy have a `.toarray()` method.
- Multiplying a 2D array by a 1D array with as many entries as it has columns scales each column.

</codeblock>

What do you get when you add up all the weighted basis functions (and the intercept)?

<choice>
<opt text="The fitted smooth curve" correct="true">

Yes. A smooth is literally a weighted sum of simple basis functions, and fitting the model means finding the weights.

</opt>
<opt text="A straight line">

Only if all the bumps cancelled out. Here the sum follows the crash data closely.

</opt>
<opt text="The residuals">

Residuals are the differences between data and fit. The sum of weighted basis functions is the fit itself.

</opt>
</choice>

</exercise>
