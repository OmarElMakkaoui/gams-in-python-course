---
type: slides
---

# Doing more with GAMs

Notes: Congratulations on reaching the end of the course! Let's review what we've learned and see where to go next.

---

# What you've learned

- Fit flexible, non-linear models with smooth terms
- Control wiggliness with basis functions and smoothing
- Mix smooth, linear and categorical terms
- Interpret, visualize and check GAMs
- Model space and interactions with tensor products
- Classify and predict with logistic GAMs

Notes: You now know how to fit GAMs with smooth, linear and categorical terms, how to control their wiggliness, read their summaries, plot and check them, model spatial patterns and interactions, and fit and explain logistic GAMs.

---

# Other outcome types

```python
from pygam import PoissonGAM, GammaGAM, ExpectileGAM
PoissonGAM(s(0) + s(1)).gridsearch(X, counts)
```

Notes: pyGAM has more model classes: PoissonGAM for counts, GammaGAM for positive skewed data, and ExpectileGAM to model the tails of a distribution, such as the top 10 percent. The general GAM class lets you combine any distribution and link function.

---

# More features

- Shape constraints: `s(0, constraints="monotonic_inc")`
- Cyclic smooths: `s(0, basis="cp")` for seasons or angles
- Prediction intervals: `gam.prediction_intervals(X)`
- In R: mgcv, with REML, `ti()`, random effects and much more

Notes: pyGAM can also force a smooth to be monotonic or concave, fit cyclic smooths for seasons or angles, and compute prediction intervals for new observations. For the most complete GAM toolkit, R's mgcv package remains the reference, and Noam Ross's original course, GAMs in R, is a great next step.

---

# Resources

- [GAMs in R](https://noamross.github.io/gams-in-r-course/), the course this one is based on (Noam Ross)
- [pyGAM documentation](https://pygam.readthedocs.io/)
- Simon Wood, *Generalized Additive Models: An Introduction with R*
- [Hierarchical GAMs in ecology](https://doi.org/10.7717/peerj.6876), Pedersen, Miller, Simpson & Ross (2019)

Notes: Here are some resources to continue learning. Thanks for taking this course!
