import pandas as pd
import matplotlib.pyplot as plt

pollution = pd.read_csv("data/pollution.csv")
print(pollution.head())

yearly = pollution.groupby("year")[["log_no2", "wind", "temp"]].mean()
print(yearly)

plt.scatter(pollution["t"], pollution["log_no2"], c=pollution["wind"], cmap="viridis", s=8)
plt.colorbar(label="wind speed (m/s)")
plt.xlabel("time (years)"); plt.ylabel("log NO2")
