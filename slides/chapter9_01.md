---
type: slides
---

# Normalization: removing unwanted effects

Notes: Welcome to the last chapter. So far we have used GAMs to describe and predict. Here we use their additive structure for something else: removing the effect of factors we are not interested in, to see the trend we care about. This is often called normalization.

---

# The problem

![Two years of daily NO2 in a city. The second year is windier.](assets/images/pollution-raw.png)

Notes: Here are two years of daily nitrogen dioxide concentrations in a city, on the log scale. The second year is clearly lower. Did emissions fall? Perhaps, but the second year was also windier, and wind disperses pollution. The raw data mix the two. We want to know how pollution would have evolved under average weather.

---

# Two kinds of covariates

- a **response** $y_i$: log NO2 on day $i$
- **covariates of interest** $x_i$: the effect we want to study (time)
- **nuisance covariates** $z_i$: the effect we want to remove (wind, temperature)

How can a model learn non-linear relationships **while adjusting its predictions** for unwanted sources of variability?

Notes: We split the covariates into two groups. Covariates of interest, whose effect we want to study, here time. And nuisance covariates, whose effect we want to remove, here wind speed and temperature. The same idea applies to electricity consumption and outside temperature, or sales and the weather. The central question of this chapter is how a model can learn non-linear relationships while adjusting its predictions for unwanted sources of variability.

---

# The model

$$y_i = \alpha + f_1(x_{i1}) + \dots + f_p(x_{ip}) + g_1(z_{i1}) + \dots + g_q(z_{iq}) + \varepsilon_i$$

- each $f_j$ and $g_k$ is a smooth curve, learned with splines
- each curve is **zero on average** over the data
- the effects **add up**

Notes: This is the GAM you already know, with the terms split into two groups. Each curve is learned with a spline basis and a wiggliness penalty, and the smoothing parameters are chosen by cross-validation, here GCV. Two details matter for what follows. First, each curve is centered: it averages to zero over the data, otherwise a constant could move between alpha and the curves. Second, the model assumes that the effects add up: the effect of the weather does not depend on the date. We will come back to both.

---

# With pyGAM

```python
X = pollution[["t", "wind", "temp"]]
mod = LinearGAM(s(0, n_splines=8) + s(1) + s(2))
```

Notes: In pyGAM, nothing special is needed: one smooth per covariate. Keep the trend smooth fairly stiff, with few basis functions. With too many, it can follow the seasons, which belong to temperature, and the two effects get mixed. Let's fit it.
