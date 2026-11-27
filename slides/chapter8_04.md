---
type: slides
---

# Visualizing logistic GAMs

Notes: Plotting logistic GAMs requires a little more care, because of the log-odds scale.

---

# Log-odds scale

```python
plot_gam(log_mod2, X)
```

![Partial effects on the log-odds scale](assets/images/logodds.png)

Notes: By default, partial effects of a logistic GAM are on the log-odds scale. Positive values increase the probability of the outcome, negative values decrease it. These plots show the direction and shape of each effect, but log-odds are hard to interpret.

---

# Probability scale

```python
from scipy.special import expit
plot_gam(log_mod2, X, trans=expit)
```

Notes: The trans argument transforms the y values, so with the expit function we get probabilities. But each partial effect is centered on zero, which becomes a probability of 0.5, so the y axis doesn't mean much yet.

---

# Shifting to the average prediction

```python
plot_gam(log_mod2, X, trans=expit, shift=True)
```

![Partial effects on the probability scale](assets/images/prob-shift.png)

Notes: With shift=True, each effect is added to the average log-odds of the model before transforming. Now the y axis shows the probability of purchase as each variable changes, with the other variables at their average effect. Confidence bands are transformed too, so they are no longer symmetric.
