# mod, X and y are already in your workspace
grid = np.linspace(0, 2, 50)
Xa = X.to_numpy()

# Averaging: at each time point, predict under the weather of every observed
# day, then average those predictions
avg = np.array([mod.predict(np.column_stack([np.full(len(Xa), t), Xa[:, 1], Xa[:, 2]])).mean()
                for t in grid])

# Subtraction: intercept + trend curve + average contribution of each nuisance curve
G = np.column_stack([grid, np.zeros(50), np.zeros(50)])
sub = (mod.coef_[-1] + mod.partial_dependence(term=0, X=G)
       + mod.partial_dependence(term=1, X=X).mean()
       + mod.partial_dependence(term=2, X=X).mean())

np.allclose(avg, sub)
