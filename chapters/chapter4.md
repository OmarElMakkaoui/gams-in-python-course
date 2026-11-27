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
- Fit the model with `gridsearch()`.
- Print the model summary with `.summary()`.
- Then answer the question below.

<codeblock id="04_02">

The summary of a fitted model is printed by `mod_hwy.summary()`.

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

<codeblock id="04_03">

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
- Fit a linear model (`l(0)`) and a GAM (`s(0)`, with `gridsearch()`) to the motorcycle data.
- Print the AIC and the pseudo R-squared of both models.

<codeblock id="04_04">

- `lm_mod.statistics_["AIC"]` and `gam_mod.statistics_["AIC"]`.
- The pseudo R-squared is `statistics_["pseudo_r2"]["explained_deviance"]`.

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
- Create a grid of `times` with `generate_X_grid(term=0)`.
- Compute the partial effect and its 95% confidence interval with `partial_dependence()`.
- Draw the curve, the shaded interval, and the partial residuals.

<codeblock id="04_06">

- `pdep, ci = gam_mod.partial_dependence(term=0, X=XX, width=0.95)`.
- `ci[:, 0]` is the lower and `ci[:, 1]` the upper bound, ready for `plt.fill_between()`.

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

Now we'll plot several terms of a multivariate model with `plot_gam()`. Its `terms` argument selects which terms to draw, by position, like `select` in R's `plot.gam()`.

**Instructions**
- Plot all terms of `mod_hwy` with partial residuals.
- Then plot only the third term, `price` (term number 2).

<codeblock id="04_07">

- `plot_gam(mod, X, y, residuals=True)` plots every term.
- `plot_gam(mod, X, y, terms=[2])` plots just term 2.

</codeblock>

</exercise>

<exercise id="8" title="Visualizing auto performance uncertainty">

`plot_gam()` can also change how uncertainty is shown:

- `shade=False` draws the confidence interval as dashed lines instead of a shaded area.
- `shift=True` adds the model intercept, so the y axis shows actual highway mpg instead of a centered effect.

**Instructions**
- Plot the `weight` effect (term 0) with a dashed confidence interval.
- Plot it again with a shaded interval, shifted by the intercept.

<codeblock id="04_08">

Combine arguments: `plot_gam(mod_hwy, X, y, terms=[0], shade=True, shift=True)`.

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
