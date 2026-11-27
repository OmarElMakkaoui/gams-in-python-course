# gam_mod is already fitted: LinearGAM(s(0)).fit(X, y)

# Print the model coefficients
print(gam_mod.coef_)

# How many coefficients are there?
print("Number of coefficients:", len(gam_mod.coef_))

# Which terms does the model contain?
gam_mod.terms
