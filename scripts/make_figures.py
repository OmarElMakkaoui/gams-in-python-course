"""Generate the figures used in the slides (static/assets/images/*.png).

Usage: python scripts/make_figures.py
Figures copied from Noam Ross's course (CC BY 4.0): tradeoff-slider.png.
"""
import os, sys, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pygam import LinearGAM, LogisticGAM, s, l, f, te

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "static" / "assets"
OUT = ASSETS / "images"
sys.path.insert(0, str(ASSETS))
os.chdir(ASSETS)
import gamtools
warnings.filterwarnings("ignore")
THEME = "#ec625D"
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False, "font.size": 11})
FIGS = {}

def fig(fn):
    FIGS[fn.__name__] = fn
    return fn

def save(name):
    plt.savefig(OUT / (name + ".png"), bbox_inches="tight", dpi=110)
    plt.close("all")

rng = np.random.default_rng(3)
xs = np.sort(rng.uniform(0, 1, 120))
ys = np.sin(2 * np.pi * xs) * 2 + xs * 3 + rng.normal(0, 0.5, 120)
XS = xs[:, None]

@fig
def nonlinear():
    for name, model in [("nonlinear-scatter", None), ("nonlinear-scatter-lm", LinearGAM(l(0))),
                        ("nonlinear-scatter-gam", LinearGAM(s(0)))]:
        plt.figure(figsize=(6, 3.6))
        plt.scatter(xs, ys, facecolors="none", edgecolors="k", s=18)
        if model is not None:
            model.gridsearch(XS, ys, progress=False)
            plt.plot(xs, model.predict(XS), color=THEME, lw=2.5)
        plt.xlabel("x"); plt.ylabel("y")
        save(name)

@fig
def basis_functions():
    g = LinearGAM(s(0, n_splines=8)).gridsearch(XS, ys, progress=False)
    XX = g.generate_X_grid(term=0)
    B = g._modelmat(XX).toarray()[:, :-1]
    fig_, ax = plt.subplots(1, 2, figsize=(10, 3.6), sharey=False)
    for j in range(B.shape[1]):
        ax[0].plot(XX[:, 0], B[:, j], lw=1.5)
        ax[1].plot(XX[:, 0], B[:, j] * g.coef_[j], lw=1.5)
    ax[1].plot(XX[:, 0], g.predict(XX) - g.coef_[-1], color="k", lw=3)
    ax[0].set_title("Basis functions (equal weights)"); ax[1].set_title("Weighted by fitted coefficients, and their sum")
    save("basis-functions")

mc = pd.read_csv("data/mcycle.csv")
MX, MY = mc[["times"]].to_numpy(), mc["accel"].to_numpy()

def _mc_panel(ax, model, title):
    XX = model.generate_X_grid(term=0)
    ax.scatter(MX[:, 0], MY, facecolors="none", edgecolors="#777", s=14)
    ax.plot(XX[:, 0], model.predict(XX), color=THEME, lw=2.5)
    ax.set_title(title); ax.set_xlabel("times")

@fig
def thin_fit():
    g = LinearGAM(s(0)).gridsearch(MX, MY, progress=False)
    fig_, ax = plt.subplots(figsize=(6, 3.6)); _mc_panel(ax, g, ""); ax.set_ylabel("accel")
    save("thin-gam-fit")

@fig
def diffsmooth():
    fig_, ax = plt.subplots(1, 3, figsize=(12, 3.4), sharey=True)
    for a, lam, t in zip(ax, [1e4, 1e-4, None], ["lam = 10000: too smooth", "lam = 0.0001: too wiggly", "lam chosen by gridsearch"]):
        g = LinearGAM(s(0, n_splines=30)).gridsearch(MX, MY, progress=False) if lam is None else LinearGAM(s(0, n_splines=30, lam=lam)).fit(MX, MY)
        _mc_panel(a, g, t)
    save("diffsmooth")

@fig
def diffbasis():
    fig_, ax = plt.subplots(1, 3, figsize=(12, 3.4), sharey=True)
    for a, k in zip(ax, [5, 10, 20]):
        _mc_panel(a, LinearGAM(s(0, n_splines=k)).gridsearch(MX, MY, progress=False), "n_splines = %d" % k)
    save("diffbasis")

mpg = pd.read_csv("data/mpg.csv")
mpg["fuel_code"] = mpg["fuel"].astype("category").cat.codes

