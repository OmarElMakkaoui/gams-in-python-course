import numpy as np
import pandas as pd
from pygam import LinearGAM, s, te

pollution = pd.read_csv("data/pollution.csv")
X = pollution[["t", "wind", "temp"]]
y = pollution["log_no2"]

# Smoothing parameter chosen by gridsearch() in exercise 3
mod = LinearGAM(s(0, n_splines=8) + s(1) + s(2), lam=15.8489).fit(X, y)

grid = np.linspace(0, 2, 50)

def at_reference(model, wind, temp):
    """Predictions along grid, with the weather fixed at (wind, temp)."""
    return model.predict(np.column_stack([grid, np.full(50, wind), np.full(50, temp)]))
