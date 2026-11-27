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

The number of basis functions in a smooth has a great impact on the shapes a model can take. In pyGAM it is set with the `n_splines` argument of `s()` (at least 4 for cubic splines).

**Instructions**
- Fit `gam_mod_k5`, a smooth of `times` with 5 basis functions.
- Fit `gam_mod_k30`, the same model with 30 basis functions.
- Compare the effective degrees of freedom (EDoF) and the plots.

<codeblock id="02_02" refs="s LinearGAM plot_gam">

Look at the arguments of `s()` in the reference.

</codeblock>

How does the model with 5 basis functions compare to the one with 30?

<choice>
<opt text="It is more wiggly">

Fewer basis functions means fewer building blocks, so fewer possible shapes.

</opt>
<opt text="It is too stiff to follow the dip and rebound of the data" correct="true">

Right. With only 5 basis functions the curve can't bend enough (about 2.7 EDoF), so it under-fits.

</opt>
<opt text="The two models are identical">

Compare the EDoF values and the plots again.

</opt>
</choice>

</exercise>

<exercise id="3" title="Using smoothing parameters to avoid overfitting">

The smoothing parameter $\lambda$ balances fit and wiggliness. In pyGAM it is called `lam`, is set per term, and its default is 0.6.

**Instructions**
- Print the smoothing parameter of the default model `gam_mod`.
- Fit `gam_mod_s1` with a smoothing parameter of 1000 and `gam_mod_s2` with 0.0001.

<codeblock id="02_03" refs="s LinearGAM plot_gam">

Fitted models expose their smoothing parameters as an attribute; terms accept one as an argument.

</codeblock>

Which smoothing parameter gives a curve that chases the noise in the data?

<choice>
<opt text="lam=1000">

A large `lam` puts a big penalty on wiggliness, so that curve is very smooth.

</opt>
<opt text="lam=0.0001" correct="true">

Yes. A tiny penalty lets the curve be as wiggly as its basis functions allow, so it starts fitting noise.

</opt>
</choice>

</exercise>

<exercise id="4" title="Complexity and smoothing together">

The number of basis functions and the smoothing parameter interact to control the wiggliness of a smooth.

**Instructions**
- Fit `gam_mod_sk` with 50 basis functions and a smoothing parameter of 0.0001.
- Print its effective degrees of freedom.

<codeblock id="02_04" refs="s statistics_ plot_gam">

The EDoF are in `statistics_`; print the dictionary's keys if you're not sure of the name.

</codeblock>

The model has close to 50 effective degrees of freedom. What does that tell you?

<choice>
<opt text="The model is nearly unpenalized and over-fits" correct="true">

Correct. Almost every basis function is used freely, so the curve wiggles through the noise.

</opt>
<opt text="The model is very smooth">

A very smooth curve would have few effective degrees of freedom, about 2 for a straight line.

</opt>
</choice>

</exercise>

<exercise id="5" title="Letting pyGAM choose the smoothing">

In practice we rarely set the smoothing parameter by hand. In R, `mgcv` chooses it with REML. In pyGAM, a model method tries a grid of `lam` values and keeps the one with the best **GCV** score (generalized cross-validation, an estimate of prediction error).

**Instructions**
- Fit `gam_mod` letting pyGAM choose the smoothing parameter (pass `progress=False` to hide the progress bar).
- Print the chosen smoothing parameter and the EDoF.

<codeblock id="02_05" refs="gridsearch LinearGAM plot_gam">

Look for the fitting method that searches over `lam` in the `LinearGAM` reference.

</codeblock>

Why is choosing the smoothing parameter automatically a good idea?

<choice>
<opt text="It always produces a straight line">

No: it produces whatever amount of wiggliness the data support.

</opt>
<opt text="It balances fit and wiggliness using the data" correct="true">

Exactly. With a generous number of basis functions, automatic smoothness selection is the recommended way to fit GAMs.

</opt>
<opt text="It makes the curve go through every data point">

That would be massive over-fitting.

</opt>
</choice>

</exercise>
