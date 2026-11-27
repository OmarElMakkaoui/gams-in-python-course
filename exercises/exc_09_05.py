# mod, X, y and pollution are already in your workspace

g_wind = ___
g_temp = ___

pollution["adjusted"] = y - g_wind - g_temp
pollution.groupby("year")[["log_no2", "adjusted"]].mean()
