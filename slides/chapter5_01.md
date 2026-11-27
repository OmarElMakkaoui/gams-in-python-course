---
type: slides
---

# Model checking with gam_check()

Notes: In this lesson we learn how to check that our models are well fitted. GAMs can fit complex patterns, but there are pitfalls we should look out for, so we check our models before trusting them.

---

# Has the model converged?

```python
mod = LinearGAM(s(0, n_splines=4) + s(1, n_splines=4)
                + s(2, n_splines=4) + s(3, n_splines=4)).gridsearch(X, y)
gam_check(mod, X, y)
```

```out
Model fitted by penalized iteratively re-weighted least squares (pyGAM).
Effective degrees of freedom: 12.68   Pseudo R-squared: 0.816
```

Notes: pyGAM fits models by an iterative algorithm. It warns you if the algorithm did not converge, which can happen when a model has too many parameters for the data. The course helper gam_check prints a short summary, then a table and four plots to help you spot problems.

---

# Basis checking

```out
       k'    edf  k-index  p-value
term
s(x0)   4   3.92     1.00    0.465
s(x1)   4   2.92     0.98    0.290
s(x2)   4   2.93     0.18    0.000
s(x3)   4   2.91     0.93    0.060
```

Notes: The table tests whether each smooth has enough basis functions to capture the pattern in the data. k' is the number of basis functions, and edf the effective degrees of freedom. The k-index compares the residuals of neighbouring points along each variable. If residuals still contain a pattern, neighbours look alike, the k-index falls below 1 and the p-value is small. Here the smooth of x2 has a k-index of 0.18 and a p-value of zero: it needs more basis functions. Like in mgcv, this test is approximate, and borderline values, like x3 here, deserve a look but not panic.

---

# Residual plots

![Four residual plots](assets/images/gamcheck.png)

Notes: gam_check also draws four plots. The Q-Q plot compares residuals to a normal distribution: points should lie close to the line. The histogram of residuals should look roughly bell-shaped. Residuals against the linear predictor should be an even cloud around zero. And the response against fitted values should follow a straight line. Here there are clear problems: the Q-Q plot bends away from the line, and the residuals show patterns.

---

# Fixing the problem

```python
mod2 = LinearGAM(s(0, n_splines=4) + s(1, n_splines=4)
                 + s(2, n_splines=12) + s(3, n_splines=4)).gridsearch(X, y)
gam_check(mod2, X, y)
```

![Residual plots after the fix](assets/images/gamcheck2.png)

Notes: After increasing the number of basis functions for x2, the residual plots look much better: the Q-Q plot follows the line, the histogram is bell-shaped, and the residual cloud is even.
