---
type: slides
---

# Multivariate GAMs

Notes: So far, our models have had a single smooth. GAMs can do much more: they can include many smooth terms, and mix them with linear and categorical terms. In this lesson we build multivariate GAMs.

---

# The mpg data

```python
mpg = pd.read_csv("data/mpg.csv")
mpg[["city_mpg", "weight", "length", "price", "fuel", "drive"]].head()
```

```out
   city_mpg  weight  length  price fuel drive
0        21    2548   168.8  13495  gas   rwd
1        21    2548   168.8  16500  gas   rwd
2        19    2823   171.2  16500  gas   rwd
3        24    2337   176.6  13950  gas   fwd
4        18    2824   176.6  17450  gas   4wd
```

Notes: We'll use the mpg data, which describes the fuel efficiency of almost 200 cars along with their size, weight, price, engine type and more. Our response is city_mpg, the city fuel efficiency in miles per gallon.

---

# Adding smooth terms

```python
X = mpg[["weight", "length"]]
model = LinearGAM(s(0) + s(1)).gridsearch(X, mpg["city_mpg"])
```

![Two smooth terms](assets/images/twovars.png)

Notes: To add more variables, we add more terms. In pyGAM, terms refer to columns of X by position: s(0) is a smooth of the first column, weight, and s(1) a smooth of length. The model's prediction is the sum of the two smooths plus an intercept. That is the "additive" in Generalized Additive Model.

---

# Linear terms

```python
X = mpg[["weight", "length"]]
model = LinearGAM(s(0) + l(1)).gridsearch(X, mpg["city_mpg"])
```

![A smooth and a linear term](assets/images/mixed-linear.png)

Notes: Not every variable needs to be smooth. With the l() term we can include a variable as a simple linear effect, here length. A model with only linear terms is a linear regression. We can mix and match linear and smooth terms as we need.

---

# Categorical terms

```python
mpg["fuel_code"] = mpg["fuel"].astype("category").cat.codes
X = mpg[["weight", "fuel_code"]]
model = LinearGAM(s(0) + f(1)).gridsearch(X, mpg["city_mpg"])
```

![A smooth and a categorical term](assets/images/categorical.png)

Notes: Categorical variables are included with the factor term f(). pyGAM needs the categories to be integer codes, so we first convert the text column with astype("category").cat.codes. The model fits one value per category: here diesel cars are more efficient than gas cars of the same weight. This is like a separate intercept for each category.

---

# Category-level smooths

```python
dummies = pd.get_dummies(mpg["fuel"], dtype=float)   # columns: diesel, gas
X = pd.concat([mpg[["weight"]], dummies], axis=1)
model = LinearGAM(s(0, by=1) + s(0, by=2)).gridsearch(X, mpg["city_mpg"])
```

![One smooth per fuel type](assets/images/categorical-by.png)

Notes: We can also let a smooth take a different shape for each category. In mgcv this is the "by" argument with a factor. In pyGAM, the by argument multiplies a smooth by another column. If that column is a 0/1 indicator of one category, the smooth only applies to that category. With one indicator per category, we get one curve per category: here one for diesel and one for gas cars.
