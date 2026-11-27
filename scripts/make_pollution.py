"""Simulate static/assets/data/pollution.csv, the example of chapter 9.

Two years of daily NO2 concentrations in a city. The true trend is a slow
decline; the second year is windier, so raw concentrations drop more than
emissions do. Usage: python scripts/make_pollution.py
"""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
n = 730
date = pd.date_range("2024-01-01", periods=n, freq="D")
t = np.arange(n) / 365.0
year2 = t >= 1
# wind: gamma, mean about 3.5 m/s the first year, 5.5 m/s the second
wind = rng.gamma(4.0, np.where(year2, 5.5, 3.5) / 4.0)
doy = date.dayofyear.to_numpy()
temp = 12 - 8 * np.cos(2 * np.pi * (doy - 15) / 365) + rng.normal(0, 3, n)

trend = 3.6 - 0.15 * t + 0.06 * np.sin(np.pi * t)    # covariate of interest
g_wind = 1.1 * np.exp(-wind / 2.5)                     # strong dilution at low wind
g_temp = 0.003 * (temp - 14) ** 2                      # cold and hot days
log_no2 = trend + g_wind + g_temp + rng.normal(0, 0.15, n)

df = pd.DataFrame({"date": date.strftime("%Y-%m-%d"), "year": date.year, "t": t.round(4), "wind": wind.round(2),
                   "temp": temp.round(1), "log_no2": log_no2.round(3)})
out = Path(__file__).resolve().parent.parent / "static" / "assets" / "data" / "pollution.csv"
df.to_csv(out, index=False)
print(df.groupby("year").mean(numeric_only=True))
