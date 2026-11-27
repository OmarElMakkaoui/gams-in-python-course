---
title: '9 - Normalization: Removing Unwanted Effects'
description:
  'Pollution depends on emissions, but also on the weather. In this chapter you will use the additive structure of a GAM to remove the effect of unwanted covariates, check numerically why a simple subtraction is enough, and see when the method breaks down.'
prev: /chapter8
next: null
type: chapter
id: 9
---

<exercise id="1" title="Why normalize?" type="slides">

<slides source="chapter9_01">
</slides>

</exercise>

<exercise id="2" title="A windier year">

The `pollution` data hold two years of daily nitrogen dioxide concentrations in a city:

| variable | meaning |
|---|---|
| `date`, `year` | day of the measurement |
| `t` | time in years since 1 January 2024 |
| `wind` | daily mean wind speed (m/s) |
| `temp` | daily mean temperature (°C) |
| `log_no2` | log of the daily NO2 concentration |

The data are simulated, so we know the truth: emissions decline slowly, and wind and temperature each have a non-linear effect.

**Instructions**
- Compute `yearly`, a table with the mean of `log_no2`, `wind` and `temp` for each year.
- Run the code to plot the series, colored by wind speed.

<codeblock id="09_02" refs="read_csv groupby scatter">

Group by the year, select the columns, then aggregate.

</codeblock>

`log_no2` drops by about 0.36 between 2024 and 2025. Can we conclude that emissions fell by that much?

<choice>
<opt text="Yes, the drop is in the data">

The data show the drop, but not its cause. Look at the wind column of `yearly`.

</opt>
<opt text="No, 2025 was also much windier, and wind disperses pollution" correct="true">

Right. Mean wind speed went from about 3.5 to 5.5 m/s. Part of the drop is the weather, and the raw data cannot tell us how much.

</opt>
<opt text="No, temperature was very different in 2025">

Mean temperature is almost the same in both years.

</opt>
</choice>

</exercise>

<exercise id="3" title="One curve to keep, two to remove">

Let's fit the model of the fiche: a smooth of the covariate of interest, time, and a smooth of each nuisance covariate, wind and temperature.

**Instructions**
- Fit `mod`, a GAM of `log_no2` with a smooth of `t` limited to **8 basis functions**, and default smooths of `wind` and `temp`, with automatic smoothing.
- Plot its partial effects without residuals.

<codeblock id="09_03" refs="LinearGAM s gridsearch plot_gam">

The column order of `X` sets the term numbers. Only the time smooth needs a non-default number of basis functions.

</codeblock>

Why limit the smooth of time to 8 basis functions?

<choice>
<opt text="To make the model faster to fit">

Speed is not the issue with 730 rows.

</opt>
<opt text="So that the trend cannot follow the seasons, which temperature is meant to explain" correct="true">

Correct. Temperature follows the season. A very wiggly trend could absorb part of the temperature effect, and the two would get mixed. This is the concurvity of chapter 5, and the first limit of normalization.

</opt>
<opt text="Because pyGAM needs fewer basis functions for time variables">

pyGAM treats `t` like any other number.

</opt>
</choice>

How does wind speed affect the log concentration?

<choice>
<opt text="Linearly: each extra m/s lowers it by the same amount">

The curve is clearly not a straight line.

</opt>
<opt text="Strongly at low wind speeds, then levelling off" correct="true">

Right. Going from calm to a light breeze disperses a lot of pollution. Beyond 6 or 7 m/s, extra wind changes little. A linear model would get this badly wrong.

</opt>
<opt text="Wind has no visible effect">

Compare the range of the wind panel with the range of the time panel.

</opt>
</choice>

</exercise>

<exercise id="4" title="Adjusted predictions" type="slides">

<slides source="chapter9_04">
</slides>

</exercise>

<exercise id="5" title="Adjusted observations">

The adjusted observations are the data minus the estimated nuisance curves: $y_i^{\text{adj}} = y_i - \hat g_{\text{wind}}(z_{i1}) - \hat g_{\text{temp}}(z_{i2})$.

There is a catch. In the fiche, each curve averages to zero over the data. **pyGAM's curves are not centered**: `partial_dependence()` returns each term as it is stored in the model, with an arbitrary constant.

**Instructions**
- Compute `g_wind` and `g_temp`: the estimated wind and temperature effects on each day, each centered to average zero over the data.
- Run the code to compare the yearly means of the raw and adjusted series.

<codeblock id="09_05" refs="partial_dependence">

