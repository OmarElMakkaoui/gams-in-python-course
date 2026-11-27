from scipy.special import expit
from gamtools import plot_gam
# log_mod2, X and y are ready for you

# Plot on the log-odds scale
plot_gam(log_mod2, X)

# Plot on the probability scale, shifted to the average prediction
plot_gam(log_mod2, X, trans=expit, shift=True)
