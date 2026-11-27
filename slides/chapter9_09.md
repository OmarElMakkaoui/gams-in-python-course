---
type: slides
---

# Limits, and going further

Notes: Normalization with a GAM is simple and transparent, but it is not magic. Let's finish with its limits, and some reading.

---

# Why a GAM, and not a random forest?

- a random forest has **no separate curve** for $z$: nothing to subtract
- the only option is averaging, called **partial dependence**: $n$ predictions per point
- with a GAM, the averaging reduces to one subtraction

Notes: A black-box model like a random forest or gradient boosting has no separate curve for the nuisance covariates, so their effect cannot be subtracted. The only option is the averaging you computed in exercise 6, known as partial dependence, which needs n predictions for every point. With a GAM, that averaging is exactly a subtraction, and you can plot the curve you removed. This is what makes GAMs so convenient for normalization.

---

# Limit 1: correlated covariates

![Temperature follows the day of the year](assets/images/correlated-covariates.png)

Notes: If a nuisance covariate is strongly correlated with a covariate of interest, the model cannot really tell their effects apart. Here, temperature is almost a function of the day of the year. A very flexible time trend could absorb part of the temperature effect, or the other way around, and the adjustment could remove part of the signal we want to keep. This is concurvity, from chapter 5, and the reason we kept the trend stiff.

---

# Limit 2 and 3

- **Interactions**: if effects do not add up, the adjusted curve depends on the reference
- **No causal claim**: adjusting for the weather does not tell you *why* pollution fell

Notes: Second, interactions, as you saw in the last exercise. Third, adjusting is not causal inference. Imagine the city created a low-emission zone at the start of the second year, and the adjusted pollution drops that year. Removing the weather does not prove the zone caused the drop. If more people also worked from home that year, a factor that is not in the data, traffic would fall for a reason the model cannot see.

---

# In practice: weather normalization

- response: log of the daily concentration of a pollutant
- covariate of interest: time
- nuisance covariates: temperature, wind speed, wind direction

Notes: This is exactly how air-quality studies check whether emissions really went down: the adjusted series shows how concentrations would have evolved under average weather. Carslaw and colleagues, in 2007, used GAMs this way for traffic emissions in London.

---

# Reading guide

- **Getting started**: Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* (2009), chapters 5 and 9
- **GAMs in practice**: Wood, *Generalized Additive Models: An Introduction with R* (2017)
- **History**: Hastie & Tibshirani, *Generalized Additive Models* (1990)
- **Normalization of real data**: Carslaw, Beevers & Tate, *Atmospheric Environment* (2007)
- **Partial dependence**: Friedman, *Annals of Statistics* (2001)

Notes: To go further: chapter 9 of The Elements of Statistical Learning gives a short introduction to additive models, and chapter 5 covers splines. Simon Wood's book is the main reference for everything in this course. Hastie and Tibshirani's 1990 book introduced GAMs. Carslaw and colleagues apply them to air pollution, and Friedman's 2001 paper introduces partial dependence. Thank you for following this course!
