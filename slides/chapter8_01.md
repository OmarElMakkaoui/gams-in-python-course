---
type: slides
---

# Types of model outcomes

Notes: So far we've modeled continuous outcomes like fuel efficiency and pollution. GAMs can model many other kinds of outcomes. In this chapter we'll model a binary, yes-or-no outcome.

---

# Binary outcomes

![Binary outcome data](assets/images/binary.png)

Notes: Binary outcomes take only two values, 0 or 1: did a customer buy, did a patient recover, is a species present. We usually want to model the probability that the outcome is 1, which must stay between 0 and 1.

---

# Log-odds and the logistic function

$$\\text{log-odds} = \\log\\frac{p}{1 - p} \\qquad p = \\frac{1}{1 + e^{-\\text{log-odds}}}$$

![The logistic function](assets/images/logistic.png)

Notes: To do this, a logistic model works on the log-odds scale, which can take any value. The sum of the model's terms gives the log-odds, and the logistic function converts log-odds back into a probability between 0 and 1. In Python, this function is scipy.special.expit, and its inverse, from probability to log-odds, is logit. A log-odds of 0 is a probability of 0.5.

---

# Logistic GAMs with pyGAM

```python
from pygam import LogisticGAM, s
log_mod = LogisticGAM(s(0) + s(1)).gridsearch(X, y)
log_mod.predict_proba(X)
```

Notes: In pyGAM, we fit logistic GAMs with the LogisticGAM class instead of LinearGAM. Everything else works the same: terms, gridsearch, summary. In R's mgcv, you would add family = binomial to the gam() call. predict_proba returns predicted probabilities, and predict returns a 0 or 1 classification.

---

# The summary

```out
LogisticGAM
=============================================== ==========================================================
Distribution:                      BinomialDist Effective DoF:                                     21.7993
Link Function:                        LogitLink Log Likelihood:                                  -749.5702
Number of Samples:                         1779 AIC:                                              1542.739
                                                UBRE:                                                2.877
```

Notes: The summary now shows a binomial distribution with a logit link. Instead of GCV, the smoothing parameter is chosen with UBRE, a related score used when the scale of the data is known. The term table is read exactly as before.
