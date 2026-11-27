---
type: slides
---

# Adjusted predictions

Notes: We have a model with one curve for time and one for each weather variable. Now let's remove the weather.

---

# Definition

Prediction without noise:

$$\mu(x, z) = \alpha + \sum_j f_j(x_j) + \sum_k g_k(z_k)$$

**Adjusted prediction**: drop the nuisance curves

$$\mu_{\text{adj}}(x) = \alpha + \sum_j f_j(x_j)$$

**Adjusted observations**: $y_i^{\text{adj}} = y_i - \sum_k g_k(z_{ik})$

Notes: The adjusted prediction is the prediction without the nuisance curves: it only shows the trend. The adjusted observations are the data minus the estimated nuisance effects: they show what each day would have looked like under average weather. In practice we use the estimated curves.

---

# What it looks like

![Observed data, weather effect, and adjusted data with the adjusted prediction](assets/images/pollution-adjusted.png)

Notes: At the top, the observed series. In the middle, the estimated effect of the weather on each day: mostly negative in the windier second year. At the bottom, the adjusted observations and the adjusted prediction. The drop between the years is still there, but smaller: part of the raw drop was the wind.

---

# Removing and averaging give the same result

$$\frac{1}{n}\sum_{i=1}^n \mu(x, z_i) = \mu_{\text{adj}}(x)$$

- left: predict under the weather of **every** observed day, then average
- right: a simple subtraction

Notes: There is a more general way to adjust, which works with any model: at each value of x, predict under the nuisance conditions of every observation, and average. With a GAM, this gives exactly the adjusted prediction. The proof is one line: when we average over i, alpha and the f terms do not change, and each nuisance curve averages to zero because it is centered.

---

# The reference only shifts the curve

Fix the weather at a reference $z^*$ or $z^{**}$:

$$\mu(x, z^*) - \mu(x, z^{**}) = \sum_k \big[g_k(z^*_k) - g_k(z^{**}_k)\big]$$

does **not** depend on $x$.

Notes: Sometimes we prefer to report pollution under fixed reference conditions, say 3 meters per second of wind and 15 degrees. Does the choice matter? In an additive model, the difference between two references does not depend on x: alpha and the f terms cancel. Changing the reference moves all predictions by the same amount, and the trend keeps its shape.

---

# Unless effects interact

![Predictions at two references: additive model and model with a time-wind interaction](assets/images/reference-shift.png)

Notes: If the model contains an interaction between x and z, the difference contains h of x and z star minus h of x and z double star, which depends on x. The shape of the adjusted curve then depends on the reference you choose, and the averaging result no longer holds. On the left, an additive model: parallel curves. On the right, a model with a tensor smooth of time and wind: the curves are no longer parallel. You will compute both.
