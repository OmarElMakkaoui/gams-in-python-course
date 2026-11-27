# mod, X, y and pollution are already in your workspace

g_wind = mod.partial_dependence(term=1, X=X)
g_wind = g_wind - g_wind.mean()
g_temp = mod.partial_dependence(term=2, X=X)
g_temp = g_temp - g_temp.mean()

pollution["adjusted"] = y - g_wind - g_temp
pollution.groupby("year")[["log_no2", "adjusted"]].mean()
