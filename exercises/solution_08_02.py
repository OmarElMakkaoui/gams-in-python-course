import pandas as pd
from pygam import LogisticGAM, s

csale = pd.read_csv("data/csale.csv")
print(csale.head())
csale.info()

X = csale[["mortgage_age"]]
y = csale["purchase"]
log_mod = LogisticGAM(s(0)).gridsearch(X, y, progress=False)

typical = [[csale["mortgage_age"].median()]]
log_mod.predict_proba(typical)
