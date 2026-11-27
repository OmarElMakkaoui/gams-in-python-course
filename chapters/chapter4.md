---
title: '4 - Interpreting and Visualizing GAMs'
description:
  'Learn to read the summary of a GAM: how wiggly each term is, which terms matter, and whether a curve beats a straight line. Then make partial effect plots that show each smooth with its uncertainty and the data behind it.'
prev: /chapter3
next: /chapter5
type: chapter
id: 4
---

<exercise id="1" title="Interpreting GAM outputs" type="slides">

<slides source="chapter4_01">
</slides>

</exercise>

<exercise id="2" title="Significance and linearity (I)">

Let's look at the summary of a model of **highway** fuel efficiency (`hw_mpg`) with smooths of `weight`, `rpm`, `price`, `comp_ratio` (compression ratio) and `width`.

**Instructions**
- Fit `mod_hwy` with a smooth of each column of `X`, choosing smoothing automatically.
- Print the model summary, then answer the question below.

<codeblock id="04_02" refs="LinearGAM gridsearch summary">

pyGAM models have a method that prints a summary table.

</codeblock>

In the summary, which smooth term (by its column number) is the most wiggly, meaning it has the most effective degrees of freedom?

<choice>
<opt text="s(0): weight" correct="true">

Correct! With about 10 effective degrees of freedom, the weight effect is the most complex curve.

</opt>
<opt text="s(1): rpm">

rpm is quite wiggly too (about 8), but one term has even more EDoF.

</opt>
<opt text="s(3): comp_ratio">

The compression ratio smooth has only about 2 EDoF: it is almost a straight line.

</opt>
</choice>

</exercise>

<exercise id="3" title="Significance and linearity (II)">

Using the same model summary (it is printed again for you), look at the **P > x** column and the significance codes.

<codeblock id="04_03" refs="summary">

Terms with a p-value above 0.05 have no significance code (no `*`).

</codeblock>

Which of the following is true? (Remember: pyGAM's p-values are approximate and tend to be too small, so treat them as a rough guide.)

<choice>
<opt text="All five terms are significant">

Look at the significance codes: two terms have none.

</opt>
<opt text="price and width (s(2) and s(4)) are not significant" correct="true">

Right. Their p-values are well above 0.05, so we have no evidence that they affect highway mpg once the other variables are in the model.

</opt>
<opt text="comp_ratio is not significant because it is almost linear">

Significance and linearity are different things! The compression ratio effect is nearly linear (about 2 EDoF) but highly significant.

</opt>
</choice>

</exercise>

<exercise id="4" title="Does the curve beat a straight line?">

Is the extra flexibility of a GAM worth it? A common way to compare models is the **AIC** (Akaike Information Criterion). It rewards a good fit but penalizes complexity, and **lower is better**. pyGAM stores it in `statistics_["AIC"]`.

**Instructions**
- Fit a linear model `lm_mod` and a GAM `gam_mod` (with automatic smoothing) to the motorcycle data.
- Print the AIC and the pseudo R-squared of both models.

<codeblock id="04_04" refs="l s gridsearch statistics_">

Both numbers are in `statistics_`.

</codeblock>

What do the AIC values tell you?

<choice>
<opt text="The linear model is better: it has fewer parameters">

The AIC already accounts for the number of parameters, and the GAM's AIC is still much lower.

</opt>
<opt text="The GAM is much better, even after paying for its extra complexity" correct="true">

Yes. The GAM's AIC is about 180 points lower than the linear model's. A difference of more than a few points is already considered strong evidence.

</opt>
<opt text="AIC can't compare these two models">

Both models are fitted to the same data with the same response, so their AIC values can be compared.

</opt>
</choice>

</exercise>

<exercise id="5" title="Visualizing GAMs" type="slides">

<slides source="chapter4_05">
</slides>

</exercise>

<exercise id="6" title="Plotting the motorcycle crash model and data">

Before using the `plot_gam()` helper again, let's build a partial effect plot by hand. pyGAM's `partial_dependence()` method returns the effect of one term along a grid of values, plus a confidence interval when you pass `width=0.95`.

**Instructions**
- Create `XX`, a grid of `times` values for the smooth term.
- Compute the partial effect `pdep` on the grid and its 95% confidence interval `ci`.
- Compute `partial_res`: the residuals of the model plus the term's effect at each data point.

<codeblock id="04_06" refs="generate_X_grid partial_dependence predict fill_between">

- `partial_dependence()` returns a confidence interval when you give it a `width`.
- The residuals are `y` minus the model's predictions.

</codeblock>

Where is the confidence band of the crash model widest?

<choice>
<opt text="Where the curve dips the most">

The dip is well covered by data, so the curve is estimated precisely there.

</opt>
<opt text="Near the edges of the data, where there are few observations" correct="true">

Correct. Uncertainty grows where data are sparse, especially at the ends of the range.

</opt>
</choice>

</exercise>

<exercise id="7" title="Plotting multiple auto performance variables">

Now we'll plot several terms of a multivariate model with `plot_gam()`, which can also draw a subset of terms, like `select` in R's `plot.gam()`.

**Instructions**
- Plot all terms of `mod_hwy` with partial residuals.
- Then plot only the `price` term, with partial residuals.

<codeblock id="04_07" refs="plot_gam">

Read the docstring of `plot_gam()` in `gamtools.py`: one argument selects terms by position.

</codeblock>

</exercise>

<exercise id="8" title="Visualizing auto performance uncertainty">

`plot_gam()` can also change how uncertainty is shown:

- `shade=False` draws the confidence interval as dashed lines instead of a shaded area.
- `shift=True` adds the average prediction, so the y axis shows highway mpg instead of an effect centered on zero.

**Instructions**
- Plot only the `weight` effect with a dashed confidence interval.
- Plot it again with a shaded interval, on the scale of highway mpg.

<codeblock id="04_08" refs="plot_gam">

All the options are arguments of `plot_gam()`.

</codeblock>

After shifting by the intercept, what is the predicted highway mpg of the lightest cars (around 1,500 lbs)?

<choice>
<opt text="Around 10 mpg">

Check the y axis of the shifted plot at the left end of the curve.

</opt>
<opt text="Above 40 mpg" correct="true">

Yes, the lightest cars are by far the most efficient, at over 40 mpg on the highway (other variables held at their average effect).

</opt>
<opt text="Around 0 mpg">

That is the unshifted plot, where effects are centered on zero.

</opt>
</choice>

</exercise>
