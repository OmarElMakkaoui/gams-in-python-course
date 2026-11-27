---
type: slides
---

# Two-dimensional smooths and spatial data

Notes: So far our smooths have had one variable each. Now we'll learn about smooths of two or more variables at once, which are particularly useful for spatial data.

---

# Interactions

$$y = s(x_1, x_2)$$

![A surface over two variables](assets/images/persp-demo.png)

Notes: The models we've seen so far are additive: the effect of each variable doesn't depend on the others. But sometimes the effect of one variable depends on the value of another: an interaction. A 2D smooth lets the response change in any smooth way across the combination of two variables, forming a surface.

---

# Tensor product smooths in pyGAM

```python
X = meuse[["x", "y"]]
mod2d = LinearGAM(te(0, 1)).gridsearch(X, meuse["cadmium"])
```

Notes: In pyGAM, smooths of several variables are written with te(), for tensor product. te(0, 1) is a smooth of columns 0 and 1 together. It is built by multiplying the basis functions of each variable, so with the default of 10 basis functions per variable we get 100 basis functions. In R, mgcv also offers isotropic smooths, s(x, y), which treat both variables on the same scale; tensors, which we'll study more in the next chapter, are a good choice in all cases.

---

# Mixing 2D and 1D terms

```python
X = meuse[["x", "y", "dist", "elev"]]
mod2da = LinearGAM(te(0, 1) + s(2) + s(3)).gridsearch(X, meuse["cadmium"])
```

Notes: Like any other term, 2D smooths can be added to 1D smooths, linear terms and categorical terms. Here we model cadmium as a spatial smooth plus smooths of the distance to the river and of elevation.

---

# The summary

```out
Feature Function     Lambda               Rank   EDoF   P > x      Sig. Code
==================== ==================== ====== ====== ========== =========
te(0, 1)             [15.8489 15.8489]    100    12.0   6.34e-05   ***
s(2)                 [15.8489]            20     1.1    5.55e-16   ***
s(3)                 [15.8489]            20     0.8    1.75e-06   ***
```

Notes: The summary looks just like before, except the 2D term has two smoothing parameters, one per variable, and many basis functions.
