# mod, X and y are already in your workspace
grid = np.linspace(0, 2, 50)
Xa = X.to_numpy()

# Averaging: at each time point, predict under the weather of every observed
# day, then average those predictions
avg = ___

# Subtraction: intercept + trend curve + average contribution of each nuisance curve
G = np.column_stack([grid, np.zeros(50), np.zeros(50)])
sub = ___

np.allclose(avg, sub)
