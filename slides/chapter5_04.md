---
type: slides
---

# Checking concurvity

Notes: Another problem with GAMs is concurvity. Let's learn what it is and how to check for it.

---

# Collinearity and concurvity

![Collinear and concurve variables](assets/images/collinear.png)

Notes: You may know collinearity from linear models: when two predictors are strongly correlated, as on the left, it is hard for the model to tell their effects apart. Their estimates become unstable, with large confidence intervals. In GAMs, a variable can also be a non-linear function of another, like the curve on the right. Even if they are not correlated in the linear sense, a smooth of one can mimic a smooth of the other. This is concurvity.

---

# Concurvity in the car data

![Weight against length of cars](assets/images/concurv-demo.png)

Notes: Concurvity is common in real data. In the car data, weight closely follows a smooth function of length. When both are in a model as smooths, the model has trouble deciding which one is responsible for an effect. This can produce wild, poorly estimated smooths with huge confidence intervals.

---

# Measuring concurvity

```python
concurvity(mod, X, full=True)
```

```out
s(length)    0.911
s(width)     0.886
s(height)    0.690
s(weight)    0.930
Name: concurvity, dtype: float64
```

Notes: The course helper concurvity, a simplified version of mgcv's, measures for each smooth how well it can be reproduced by the basis functions of all the other smooths, from 0 to 1. With full=True you get one value per term. Values above about 0.8 deserve attention: the term is largely redundant with the others.

---

# Pairwise concurvity

```python
concurvity(mod, X, full=False)
```

```out
           s(length)  s(width)  s(height)  s(weight)
s(length)      1.000     0.662      0.402      0.696
s(width)       0.718     1.000      0.430      0.690
s(height)      0.410     0.446      1.000      0.317
s(weight)      0.836     0.793      0.471      1.000
```

Notes: With full=False you get a matrix comparing each pair of terms: row a, column b tells how much of term a can be explained by term b. This tells you which variables are tangled together. Here, weight is strongly explained by length and width. When concurvity is high, consider dropping or combining variables, and interpret the individual smooths with care.
