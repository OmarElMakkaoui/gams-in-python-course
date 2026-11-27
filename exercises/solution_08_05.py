from scipy.special import expit
from gamtools import plot_gam
# log_mod2, X and y are already in your workspace

# Log-odds scale
plot_gam(log_mod2, X)

# Probability scale, centered on the average prediction
plot_gam(log_mod2, X, trans=expit, shift=True)
