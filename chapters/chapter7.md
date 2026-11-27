---
title: '7 - Interactions: Categories and Tensors'
description:
  'When the effect of one variable depends on another, you need interactions. You will let a smooth change with a category, flooding frequency, and build tensor product smooths that combine variables measured on very different scales, like space and elevation.'
prev: /chapter6
next: /chapter8
type: chapter
locked: true
id: 7
---

<exercise id="1" title="Visualizing categorical-continuous interactions" type="slides">

<slides source="chapter7_01">
</slides>

</exercise>

<exercise id="2" title="Soil pollution under different flooding frequencies">

Does the way copper pollution falls with distance from the river depend on how often the land floods? The `ffreq` column of `meuse` is the flooding frequency class: 1 = once in two years, 2 = once in ten years, 3 = once in 50 years.

**Instructions**
- Create one 0/1 indicator column per flooding class (done for you).
- Fit a model of `copper` with a **separate smooth of `dist` for each flooding class**, using `by=` with the indicator columns.
- Print the summary.

<codeblock id="07_02">

Column 0 is `dist`, columns 1 to 3 are the indicators: `s(0, by=1) + s(0, by=2) + s(0, by=3)`.

</codeblock>

</exercise>

<exercise id="3" title="A factor-smooth interaction">

Separate smooths are estimated independently. An alternative is a **factor-smooth interaction**, similar to mgcv's `bs = "fs"`: a tensor product of a smooth of `dist` with a categorical margin. In pyGAM you build it with `te()` and tell it that the second variable is categorical with `dtype=["numerical", "categorical"]`. The categories must be integer codes 0, 1, 2.

**Instructions**
- Fit a model of `copper` with a factor-smooth interaction of `dist` and `ffreq`.
- Compare its AIC with the separate-smooths model.

<codeblock id="07_03">

`te(0, 1, dtype=["numerical", "categorical"])` builds the factor-smooth from columns 0 (dist) and 1 (the ffreq code).

</codeblock>

Which model has the lower AIC here?

<choice>
<opt text="Separate smooths" correct="true">

Correct, though only by about 5 points. Both models tell a similar story; the factor-smooth version shares one smoothing setup across classes, which helps most when some classes have little data.

</opt>
<opt text="The factor-smooth interaction">

Check the printed AIC values again: lower is better.

</opt>
</choice>

</exercise>

<exercise id="4" title="Plotting pollution under different flooding frequencies">

Let's compare the curves of the two models.

**Instructions**
- Complete the helper function so that it fills the right column for each flooding class, then run the code to plot the predicted copper curve for each class, for both models.

<codeblock id="07_04">

- In the separate-smooths model, class `k` (1, 2 or 3) is switched on by setting column `k` of the grid to 1.
- In the factor-smooth model, column 1 holds the class code `k - 1`.

</codeblock>

What do the curves show?

<choice>
<opt text="Copper falls with distance from the river in every flooding class, from higher levels where floods are frequent" correct="true">

Yes. Land flooded every couple of years receives the most polluted sediment, so its copper levels near the river are the highest.

</opt>
<opt text="Copper increases with distance from the river">

The curves all start high next to the river and decrease.

</opt>
<opt text="Flooding frequency makes no difference">

The class 1 curve starts much higher than the others.

</opt>
</choice>

</exercise>

<exercise id="5" title="Interactions with different scales: Tensors" type="slides">

<slides source="chapter7_05">
</slides>

</exercise>

<exercise id="6" title="Pollution models with multi-scale interactions">

The pattern of cadmium over space may itself change with elevation. Space (in meters, over kilometers) and elevation (a few meters) have very different scales, which is exactly what tensor products handle well: each variable gets its own basis functions and its own smoothing parameter.

**Instructions**
- Fit a model of `cadmium` with a three-way tensor product of `x`, `y` and `elev`. To keep it fast, use 5 basis functions per variable: `n_splines=5`.
- Print the summary.

<codeblock id="07_06">

`te(0, 1, 2, n_splines=5)` is a tensor product of the first three columns.

</codeblock>

How many basis functions does the three-way tensor have?

<choice>
<opt text="15">

That would be 5 + 5 + 5, but tensor products multiply.

</opt>
<opt text="125" correct="true">

Right: 5 x 5 x 5 = 125. Tensor products get big quickly, which is why we used fewer basis functions per variable.

</opt>
<opt text="1000">

That would be the default of 10 basis functions per variable: 10 x 10 x 10.

</opt>
</choice>

</exercise>

<exercise id="7" title="Teasing apart multi-scale interactions">

Is the interaction worth it? In R you would split the model into main effects and a pure interaction with `ti()`. pyGAM has no `ti()`, but we can still compare three models with AIC:

1. additive: `te(x, y) + s(elev)`
2. interaction only: `te(x, y, elev)`
3. both: `te(x, y) + s(elev) + te(x, y, elev)`

**Instructions**
- Fit the three models (the first two are done) and print their AIC.

<codeblock id="07_07">

The third model adds all the terms: `te(0, 1) + s(2) + te(0, 1, 2, n_splines=5)`.

</codeblock>

Which model has the lowest AIC?

<choice>
<opt text="The additive model">

It is better than the interaction-only model, but not the best.

</opt>
<opt text="The interaction-only model">

It has the highest AIC of the three.

</opt>
<opt text="The model with main effects and the interaction" correct="true">

Correct. Main effects capture most of the pattern; the interaction adds a smaller adjustment. Because pyGAM's terms are not constrained to be separate like mgcv's `ti()`, interpret each term of this model with care and focus on its overall predictions.

</opt>
</choice>

</exercise>
