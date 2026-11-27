---
type: slides
---

# Interpreting GAM outputs

Notes: Now that you've learned to fit GAMs, you need to be able to interpret them. In this lesson, we'll learn how to read the output of a GAM model summary.

---

# GAM Summaries

```python
X = mpg[["weight", "length", "price"]]
mod_city = LinearGAM(s(0) + s(1) + s(2)).gridsearch(X, mpg["city_mpg"])
mod_city.summary()
```

Notes: Here we fit a model of city fuel efficiency with smooths of weight, length and price. Calling the summary() method on the fitted model prints a table of statistics, which we'll go through piece by piece.

---

# Overall fit

```out
LinearGAM
=============================================== ===========================
Distribution:                        NormalDist Effective DoF:      10.1949
Link Function:                     IdentityLink Log Likelihood:   -509.9515
Number of Samples:                          195 AIC:              1042.2928
                                                GCV:                12.7178
                                                Pseudo R-Squared:     0.732
```

Notes: The top of the summary describes the model. The distribution and link function tell us the type of model: a normal distribution with an identity link is a regular regression for continuous data. We have 195 observations. On the right we see the total effective degrees of freedom of the model, the AIC, the GCV score used to pick the smoothing parameter, and the pseudo R-squared: the proportion of variation explained by the model, here 73 percent.

---

# Smooth terms

```out
Feature Function   Lambda      Rank   EDoF   P > x      Sig. Code
================== =========== ====== ====== ========== =========
s(0)               [63.0957]   20     5.6    9.22e-09   ***
s(1)               [63.0957]   20     3.0    3.31e-01
s(2)               [63.0957]   20     1.5    2.76e-04   ***
intercept                      1      0.0    1.11e-16   ***
```

Notes: The bottom table has one row per term. Lambda is the smoothing parameter, and Rank the number of basis functions. EDoF, the effective degrees of freedom, measures the complexity of each smooth. The last two columns give an approximate test of whether each term has a significant effect.

---

# Effective degrees of freedom

![Smooths with low and high EDoF](assets/images/edf.png)

Notes: The effective degrees of freedom of a smooth tell us how wiggly it is. In pyGAM, a smooth with about 2 effective degrees of freedom is close to a straight line, because the constant and the slope are not penalized. Higher values mean more wiggly curves. Here the weight term has more EDoF than price, and is clearly more curved.

---

# Significance of smooth terms

```out
s(1)               [63.0957]   20     3.0    3.31e-01
```

![A non-significant smooth](assets/images/signif.png)

Notes: The p-value tests whether a term has any effect. A useful way to think about significance is: could a horizontal line fit inside the confidence band of the smooth? If it can, the term is not significant, as for length here. A word of warning: the pyGAM authors note that these p-values are too small when smoothing parameters are estimated, so use them as a rough guide and look at the plots too.

---

# Significance and linearity

![A significant, nearly linear smooth](assets/images/signif2.png)

Notes: Finally, significance and linearity are different. A term can be very significant and nearly linear, or wiggly and not significant. Here, price has few effective degrees of freedom, so it's almost a straight line, but its confidence band clearly excludes a horizontal line: it is significant.
