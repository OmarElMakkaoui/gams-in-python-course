import pandas as pd

mcycle = pd.read_csv("data/mcycle.csv")
print(mcycle.head())
print(mcycle.shape)

t_min = mcycle.loc[mcycle["accel"].idxmin(), "times"]
t_min
