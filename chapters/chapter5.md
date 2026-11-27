---
title: '5 - Model Checking and Concurvity'
description:
  'A GAM is only as good as its assumptions. Here you will run model diagnostics, find and fix smooths with too few basis functions, and detect concurvity, the non-linear cousin of collinearity, between variables.'
prev: /chapter4
next: /chapter6
type: chapter
id: 5
---

<exercise id="1" title="Model checking with gam_check()" type="slides">

<slides source="chapter5_01">
</slides>

</exercise>

<exercise id="2" title="Reading model diagnostics">

`gam_check()` (from the course's `gamtools` module, modelled on R's `gam.check()`) prints a table that helps you test whether each smooth has enough basis functions, and draws four residual plots.

Here you'll run it on a model fitted to simulated data, `gam_sim()`, where `y` is the sum of a sine wave of `x0`, an exponential curve of `x1`, a wiggly double hump of `x2`, and no effect of `x3`. **Instructions**
- Fit `mod`, a smooth of each of the four predictors with only **4 basis functions each**, with automatic smoothing.
- Run the diagnostics on `mod`, then answer the question.

<codeblock id="05_02" refs="s gridsearch gam_check gam_sim">

`gam_check()` needs the model, the predictors and the response.

</codeblock>

Which smooth clearly needs more basis functions?

<choice>
<opt text="s(x0)">

Its k-index is about 1 and its p-value is high: no sign of a problem.

</opt>
<opt text="s(x1)">

Its k-index is close to 1 with a high p-value.

</opt>
<opt text="s(x2)" correct="true">

Correct. Its k-index is far below 1 and its p-value is about 0: the residuals still contain a pattern along `x2`. Also, its edf equals k', so the smooth uses every basis function it has.

</opt>
<opt text="s(x3)">

Its p-value is borderline, but x3 has no real effect at all. The clear problem is elsewhere.

</opt>
</choice>

</exercise>

<exercise id="3" title="Fixing problems with model diagnostics">

You can often fix a smooth with too few basis functions by simply giving it more. Let's do that for `x2`.

**Instructions**
- Fit `mod2`: like `mod`, but give the smooth of `x2` 12 basis functions.
- Check the new model.

<codeblock id="05_03" refs="s gam_check">

Only the smooth of x2 changes.

</codeblock>

What changed after the refit?

<choice>
<opt text="Nothing: the k-index of s(x2) is still very low">

Look again at the new table: the k-index is now about 1.

</opt>
<opt text="The k-index of s(x2) is close to 1 and the residual plots look much better" correct="true">

Yes! The smooth now has enough flexibility. The residuals are smaller and more normal, and the pseudo R-squared jumped from about 0.82 to 0.97.

</opt>
<opt text="All smooths now have 12 basis functions">

We only changed the smooth of x2.

</opt>
</choice>

</exercise>

<exercise id="4" title="Checking concurvity" type="slides">

<slides source="chapter5_04">
</slides>

</exercise>

<exercise id="5" title="Examining overall concurvity in auto data">

Let's look at concurvity in a model of highway fuel efficiency with smooths of the size of the car: `length`, `width`, `height` and `weight`.

`concurvity()` from `gamtools` is a simplified version of R's `concurvity()`: for each smooth, it measures (from 0 to 1) how well the other smooths' basis functions can reproduce it.

**Instructions**
- Fit `mod` with a smooth of each column of `X`, with automatic smoothing.
- Inspect the overall concurvity of each term.

<codeblock id="05_05" refs="s gridsearch concurvity">

See the `full` argument of `concurvity()`.

</codeblock>

Which smooth has the highest overall concurvity?

<choice>
<opt text="s(length)">

Length is high, but one variable is even higher.

</opt>
<opt text="s(height)">

Height has the lowest concurvity of the four: height is fairly independent of the other variables.

</opt>
<opt text="s(weight)" correct="true">

Correct. Weight can be almost perfectly predicted from the other dimensions of a car: heavier cars are longer and wider.

</opt>
</choice>

</exercise>

<exercise id="6" title="Examining concurvity between auto variables">

Now look at concurvity between **pairs** of terms with `full=False`. Entry [a, b] of the matrix tells how much term a can be explained by term b.

**Instructions**
- Inspect the pairwise concurvity of the model.

<codeblock id="05_06" refs="concurvity">

The same function returns a matrix with one row and one column per term.

</codeblock>

Which variable is best explained by `length` alone?

<choice>
<opt text="width">

Width is related to length (about 0.72), but another variable is more so.

</opt>
<opt text="height">

Height is only weakly related to length.

</opt>
<opt text="weight" correct="true">

Correct: about 0.84 of the weight smooth is explained by the length smooth. Keeping both is fine if you know about it, but expect wider confidence intervals and be careful interpreting each effect alone.

</opt>
</choice>

</exercise>