@fig
def multivariate():
    X = mpg[["weight", "length"]]
    gamtools.plot_gam(LinearGAM(s(0) + s(1)).gridsearch(X.to_numpy(), mpg.city_mpg.to_numpy(), progress=False), X,
                      mpg.city_mpg, residuals=True, figsize=(9, 3.4))
    save("twovars")
    gamtools.plot_gam(LinearGAM(s(0) + l(1)).gridsearch(X.to_numpy(), mpg.city_mpg.to_numpy(), progress=False), X,
                      mpg.city_mpg, residuals=True, figsize=(9, 3.4))
    save("mixed-linear")
    X = mpg[["weight", "fuel_code"]]
    fig_ = gamtools.plot_gam(LinearGAM(s(0) + f(1)).gridsearch(X.to_numpy(), mpg.city_mpg.to_numpy(), progress=False), X, figsize=(9, 3.4))
    fig_.axes[1].set_xticklabels(["diesel", "gas"]); fig_.axes[1].set_xlim(-0.5, 1.5)
    save("categorical")
    d = pd.get_dummies(mpg["fuel"], dtype=float)
    X = pd.concat([mpg[["weight"]], d], axis=1).to_numpy()
    g = LinearGAM(s(0, by=1) + s(0, by=2)).gridsearch(X, mpg.city_mpg.to_numpy(), progress=False)
    plt.figure(figsize=(6.5, 3.8))
    w = np.linspace(mpg.weight.min(), mpg.weight.max(), 100)
    for j, name in enumerate(d.columns, start=1):
        grid = np.zeros((100, 3)); grid[:, 0] = w; grid[:, j] = 1
        line, = plt.plot(w, g.predict(grid), lw=2.5, label=name)
        m = mpg.fuel == name
        plt.scatter(mpg.weight[m], mpg.city_mpg[m], s=10, color=line.get_color(), alpha=.6)
    plt.legend(title="fuel"); plt.xlabel("weight"); plt.ylabel("city_mpg")
    save("categorical-by")

@fig
def interpret():
    X = mpg[["weight", "length", "price"]]
    g = LinearGAM(s(0) + s(1) + s(2)).gridsearch(X.to_numpy(), mpg.city_mpg.to_numpy(), progress=False)
    gamtools.plot_gam(g, X, terms=[0, 2], figsize=(9, 3.4)); save("edf")
    gamtools.plot_gam(g, X, terms=[1], figsize=(5, 3.4)); plt.gca().axhline(0, color="#1f77b4", ls=":"); save("signif")
    gamtools.plot_gam(g, X, terms=[2], figsize=(5, 3.4)); plt.gca().axhline(0, color="#1f77b4", ls=":"); save("signif2")
    gamtools.plot_gam(g, X, figsize=(12, 3.4)); save("partial-effects")
    gamtools.plot_gam(g, X, mpg.city_mpg, terms=[0], residuals=True, figsize=(5.5, 3.6)); save("showing-data")
    fig_, ax = plt.subplots(1, 2, figsize=(10, 3.4))
    for a, sh in zip(ax, [True, False]):
        f2 = gamtools.plot_gam(g, X, terms=[0], shade=sh, figsize=(5, 3.4))
        f2.savefig(OUT / "_tmp.png", dpi=110); plt.close(f2)
        a.imshow(plt.imread(OUT / "_tmp.png")); a.axis("off"); a.set_title("shade=%s" % sh)
    (OUT / "_tmp.png").unlink()
    save("shading-se")

@fig
def checking():
    d = gamtools.gam_sim(n=600, scale=0.6, seed=0); X = d[["x0", "x1", "x2", "x3"]]
    for name, k2 in [("gamcheck", 4), ("gamcheck2", 12)]:
        g = LinearGAM(s(0, n_splines=4) + s(1, n_splines=4) + s(2, n_splines=k2) + s(3, n_splines=4)).gridsearch(X.to_numpy(), d.y.to_numpy(), progress=False)
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            gamtools.gam_check(g, X, d.y)
        save(name)
    r = np.random.default_rng(2)
    a = r.uniform(0, 1, 150)
    fig_, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    ax[0].scatter(a, a + r.normal(0, .05, 150), s=10, color="#555"); ax[0].set_xlabel("x1"); ax[0].set_ylabel("x2"); ax[0].set_title("Collinear: x2 is close to a line of x1")
    b = r.uniform(-1, 1, 150)
    ax[1].scatter(b, b ** 2 + r.normal(0, .03, 150), s=10, color="#555"); ax[1].set_xlabel("x1"); ax[1].set_ylabel("x2"); ax[1].set_title("Concurve: x2 is a curve of x1")
    save("collinear")
    plt.figure(figsize=(5.5, 3.6))
    plt.scatter(mpg.length, mpg.weight, s=10, color="#555"); plt.xlabel("length"); plt.ylabel("weight"); plt.title("Weight and length of cars")
    save("concurv-demo")

