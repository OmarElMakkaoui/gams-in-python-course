---
type: slides
---

# Categorical-continuous interactions

Notes: We've seen interactions between continuous variables. Now let's look at interactions between a continuous and a categorical variable, and how to visualize them.

---

# Separate smooths per category

```python
dummies = pd.get_dummies(meuse["ffreq"].astype(str), prefix="ffreq", dtype=float)
X = pd.concat([meuse[["dist"]], dummies], axis=1)
mod_sep = LinearGAM(s(0, by=1) + s(0, by=2) + s(0, by=3)).gridsearch(X, meuse["copper"])
```

Notes: In chapter 3 we used the by argument with 0/1 indicator columns to fit a separate smooth for each category. Each smooth is estimated independently, with its own shape.

---

# Factor-smooth interactions

```python
X = meuse[["dist", "ffreq"]].assign(ffreq=lambda d: d["ffreq"] - 1)
mod_fs = LinearGAM(te(0, 1, dtype=["numerical", "categorical"])).gridsearch(X, meuse["copper"])
```

Notes: Another approach is a factor-smooth interaction: a tensor product of a smooth with a categorical variable. It produces one curve per category too, but the curves share their smoothing parameters. This is similar to mgcv's "fs" smooths. It is a good choice when there are many categories, or few observations in some of them.

---

# Plotting the curves

![Copper against distance for each flooding class](assets/images/ffreq-curves.png)

Notes: The clearest way to show a categorical-continuous interaction is to draw the predicted curve for each category on the same axes. Here, copper decreases with distance from the river for every flooding class, but starts much higher in frequently flooded areas.
