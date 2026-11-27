# Load pandas with its usual alias
import pandas as pd

# Read the data
mcycle = pd.read_csv("data/mcycle.csv")

# Look at the first rows and the shape (rows, columns)
print(mcycle.head())
mcycle.shape
