import pandas as pd
from pygam import LogisticGAM, s

csale = pd.read_csv("data/csale.csv")
print(csale.head())
csale.info()

X = csale[["mortgage_age"]]
y = csale["purchase"]
log_mod = ___

typical = ___
___
