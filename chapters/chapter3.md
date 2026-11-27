---
title: '3 - Multivariate GAMs'
description:
  'Real data have many variables. Here you will build GAMs of car fuel efficiency that add up several smooth terms, mix them with linear and categorical terms, and let a smooth change shape between groups of cars.'
prev: /chapter2
next: /chapter4
type: chapter
id: 3
---

<exercise id="1" title="Multivariate GAMs" type="slides">

<slides source="chapter3_01">
</slides>

</exercise>

<exercise id="2" title="Multivariate GAMs of auto performance">

GAMs can accept multiple variables of different types. In the following exercises, you'll work with the `mpg` dataset from the R package [`gamair`](https://www.rdocumentation.org/packages/gamair/topics/mpg), which describes 195 cars, to practice fitting models of different forms. (We renamed columns like `city.mpg` to `city_mpg`, and dropped 10 cars with missing values.)

In pyGAM, terms refer to **column positions** in `X`. If `X = mpg[["weight", "length", "price"]]`, then `s(0)` is weight, `s(1)` is length and `s(2)` is price.

**Instructions**
- Use `.head()` and `.info()` to examine the `mpg` data set.
- Fit a GAM to these data to predict `city_mpg` as the sum of smooth functions of `weight`, `length`, and `price`.
- Use the `plot_gam()` call provided to visualize the model.

<codeblock id="03_02">

Terms are added together with `+`: `s(0) + s(1) + s(2)` is the sum of three smooth functions, of columns 0, 1 and 2 of `X`.

</codeblock>

Which variable has the strongest and most clearly non-linear effect on city fuel efficiency?

<choice>
<opt text="weight" correct="true">

Yes. City mpg drops steeply as weight increases, then levels off for heavy cars.

</opt>
<opt text="length">

The length effect is weaker and its confidence band is wide.

</opt>
<opt text="price">

Price has an effect, but it is smaller and closer to linear than the weight effect.

</opt>
</choice>

</exercise>

<exercise id="3" title="Adding categorical variables to the auto performance model">

Now you'll include categorical variables in your model. In pyGAM, a categorical (factor) term is written `f()`. Its column must contain **integer codes** (0, 1, 2, ...), so we convert text categories with `.astype("category").cat.codes`.

**Instructions**
- Convert `fuel`, `drive`, and `style` to integer codes (the first is done for you).
- Fit a GAM modeling `city_mpg` as a sum of smooth functions of `weight`, `length`, and `price`, plus factor terms for `fuel`, `drive`, and `style`.
- Visualize the model.

<codeblock id="03_03">

- Columns 3, 4 and 5 of `X` are the three codes, so the factor terms are `f(3) + f(4) + f(5)`.
- Mix smooth and factor terms with `+`: `s(0) + s(1) + s(2) + f(3) + f(4) + f(5)`.

</codeblock>

`fuel` is coded 0 = diesel and 1 = gas. What does the `f(fuel_code)` panel show?

<choice>
<opt text="Diesel cars have better city fuel efficiency than gas cars, all else being equal" correct="true">

Right: the diesel level sits several mpg above the gas level, after accounting for weight, length, price, drive and style.

</opt>
<opt text="Gas cars have better city fuel efficiency">

Look at which level (0 = diesel, 1 = gas) has the higher value.

</opt>
<opt text="Fuel type has no effect">

The two levels are far apart and their error bars don't overlap.

</opt>
</choice>

</exercise>

<exercise id="4" title="Category-level smooths for different auto types">

Now you'll extend your model so a smooth can take a different shape for each level of a categorical variable. In R's `mgcv` this is written `s(weight, by = drive)`. In pyGAM, the `by` argument of `s()` *multiplies* the smooth by another column. Multiplying by a 0/1 indicator column switches the smooth on for one group only, so we fit one smooth per drive type.

**Instructions**
- Create one 0/1 indicator column per drive type with `pd.get_dummies()` (done for you).
- Fit a model where `city_mpg` is a smooth function of `weight` with a **separate smooth for each drive type**, using `by=` with the indicator columns 1, 2 and 3.
- Run the code to plot the predicted curve for each drive type.

<codeblock id="03_04">

- A smooth of column 0 that only applies to the cars where column 1 equals 1 is `s(0, by=1)`.
- You need three of them: `s(0, by=1) + s(0, by=2) + s(0, by=3)`.

</codeblock>

Note: pyGAM smooths are not centered like mgcv's, so each group's smooth already carries its own average level, and we do not need to add a separate `f(drive)` term as we would in R.

Look at the curves. For which drive type is the weight effect most uncertain?

<choice>
<opt text="fwd (front-wheel drive)">

Front-wheel drive cars are the most common (116 cars), so their curve is estimated well.

</opt>
<opt text="rwd (rear-wheel drive)">

There are 71 rear-wheel drive cars, enough to estimate their curve reasonably well.

</opt>
<opt text="4wd (four-wheel drive)" correct="true">

Correct. There are only 8 four-wheel drive cars, so the 4wd curve is poorly constrained. Separate smooths per group need enough data in every group.

</opt>
</choice>

</exercise>