meuse = pd.read_csv("data/meuse.csv")

@fig
def spatial():
    r = np.random.default_rng(0)
    a, b = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 30))
    z = np.sin(3 * a) * np.cos(4 * b) + a
    figx = plt.figure(figsize=(6, 4.2)); ax = figx.add_subplot(projection="3d")
    ax.plot_surface(a, b, z, cmap="viridis", edgecolor="k", lw=0.15); ax.set_xlabel("x1"); ax.set_ylabel("x2"); ax.set_zlabel("y")
    save("persp-demo")
    X = meuse[["x", "y", "dist", "elev"]]
    g = LinearGAM(te(0, 1) + s(2) + s(3)).gridsearch(X.to_numpy(), meuse.cadmium.to_numpy(), progress=False)
    gamtools.plot_gam(g, X, terms=[0], figsize=(5.5, 4.2)); save("contour")
    X2 = meuse[["x", "y"]]
    g2 = LinearGAM(te(0, 1)).gridsearch(X2.to_numpy(), meuse.cadmium.to_numpy(), progress=False)
    gamtools.vis_gam(g2, X2, view=("x", "y")); save("persp")
    gamtools.vis_gam(g2, X2, view=("x", "y"), plot_type="contour"); save("vis-contour")
    ax = gamtools.vis_gam(g2, X2, view=("x", "y"), plot_type="contour", too_far=0.1)
    ax.scatter(meuse.x, meuse.y, s=5, color="k"); save("toofar")

@fig
def interactions():
    d = pd.get_dummies(meuse["ffreq"].astype(str), prefix="ffreq", dtype=float)
    X = pd.concat([meuse[["dist"]], d], axis=1).to_numpy()
    g = LinearGAM(s(0, by=1) + s(0, by=2) + s(0, by=3)).gridsearch(X, meuse.copper.to_numpy(), progress=False)
    dd = np.linspace(0, meuse.dist.max(), 100)
    plt.figure(figsize=(6.5, 3.8))
    for k in [1, 2, 3]:
        grid = np.zeros((100, 4)); grid[:, 0] = dd; grid[:, k] = 1
        line, = plt.plot(dd, g.predict(grid), lw=2.5, label="ffreq %d" % k)
        m = meuse.ffreq == k
        plt.scatter(meuse.dist[m], meuse.copper[m], s=10, color=line.get_color(), alpha=.6)
    plt.legend(); plt.xlabel("dist"); plt.ylabel("copper")
    save("ffreq-curves")
    fig_, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ax[0].scatter(meuse.x, meuse.y, s=8, color="#555"); ax[0].set_title("x and y: both in meters, same scale")
    ax[0].set_xlabel("x (m)"); ax[0].set_ylabel("y (m)"); ax[0].tick_params(axis="x", labelrotation=30)
    ax[1].scatter(meuse.x, meuse.elev, s=8, color="#555"); ax[1].set_title("x and elevation: very different scales")
    ax[1].set_xlabel("x (m, range ~3 km)"); ax[1].set_ylabel("elev (m, range ~5 m)"); ax[1].tick_params(axis="x", labelrotation=30)
    save("tensor-scales")

csale = pd.read_csv("data/csale.csv")
CS_COLS = ["n_acts", "bal_crdt_ratio", "avg_prem_balance", "retail_crdt_ratio", "avg_fin_balance", "mortgage_age", "cred_limit"]

@fig
def logistic():
    from scipy.special import expit
    r = np.random.default_rng(4)
    plt.figure(figsize=(6, 3.4))
    plt.scatter(csale.n_acts + r.uniform(-.3, .3, len(csale)), csale.purchase + r.uniform(-.04, .04, len(csale)), s=6, alpha=.3, color="#555")
    plt.yticks([0, 1]); plt.xlabel("n_acts"); plt.ylabel("purchase")
    save("binary")
    z = np.linspace(-6, 6, 200)
    plt.figure(figsize=(6, 3.4)); plt.plot(z, expit(z), color=THEME, lw=2.5)
    plt.axhline(.5, color="#999", ls=":"); plt.axvline(0, color="#999", ls=":")
    plt.xlabel("log-odds"); plt.ylabel("probability")
    save("logistic")
    X = csale[CS_COLS]
    g = LogisticGAM(s(0) + s(1) + s(2) + s(3) + s(4) + s(5) + s(6), lam=63.0957).fit(X.to_numpy(), csale.purchase.to_numpy())
    gamtools.plot_gam(g, X, terms=[0, 1, 6], figsize=(12, 3.4)); save("logodds")
    gamtools.plot_gam(g, X, terms=[0, 1, 6], trans=expit, shift=True, figsize=(12, 3.4)); save("prob-shift")

