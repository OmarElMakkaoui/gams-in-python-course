# gam_mod = LinearGAM(s(0)).fit(X, y) is already in your workspace
n_coef = len(gam_mod.coef_)
n_basis = gam_mod.terms[0].n_coefs
print(n_coef, n_basis)
