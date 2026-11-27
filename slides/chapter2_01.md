---
type: slides
---

# Basis Functions and Smoothing

Notes: Now that you have a sense of how GAMs can fit nonlinear data, let's learn more about how they work. GAMs are powerful because of their ability to take on many shapes, but this is also what makes them challenging. Their flexibility makes it easy to over-fit your data. Here we'll learn how smoothing helps us deal with this issue.

---

# Getting the right fit

![A GAM that fits the data well](assets/images/thin-gam-fit.png)

-  Close to the data (avoiding under-fitting)
-  Not fitting the noise (avoiding over-fitting)

Notes: In general, we want to balance two things when fitting a nonlinear model. We want a model that captures the relationship by being close to the data, but we also want to avoid fitting our model to noise, or over-fitting.

---

# Balancing Wiggliness

$$\text{Fit} = \text{Likelihood} - \lambda \times \text{Wiggliness}$$

Notes: How well the GAM captures patterns in the data is measured by the likelihood. Its complexity, or how much the curve changes shape, is measured by wiggliness. The key to a good fit is the trade-off between the two. This trade-off is expressed by this simple equation, with a smoothing parameter, lambda, controlling the balance. In pyGAM, lambda is the lam argument of each term.

---

# Choosing the Right Smoothing Parameter

![Three GAMs with different smoothing parameters](assets/images/diffsmooth.png)

Notes: Here are plots of three GAMs with different smoothing parameters. The one on the left smooths too much, creating an almost straight line through curved data. The one in the middle smooths too little, fitting noise rather than the trend. The one on the right is just right: its lambda balances over- and under-fitting.

---

# Smoothing Syntax

Setting a fixed smoothing parameter

```python
LinearGAM(s(0, lam=0.1)).fit(X, y)
```

Selecting the smoothing parameter automatically

```python
LinearGAM(s(0)).gridsearch(X, y)
```

Notes: We can fix the smoothing parameter to a value of our choosing via the lam argument of a term. Usually, though, we let the library select it. pyGAM's gridsearch method fits the model for a grid of lambda values and keeps the one with the best generalized cross-validation score, GCV. In R, the mgcv package offers REML, restricted maximum likelihood, which GAM experts recommend there. The idea is the same: let the data decide how smooth the curve should be.

---

# Number of basis functions

![GAMs with 5, 10 and 20 basis functions](assets/images/diffbasis.png)

Notes: In addition to the smoothing parameter, the other factor that affects how wiggly a GAM can be is the number of basis functions that make up a smooth. Here are GAMs with 5, 10 and 20 basis functions fit to the same data. A smooth with few basis functions is limited in its wiggliness, while one with many basis functions can capture finer patterns.

---

# Basis Function Syntax

Setting the number of basis functions

```python
LinearGAM(s(0, n_splines=5)).gridsearch(X, y)

LinearGAM(s(0, n_splines=30)).gridsearch(X, y)
```

Use the defaults (20 basis functions)

```python
LinearGAM(s(0)).gridsearch(X, y)
```

Notes: To set the number of basis functions in a smooth, we use the n_splines argument of the s() term. Setting this value too low prevents the model from being sufficiently wiggly. If it's high, automatic smoothing parameter selection will stop it from being too wiggly. We just don't want to set it very high, which can result in a model with more parameters than data, or one that is slow to fit. Later in the course we will learn how to test if the number of basis functions is adequate.
