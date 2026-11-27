---
title: '8 - Logistic GAMs for Classification'
description:
  'GAMs are not limited to continuous outcomes. In this chapter you will model a yes/no outcome, whether a bank customer buys a product, with a logistic GAM, plot effects on the log-odds and probability scales, and predict and explain the behaviour of new customers.'
prev: /chapter7
next: /chapter9
type: chapter
locked: true
id: 8
---

<exercise id="1" title="Types of model outcomes" type="slides">

<slides source="chapter8_01">
</slides>

</exercise>

<exercise id="2" title="Classifying purchasing behavior">

Let's fit some logistic GAMs to the `csale` data, which describes customers of a bank and whether they bought an insurance product (`purchase` = 1) or not (0), with variables about their accounts:

| variable | meaning |
|---|---|
| `n_acts` | number of credit accounts |
| `bal_crdt_ratio` | balance to credit ratio |
| `avg_prem_balance` | average balance of premium accounts |
| `retail_crdt_ratio` | retail balance to credit ratio |
| `avg_fin_balance` | average balance of finance accounts |
| `mortgage_age` | age of mortgage |
| `cred_limit` | credit limit |

**Instructions**
- Fit `log_mod`, a logistic GAM of `purchase` with a smooth of `mortgage_age` and automatic smoothing.
- Build `typical`, a one-row input holding the median mortgage age, and print the model's probability of purchase for it.

<codeblock id="08_02" refs="LogisticGAM s gridsearch predict_proba">

- The model class changes, but the term syntax and the fitting method are the same as for `LinearGAM`.
- pyGAM expects a 2-D input even for a single customer. A method that returns a class (0 or 1) is not what you want here.

</codeblock>

What is the predicted probability of purchase for a customer with a median mortgage age?

<choice>
<opt text="About 18%" correct="true">

Correct. Most customers don't purchase: overall only about 21% did.

</opt>
<opt text="About 50%">

That would be the case if purchasing were a coin flip. Look at the printed value.

</opt>
<opt text="About 82%">

That is the probability of *not* purchasing.

</opt>
</choice>

</exercise>

<exercise id="3" title="Purchase behavior with multiple smooths">

Now fit a model with a smooth for every variable.

**Instructions**
- Fit `log_mod2`, a logistic GAM of `purchase` with a smooth of each of the seven variables in `X`, with automatic smoothing.
- Print its summary.

<codeblock id="08_03" refs="LogisticGAM s gridsearch summary">

Terms refer to columns of `X` by position, and terms are added together with `+`.

</codeblock>

Which variables do **not** have a significant effect (p > 0.05) on purchase probability?

<choice>
<opt text="n_acts and bal_crdt_ratio">

Both have small p-values and significance codes.

</opt>
<opt text="retail_crdt_ratio, avg_fin_balance and mortgage_age" correct="true">

Correct: terms s(3), s(4) and s(5) have p-values above 0.05 (mortgage age only just, at about 0.053). Once the other variables are known, these add little information.

</opt>
<opt text="All variables are significant">

Look for the terms without a significance code.

</opt>
</choice>

</exercise>

<exercise id="4" title="Visualizing logistic GAMs" type="slides">

<slides source="chapter8_04">
</slides>

</exercise>

<exercise id="5" title="Visualizing influences on purchase probability">

Let's plot the effects of the purchase model. By default, partial effects of a logistic GAM are on the **log-odds** scale. Transforming them with the logistic function `expit` (from `scipy.special`, like `plogis` in R) puts them on the probability scale, and `shift=True` centers them on the average prediction so the y axis is a real probability.

**Instructions**
- Plot all partial effects of `log_mod2` on the log-odds scale.
- Plot them again on the probability scale, centered on the average prediction.

<codeblock id="08_05" refs="plot_gam expit">

Read the signature of `plot_gam()`: one argument transforms the y axis, another adds the average linear predictor.

</codeblock>

On the probability scale, how does the number of credit accounts (`n_acts`) affect purchase probability?

<choice>
<opt text="More accounts, higher probability of purchase, leveling off for many accounts" correct="true">

Right. Purchase probability rises with the number of accounts; for very high numbers, the data are sparse and the confidence band widens.

</opt>
<opt text="More accounts, lower probability of purchase">

Look again: the curve rises from left to right.

</opt>
<opt text="No effect">

The `n_acts` term is the most significant in the model.

</opt>
</choice>

Look at the `avg_prem_balance` panel. What happens for customers with a very high average premium balance?

<choice>
<opt text="Their purchase probability is predicted very precisely">

The confidence band is widest there: few customers have such high balances.

</opt>
<opt text="Their predictions are uncertain because there are few such customers" correct="true">

Correct. The rug at the bottom of the plot shows few data points at high balances, and the confidence band widens accordingly.

</opt>
</choice>

</exercise>

<exercise id="6" title="Making predictions" type="slides">

<slides source="chapter8_06">
</slides>

</exercise>

<exercise id="7" title="Predicting purchase behavior and uncertainty">

The bank has data on seven new customers, in `new_credit_data`. Let's predict how likely each of them is to purchase, with a confidence interval.

**Instructions**
- Compute `prob`, the purchase probability of each new customer.
- Compute `ci`, a 95% confidence interval for each of those probabilities.

<codeblock id="08_07" refs="predict_proba confidence_intervals">

The interval method returns one row per customer and two columns. Check its `width` argument.

</codeblock>

Which new customer is the most likely to purchase?

<choice>
<opt text="Customer 0">

Customer 0 has a probability of about 0.26.

</opt>
<opt text="Customer 1" correct="true">

Correct: customer 1 has a predicted purchase probability of about 0.66, with a 95% interval from about 0.53 to 0.77. They are a good person to contact first.

</opt>
<opt text="Customer 2">

Customer 2 has one of the lowest probabilities, about 0.05.

</opt>
</choice>

</exercise>

<exercise id="8" title="Explaining individual behaviors">

Because GAMs are additive, we can explain any prediction: the log-odds of a customer is the sum of the contribution of each term. pyGAM's `partial_dependence()` gives the contribution of one term for given data, like `predict(type = "terms")` in R.

**Instructions**
- Compute `contrib`, a list with one value per term: the contribution of that term for customer 1 (`customer`), minus its average contribution over the training data `X`.
- Run the code to draw the contributions as a bar chart.

<codeblock id="08_08" refs="partial_dependence">

Terms are numbered 0 to 6. A list comprehension over the term index keeps it to one expression.

</codeblock>

Which variable pushes customer 1's purchase probability up the most, compared with an average customer?

<choice>
<opt text="n_acts" correct="true">

Correct. Customer 1 has 19 credit accounts, far above average, which strongly raises their log-odds of purchase.

</opt>
<opt text="cred_limit">

Its contribution is smaller than the largest bar.

</opt>
<opt text="mortgage_age">

Its contribution is small for this customer.

</opt>
</choice>

</exercise>

<exercise id="9" title="Doing more with GAMs" type="slides">

<slides source="chapter8_09">
</slides>

</exercise>