In `X`, wind is term 1 and temperature is term 2. Evaluate them on the whole of `X`, then remove each one's mean.

</codeblock>

After adjustment, by how much does `log_no2` drop between 2024 and 2025?

<choice>
<opt text="About 0.36, as in the raw data">

Compare the two columns: the adjusted drop is smaller.

</opt>
<opt text="About 0.21: roughly 40% of the raw drop was due to the weather" correct="true">

Correct. The adjusted means are about 3.96 and 3.74. The data were simulated with a true decline of about 0.23 between the yearly means, so the adjustment recovers it well.

</opt>
<opt text="Close to 0: the whole drop was the wind">

There is still a clear drop after adjustment.

</opt>
</choice>

</exercise>

<exercise id="6" title="Removing or averaging?">

Proposition 4 of the fiche says that, for a GAM, predicting under the weather of every observed day and averaging gives exactly the adjusted prediction. Let's check it on a grid of 50 time points.

With pyGAM's uncentered curves, the subtraction reads: intercept + trend curve + the average contribution of each nuisance curve over the data. The intercept is the last coefficient, `mod.coef_[-1]`.

**Instructions**
- Compute `avg`: for each time in `grid`, predict with the time set to that value and the weather of every observed day, then average.
- Complete `sub`, the adjusted prediction by subtraction.
- Check that the two agree.

<codeblock id="09_06" refs="predict partial_dependence coef_ column_stack full allclose">

- For `avg`, build a 3-column input with the same number of rows as `Xa`: a constant time column, then the observed wind and temperature.
- For `sub`, the trend is term 0 evaluated on `G`, and each nuisance average is a term evaluated on `X` then averaged.

</codeblock>

`np.allclose()` returns `True`. How many predictions did each method need?

<choice>
<opt text="50 for both">

`avg` predicts under 730 weather conditions at each time point.

</opt>
<opt text="36,500 for averaging, 50 for subtraction" correct="true">

Right: 50 time points times 730 days. For a black-box model like a random forest, averaging (called partial dependence) is the only option. For a GAM, additivity and centring reduce it to one subtraction.

</opt>
<opt text="730 for averaging, 1 for subtraction">

Count the time points too.

</opt>
</choice>

</exercise>

<exercise id="7" title="Choosing a reference">

Instead of average weather, we may want to report pollution under fixed reference conditions, for example 3 m/s of wind and 15 °C. Proposition 5 says that the choice of reference only shifts the curve.

**Instructions**
- Complete `at_reference()`: predict along `grid` with wind and temperature held at the given values.
- Run the code to compare two references.

<codeblock id="09_07" refs="predict column_stack full">

The input needs 50 rows and the same three columns as `X`, in the same order.

</codeblock>

What do the printed minimum and maximum of `diff` tell you?

<choice>
<opt text="The difference changes along time, so the trend depends on the reference">

Look at the two values: they are the same.

</opt>
<opt text="The difference is the same at every time, so the reference moves the curve without changing its shape" correct="true">

Correct. The trend terms cancel, and the difference is $\hat g_{\text{wind}}(3) - \hat g_{\text{wind}}(6) + \hat g_{\text{temp}}(15) - \hat g_{\text{temp}}(5)$, about 0.03 here.

</opt>
</choice>

</exercise>

<exercise id="8" title="When effects interact">

Now let's break additivity on purpose: let the effect of wind change over time with a tensor product smooth.

**Instructions**
- Fit `mod_int`: a tensor smooth of time and wind (8 and 6 basis functions), plus a smooth of temperature, with automatic smoothing.
- Run the code to compare the references and the AIC of both models.

<codeblock id="09_08" refs="te s gridsearch statistics_">

A tensor product smooth combines several columns in a single term, and its `n_splines` accepts one value per column.

</codeblock>

What do you conclude?

<choice>
<opt text="The difference now varies along time, but the additive model has a lower AIC, so we keep it" correct="true">

Right. With an interaction, the adjusted curve depends on the reference (Remark 6 of the fiche). Here the data were simulated without one, and AIC prefers the additive model. With real data, if an interaction is needed, report the reference you chose, and expect a different curve with another one.

</opt>
<opt text="The difference is still constant">

The minimum and maximum now differ.

</opt>
<opt text="The interaction model is better, so normalization is impossible">

Look at the AIC values: lower is better.

</opt>
</choice>

</exercise>

<exercise id="9" title="Limits and going further" type="slides">

<slides source="chapter9_09">
</slides>

</exercise>
