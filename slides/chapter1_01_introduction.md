---
type: slides
---

# Introduction to Generalized Additive Models

Adapted from Noam Ross's GAMs in R course

Notes: Welcome! This course teaches you how to use Generalized Additive Models, or GAMs, in Python. GAMs are versatile models for analyzing and understanding complex, multifaceted, non-linear relationships. The course follows the structure of Noam Ross's free course "GAMs in R", rewritten so that every example runs in Python, right here in your browser.

---

# Trade-offs in Model Building

![Slider from interpretable to flexible models](assets/images/tradeoff-slider.png)

Notes: Whenever we build statistical models, we face a trade-off between flexibility and interpretability. GAMs offer a middle ground between simple models, such as those we fit with linear regression, and more complex machine learning models like neural networks.

Linear models are easy to interpret and to use for inference: it is easy to understand the meaning of their parameters. However, we often need to model more complex phenomena than can be represented by linear relationships.

Machine learning models, like boosted regression trees or neural networks, can be very good at making predictions of complex relationships. But they tend to need lots of data, are difficult to interpret, and we can rarely make inferences from them.

GAMs can be fit to complex, nonlinear relationships and make good predictions, but we are still able to do inferential statistics and to understand and explain the structure of our models.

---

# Non-linear Relationships

![Scatter plot of a non-linear relationship](assets/images/nonlinear-scatter.png)

Notes: GAMs let us flexibly model non-linear relationships. Here is a scatter plot of two variables, x and y. There is clearly some relationship between them, but it is not linear.

---

# Non-linear Relationships (2)

```python
from pygam import LinearGAM, l
linear_mod = LinearGAM(l(0)).fit(X, y)
```

![Linear fit to non-linear data](assets/images/nonlinear-scatter-lm.png)

Notes: If we fit a linear model to the data, it won't do a very good job. In pyGAM, the term l(0) means "a linear effect of column 0 of X", so this is an ordinary linear regression. The straight line misses key aspects of the relationship.

---

# Non-linear Relationships (3)

```python
from pygam import LinearGAM, s
gam_mod = LinearGAM(s(0)).fit(X, y)
```

![GAM fit to non-linear data](assets/images/nonlinear-scatter-gam.png)

Notes: With a GAM, we fit the data with smooths, or splines: functions that can take on a wide variety of shapes. We fit a GAM with the LinearGAM class from the pyGAM library. Here we wrap the column of x in s(), the smooth term, to say that we want this relationship to be flexible. Because splines are so flexible, a GAM can capture this relationship, and many other nonlinear relationships too.

---

# Basis Functions

![Basis functions before and after fitting](assets/images/basis-functions.png)

Notes: The flexible smooths in GAMs are constructed from many smaller functions, called basis functions. Each smooth is the sum of a number of basis functions, and each basis function is multiplied by a coefficient, which is a parameter of the model. On the left are the basis functions with all coefficients equal. On the right are the same basis functions after fitting, where each coefficient has been fit to the data. You can see how they add up to the overall smooth shape. So a single nonlinear relationship has several parameters, plus an intercept. This is more complex than a linear model, where each variable has a single coefficient.

---

# Basis Functions (2)

```python
gam_mod = LinearGAM(s(0)).fit(X, y)
gam_mod.coef_
```

```out
array([ 1.3061,  1.8216,  2.3344, ..., -1.8411, -1.2766,  4.0035])
```

Notes: Once a GAM is fitted, its coefficients are stored in the coef_ attribute, just like the coefficients of models in scikit-learn. There is one coefficient per basis function, plus the intercept at the end. Even a simple one-smooth model has many coefficients: by default pyGAM uses 20 basis functions per smooth.
