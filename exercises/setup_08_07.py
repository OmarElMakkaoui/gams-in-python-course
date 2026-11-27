import pandas as pd
from pygam import LogisticGAM, s

csale = pd.read_csv("data/csale.csv")

cols = ["n_acts", "bal_crdt_ratio", "avg_prem_balance", "retail_crdt_ratio",
        "avg_fin_balance", "mortgage_age", "cred_limit"]
X = csale[cols]
y = csale["purchase"]

# Smoothing parameter chosen by gridsearch() in the previous exercise
log_mod2 = LogisticGAM(s(0) + s(1) + s(2) + s(3) + s(4) + s(5) + s(6), lam=63.0957).fit(X, y)
