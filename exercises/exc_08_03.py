import pandas as pd
from pygam import LogisticGAM, s

csale = pd.read_csv("data/csale.csv")
cols = ["n_acts", "bal_crdt_ratio", "avg_prem_balance", "retail_crdt_ratio",
        "avg_fin_balance", "mortgage_age", "cred_limit"]
X = csale[cols]
y = csale["purchase"]

log_mod2 = ___
___
