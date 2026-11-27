import matplotlib.pyplot as plt
# log_mod2, X and cols are already in your workspace

new_credit_data = pd.read_csv("data/new_credit_data.csv")
X_new = new_credit_data[cols]
customer = X_new.iloc[[1]]

# One value per term: how far this customer's contribution is
# from the average contribution over the training data
contrib = [log_mod2.partial_dependence(term=i, X=customer)[0]
           - log_mod2.partial_dependence(term=i, X=X).mean()
           for i in range(7)]

plt.barh(cols, contrib, color=["#d9822b" if c > 0 else "#1d7a72" for c in contrib])
plt.axvline(0, color="k", lw=1)
plt.xlabel("change in log-odds of purchase vs. average customer")
pd.Series(contrib, index=cols).round(2)
