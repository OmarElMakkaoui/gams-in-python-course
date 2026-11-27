# log_mod2 and cols are already in your workspace
new_credit_data = pd.read_csv("data/new_credit_data.csv")
X_new = new_credit_data[cols]

prob = ___
ci = ___

pd.DataFrame({"prob": prob, "lower": ci[:, 0], "upper": ci[:, 1]}).round(3)
