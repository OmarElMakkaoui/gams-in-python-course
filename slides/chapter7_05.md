---
type: slides
---

# Interactions with different scales: Tensors

Notes: Our last kind of interaction is between variables measured on different scales. This is what tensor product smooths were designed for.

---

# Isotropic smooths vs tensors

![Isotropic and tensor smooths](assets/images/tensor-scales.png)

Notes: An isotropic smooth, like mgcv's s(x, y), uses a single smoothing parameter: it assumes a change of one unit in x is like a change of one unit in y. That works for spatial coordinates in meters. But for, say, space and elevation, or time and temperature, the units are not comparable. A tensor product smooth has one smoothing parameter per variable, so each can have its own wiggliness.

---

# Tensor syntax

```python
te(0, 1)                     # two variables
te(0, 1, n_splines=[10, 5])  # basis functions per variable
te(0, 1, 2, n_splines=5)     # three variables, 5 x 5 x 5 basis functions
```

Notes: In pyGAM, te() takes any number of columns. The number of basis functions can be set for each variable with a list, or for all at once. The total number of basis functions is the product, so three-way tensors grow very quickly.

---

# Main effects and interactions

```python
LinearGAM(te(0, 1) + s(2))                           # additive
LinearGAM(te(0, 1, 2, n_splines=5))                  # full interaction
LinearGAM(te(0, 1) + s(2) + te(0, 1, 2, n_splines=5))  # both
```

Notes: In mgcv, ti() terms separate the interaction from the main effects, so we can ask whether the interaction is needed. pyGAM does not have ti(), but we can compare models with and without interactions using AIC. If adding the interaction lowers the AIC, the effect of one variable really does change with the others.
