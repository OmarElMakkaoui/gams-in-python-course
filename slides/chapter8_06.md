---
type: slides
---

# Making predictions

Notes: Once we have a model, we often want to use it to make predictions for new data. Let's see how to do this with GAMs, and how to explain individual predictions.

---

# Predictions

```python
log_mod2.predict_proba(X_new)       # probabilities
log_mod2.predict(X_new)             # 0/1 classification
```

```out
array([0.2609, 0.6606, 0.0538, 0.0538, 0.0929, 0.2134, 0.2021])
```

Notes: Like scikit-learn models, pyGAM models have a predict method. For a logistic GAM, predict_proba gives the probability of the outcome and predict gives a classification, 1 when the probability is above 0.5. New data must have the same columns, in the same order, as the data used for fitting.

---

# Uncertainty

```python
log_mod2.confidence_intervals(X_new, width=0.95)
```

```out
array([[0.189 , 0.3483],
       [0.5342, 0.7676],
       [0.0405, 0.0712],
       ...
```

Notes: confidence_intervals returns the lower and upper bounds of a confidence interval for each prediction, here 95 percent. For a logistic model, the interval is computed on the log-odds scale and converted to probabilities, so it stays between 0 and 1.

---

# Explaining predictions

```python
customer = X_new.iloc[[1]]
[log_mod2.partial_dependence(term=i, X=customer) for i in range(7)]
```

Notes: Because a GAM is a sum of terms, we can explain any prediction: the log-odds is the intercept plus each term's contribution. partial_dependence evaluated at one customer gives the contribution of one term. In R, this is predict with type equal to "terms". Comparing each contribution with its average over all customers tells us which variables make this customer unusual.
