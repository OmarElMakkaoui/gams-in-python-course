# log_mod2 is ready; load the new customers with the same columns
new_credit_data = pd.read_csv("data/new_credit_data.csv")
X_new = new_credit_data[cols]

# Predicted probabilities
prob = log_mod2.predict_proba(X_new)

# 95% confidence intervals
ci = log_mod2.confidence_intervals(X_new, width=0.95)

pd.DataFrame({"prob": prob, "lower": ci[:, 0], "upper": ci[:, 1]}).round(3)
