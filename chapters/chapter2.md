---
title: '2 - Basis Functions and Smoothing'
description:
  'A flexible curve can easily over-fit. In this chapter you will control how wiggly a GAM can be with the number of basis functions and the smoothing parameter, and let pyGAM choose the right amount of smoothing automatically.'
prev: /chapter1
next: /chapter3
type: chapter
id: 2
---

<exercise id="1" title="Basis functions and smoothing" type="slides">

<slides source="chapter2_01">
</slides>

</exercise>

<exercise id="2" title="Setting complexity of the motorcycle model">

The number of basis functions in a smooth has a great impact on the shapes a model can take. Here, you'll practice modifying the number of basis functions in a model and examining the results.

In pyGAM the number of basis functions is the `n_splines` argument of `s()`. It must be at least 4 for the default cubic splines.

**Instructions**
- Fit a GAM with 5 basis functions to the `mcycle` data, with `accel` as a smooth function of `times`.
- Fit the same GAM again, but this time with 30 basis functions.
- Use the provided `plot_gam()` calls to visualize both models.

<codeblock id="02_02">

To specify the number of basis functions, add an `n_splines` argument to the smooth term, e.g. `s(0, n_splines=5)`.

</codeblock>

How does the model with 5 basis functions compare to the one with 30?

<choice>
<opt text="It is more wiggly">

Fewer basis functions means fewer building blocks, so fewer possible shapes.

</opt>
<opt text="It is too stiff to follow the dip and rebound of the data" correct="true">

Right. With only 5 basis functions the curve can't bend enough (its effective degrees of freedom are about 2.7), so it under-fits. With 30 it follows the data closely.

</opt>
<opt text="The two models are identical">

Look at the two plots again: the first curve is much flatter.

</opt>
</choice>

</exercise>

<exercise id="3" title="Using smoothing parameters to avoid overfitting">

The smoothing parameter balances between likelihood and wiggliness to optimize model fit. In pyGAM it is called `lam` (for $\lambda$) and is set on each term. Its default value is 0.6. Here, you'll examine smoothing parameters and fit models with different fixed smoothing parameters.

**Instructions**
- View the value of the smoothing parameter of the provided `gam_mod` model with its `lam` attribute.
- Fit two models to the `mcycle` data with `accel` as a smooth function of `times` and a smoothing parameter of:
    - 1000
    - 0.0001
- Visualize both models.

<codeblock id="02_03">

- The smoothing parameter of a fitted model is in `gam_mod.lam`.
- To set a smoothing parameter, use the `lam` argument of the term: `s(0, lam=1000)`.

</codeblock>

Which smoothing parameter gives a curve that chases the noise in the data?

<choice>
<opt text="lam=1000">

A large `lam` puts a big penalty on wiggliness, so that curve is very smooth (almost too smooth).

</opt>
<opt text="lam=0.0001" correct="true">

Yes. A tiny penalty lets the curve be as wiggly as its basis functions allow, so it starts fitting noise.

</opt>
</choice>

</exercise>

<exercise id="4" title="Complexity and smoothing together">

The number of basis functions and the smoothing parameters interact to control the wiggliness of a smooth function. Here you will see how changing both together affects model behavior.

**Instructions**
- Fit a GAM to the `mcycle` data with `accel` as a smooth function of `times` with 50 basis functions and a smoothing parameter of 0.0001.
- Print its effective degrees of freedom (EDoF), a measure of wiggliness, stored in `statistics_["edof"]`.
- Visualize the model.

<codeblock id="02_04">

- Set both arguments in the term: `s(0, n_splines=50, lam=0.0001)`.
- Effective degrees of freedom: `gam_mod.statistics_["edof"]`.

</codeblock>

The model has close to 50 effective degrees of freedom. What does that tell you?

<choice>
<opt text="The model is nearly unpenalized and over-fits" correct="true">

Correct. With a tiny penalty, almost every basis function is used freely, so the curve wiggles through the noise. A good model for these data needs far fewer degrees of freedom.

</opt>
<opt text="The model is very smooth">

A very smooth curve would have few effective degrees of freedom, close to 1 for a straight line.

</opt>
</choice>

</exercise>

<exercise id="5" title="Letting pyGAM choose the smoothing">

In practice, we rarely set the smoothing parameter by hand. In R, `mgcv` chooses it automatically, for example with REML. In pyGAM, the `gridsearch()` method tries a grid of `lam` values and keeps the one with the best **GCV** score (generalized cross-validation), which estimates how well the model would predict new data.

**Instructions**
- Fit the motorcycle model with `gridsearch()` instead of `fit()`.
- Print the chosen smoothing parameter and the effective degrees of freedom.
- Plot the model.

<codeblock id="02_05">

- `LinearGAM(s(0)).gridsearch(X, y)` fits the model for several values of `lam`. `progress=False` hides the progress bar.
- The chosen value is in `gam_mod.lam`.

</codeblock>

Why is choosing the smoothing parameter automatically a good idea?

<choice>
<opt text="It always produces a straight line">

No: it produces whatever amount of wiggliness the data support.

</opt>
<opt text="It balances fit and wiggliness using the data, avoiding both under- and over-fitting" correct="true">

Exactly. Combined with a generous number of basis functions, automatic smoothness selection is the recommended way to fit GAMs.

</opt>
<opt text="It makes the model fit the data points perfectly">

A perfect fit to the data points would be massive over-fitting.

</opt>
</choice>

</exercise>
