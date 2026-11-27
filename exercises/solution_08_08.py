import numpy as np
import matplotlib.pyplot as plt

new_credit_data = pd.read_csv("data/new_credit_data.csv")
X_new = new_credit_data[cols]
customer = X_new.iloc[[1]]

# Contribution of each term for this customer, compared with the average customer
contrib = []
for i in range(7):
    this = log_mod2.partial_dependence(term=i, X=customer)[0]
    average = log_mod2.partial_dependence(term=i, X=X).mean()
    contrib.append(this - average)

plt.barh(cols, contrib, color=["#ec625D" if c > 0 else "#4876d6" for c in contrib])
plt.axvline(0, color="k", lw=1)
plt.xlabel("change in log-odds of purchase vs. average customer")
pd.Series(contrib, index=cols).round(2)
