import pandas as pd
from pygam import LogisticGAM, s

csale = pd.read_csv("data/csale.csv")

# Examine the data
print(csale.head())
csale.info()

# Fit a logistic model of purchase as a smooth of mortgage_age
X = csale[["mortgage_age"]]
y = csale["purchase"]
log_mod = LogisticGAM(s(0)).gridsearch(X, y, progress=False)

# Probability of purchase at the median mortgage age
typical = [[csale["mortgage_age"].median()]]
log_mod.predict_proba(typical)
