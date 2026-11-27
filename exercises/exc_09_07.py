# mod and X are already in your workspace
grid = np.linspace(0, 2, 50)

def at_reference(model, wind, temp):
    """Predictions along grid, with the weather fixed at (wind, temp)."""
    return ___

diff = at_reference(mod, 3, 15) - at_reference(mod, 6, 5)
print(diff.min(), diff.max())