@fig
def normalization():
    d = pd.read_csv("data/pollution.csv")
    X = d[["t", "wind", "temp"]].to_numpy(); y = d.log_no2.to_numpy()
    m = LinearGAM(s(0, n_splines=8) + s(1) + s(2), lam=15.8489).fit(X, y)
    TEAL, AMBER = "#1d7a72", "#d9822b"
    yr2 = d.year == 2025
    # raw series with yearly means
    plt.figure(figsize=(8, 3.4))
    plt.scatter(d.t, y, s=6, c=np.where(yr2, AMBER, TEAL), alpha=.6)
    for yy, col, (a, b) in [(2024, TEAL, (0, 1)), (2025, AMBER, (1, 2))]:
        plt.hlines(y[d.year == yy].mean(), a, b, color=col, lw=3)
    plt.text(1.5, 4.75, "windier year", ha="center", color=AMBER)
    plt.xlabel("time (years)"); plt.ylabel("log NO2")
    save("pollution-raw")
    # fiche figure 3
    gw = m.partial_dependence(term=1, X=X); gw -= gw.mean()
    gt = m.partial_dependence(term=2, X=X); gt -= gt.mean()
    tg = np.linspace(0, 2, 200)
    G = np.column_stack([tg, np.zeros(200), np.zeros(200)])
    mu_adj = m.coef_[-1] + m.partial_dependence(term=0, X=G) + m.partial_dependence(term=1, X=X).mean() + m.partial_dependence(term=2, X=X).mean()
    fig_, ax = plt.subplots(3, 1, figsize=(8, 7), sharex=True)
    ax[0].scatter(d.t, y, s=5, color="#555", alpha=.5); ax[0].set_ylabel("observed")
    ax[1].scatter(d.t, gw + gt, s=5, color=AMBER, alpha=.6); ax[1].axhline(0, color="#999", lw=1); ax[1].set_ylabel("weather effect")
    ax[2].scatter(d.t, y - gw - gt, s=5, color="#555", alpha=.5, label="adjusted observations")
    ax[2].plot(tg, mu_adj, color=TEAL, lw=3, label="adjusted prediction")
    ax[2].set_ylabel("adjusted"); ax[2].set_xlabel("time (years)"); ax[2].legend(frameon=False, loc="upper right")
    for a in (ax[0], ax[2]): a.set_ylim(ax[0].get_ylim())
    save("pollution-adjusted")
    # reference shift: additive vs interaction
    mi = LinearGAM(te(0, 1, n_splines=[8, 6]) + s(2)).gridsearch(X, y, progress=False)
    def ref(model, w, tt):
        return model.predict(np.column_stack([tg, np.full(200, w), np.full(200, tt)]))
    fig_, ax = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)
    for a, model, title in [(ax[0], m, "additive: curves are parallel"), (ax[1], mi, "interaction: the shape changes")]:
        a.plot(tg, ref(model, 3, 15), color=TEAL, lw=2.5, label="z* = 3 m/s, 15 °C")
        a.plot(tg, ref(model, 6, 5), color=AMBER, lw=2.5, label="z** = 6 m/s, 5 °C")
        a.set_title(title, fontsize=11); a.set_xlabel("time (years)")
    ax[0].set_ylabel("prediction at reference"); ax[0].legend(frameon=False)
    save("reference-shift")
    # limit (a): temperature follows the season
    doy = pd.to_datetime(d.date).dt.dayofyear
    plt.figure(figsize=(6, 3.4))
    plt.scatter(doy, d.temp, s=6, color=TEAL, alpha=.6)
    plt.xlabel("day of the year"); plt.ylabel("temperature (°C)")
    save("correlated-covariates")

if __name__ == "__main__":
    which = sys.argv[1:] or list(FIGS)
    for name in which:
        FIGS[name]()
        print("made", name)
