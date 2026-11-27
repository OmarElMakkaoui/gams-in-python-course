"""
gamtools: small helpers for the "GAMs in Python" course.

pyGAM fits the models. These helpers fill gaps compared with R's mgcv, so the
exercises can follow the same steps as the original R course:

    plot_gam(gam, X, ...)      ~ mgcv::plot.gam()
    gam_check(gam, X, y)       ~ mgcv::gam.check()
    concurvity(gam, X, ...)    ~ mgcv::concurvity()   (simplified)
    vis_gam(gam, X, ...)       ~ mgcv::vis.gam()

They work with pyGAM models fitted on a pandas DataFrame `X`, so that terms
can be labelled with column names instead of column numbers.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

__all__ = ["term_label", "plot_gam", "gam_check", "concurvity", "vis_gam", "gam_sim"]

THEME = "#ec625D"


def _names(X):
    if isinstance(X, pd.DataFrame):
        return list(X.columns)
    return ["x%d" % i for i in range(np.asarray(X).shape[1])]


def _smooth_terms(gam):
    return [i for i, t in enumerate(gam.terms) if not t.isintercept]


def term_label(gam, X, i):
    """Readable label for term i, e.g. s(times), te(x, y), f(fuel)."""
    names = _names(X)
    t = gam.terms[i]
    if t.isintercept:
        return "intercept"
    if t.istensor:
        return "te(" + ", ".join(names[tt.feature] for tt in t._terms) + ")"
    kind = {"spline_term": "s", "factor_term": "f", "linear_term": "l"}.get(t._name, "s")
    lab = "%s(%s" % (kind, names[t.feature])
    if getattr(t, "by", None) is not None:
        lab += ", by=%s" % names[t.by]
    return lab + ")"


def _intercept(gam):
    for i, t in enumerate(gam.terms):
        if t.isintercept:
            return float(gam.coef_[gam.terms.get_coef_indices(i)][0])
    return 0.0


def plot_gam(gam, X, y=None, terms=None, residuals=False, se=True, shade=True,
             shift=False, trans=None, ncols=None, figsize=None, ylim=None):
    """Plot the partial effect of each term, like mgcv's plot.gam().

    residuals : add partial residuals (needs y)
    se        : show a 95% confidence band
    shade     : draw the band as a shaded area (else dashed lines)
    shift     : put curves on the scale of the linear predictor (add the mean
                prediction), instead of centering each effect on zero
    trans     : function applied to the y values (e.g. scipy.special.expit)
    """
    Xa = np.asarray(X, dtype=float)
    idx = _smooth_terms(gam) if terms is None else [int(t) for t in np.atleast_1d(terms)]
    n = len(idx)
    ncols = ncols or min(n, 3)
    nrows = int(np.ceil(n / ncols))
    figsize = figsize or (4.2 * ncols, 3.4 * nrows)
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize, squeeze=False)
    mean_eta = float(np.mean(gam._linear_predictor(Xa))) if shift else 0.0
    tr = trans or (lambda v: v)
    if residuals and y is not None:
        res = np.asarray(y, dtype=float) - gam.predict(Xa) if gam.distribution._name == "normal" \
            else gam.deviance_residuals(Xa, np.asarray(y, dtype=float))
    for k, i in enumerate(idx):
        ax = axes[k // ncols][k % ncols]
        t = gam.terms[i]
        lab = term_label(gam, X, i)
        # pyGAM effects are not centered: center them like mgcv (or shift to the mean prediction)
        b0 = mean_eta - float(np.mean(gam.partial_dependence(term=i, X=Xa)))
        if t.istensor:
            XX = gam.generate_X_grid(term=i, meshgrid=True)
            Z = gam.partial_dependence(term=i, X=XX, meshgrid=True)
            cs = ax.contourf(XX[0], XX[1], tr(Z + b0), levels=14, cmap="RdYlBu_r")
            ax.contour(XX[0], XX[1], tr(Z + b0), levels=14, colors="k", linewidths=0.3)
            f0, f1 = t._terms[0].feature, t._terms[1].feature
            ax.plot(Xa[:, f0], Xa[:, f1], ".", color="k", ms=2, alpha=0.5)
            names = _names(X)
            ax.set_xlabel(names[f0]); ax.set_ylabel(names[f1]); ax.set_title(lab)
            ax.tick_params(axis="x", labelrotation=30)
            fig.colorbar(cs, ax=ax)
            continue
        if t._name == "factor_term":
            levels = np.unique(Xa[:, t.feature])
            XX = np.tile(np.median(Xa, axis=0), (len(levels), 1))
            XX[:, t.feature] = levels
        else:
            XX = gam.generate_X_grid(term=i)
        pdep, ci = gam.partial_dependence(term=i, X=XX, width=0.95)
        xv = XX[:, t.feature]
        if t._name == "factor_term":
            ax.set_xticks(levels)
            ax.errorbar(xv, tr(pdep + b0), yerr=None if not se else
                        [tr(pdep + b0) - tr(ci[:, 0] + b0), tr(ci[:, 1] + b0) - tr(pdep + b0)],
                        fmt="o", color="k", capsize=4)
        else:
            if se:
                if shade:
                    ax.fill_between(xv, tr(ci[:, 0] + b0), tr(ci[:, 1] + b0), color=THEME, alpha=0.25, lw=0)
                else:
                    ax.plot(xv, tr(ci[:, 0] + b0), "--", color="k", lw=1)
                    ax.plot(xv, tr(ci[:, 1] + b0), "--", color="k", lw=1)
            ax.plot(xv, tr(pdep + b0), color="k", lw=1.8)
            if residuals and y is not None:
                part = gam.partial_dependence(term=i, X=Xa) + b0 + res
                ax.plot(Xa[:, t.feature], tr(part), "o", mfc="none", color="#555", ms=3, alpha=0.6)
            ax.plot(Xa[:, t.feature], np.full(len(Xa), ax.get_ylim()[0]), "|", color="k", ms=6)
        ax.set_xlabel(_names(X)[t.feature]); ax.set_title(lab)
        if ylim is not None:
            ax.set_ylim(ylim)
    for k in range(n, nrows * ncols):
        axes[k // ncols][k % ncols].axis("off")
    fig.tight_layout()
    return fig


def _k_index(x, res, rep=200, rng=None):
    rng = rng or np.random.default_rng(1)
    o = np.argsort(x)
    r = res[o]
    v = np.var(res)
    def stat(rr):
        return np.mean(np.diff(rr) ** 2) / (2 * v)
    k = stat(r)
    sims = np.array([stat(rng.permutation(r)) for _ in range(rep)])
    return k, float(np.mean(sims <= k))


def gam_check(gam, X, y, rep=200, plots=True):
    """Model checking like mgcv's gam.check(): 4 residual plots + basis check table."""
    Xa = np.asarray(X, dtype=float)
    ya = np.asarray(y, dtype=float)
    mu = gam.predict_mu(Xa)
    res = gam.deviance_residuals(Xa, ya)
    eta = gam._linear_predictor(Xa)
    print("Model fitted by penalized iteratively re-weighted least squares (pyGAM).")
    print("Effective degrees of freedom: %.2f   Pseudo R-squared: %.3f"
          % (gam.statistics_["edof"], gam.statistics_["pseudo_r2"]["explained_deviance"]))
    print("\nBasis dimension (k) checking results. Low p-value (k-index < 1) may")
    print("indicate that k is too low, especially if edf is close to k'.\n(k' = n_splines, the number of basis functions)\n")
    rows = []
    edof = gam.statistics_["edof_per_coef"]
    for i in _smooth_terms(gam):
        t = gam.terms[i]
        if t._name not in ("spline_term", "tensor_term"):
            continue
        ci = gam.terms.get_coef_indices(i)
        edf = float(np.sum(edof[ci]))
        kprime = len(ci)
        feats = [tt.feature for tt in t._terms] if t.istensor else [t.feature]
        kk, p = _k_index(Xa[:, feats[0]], res, rep=rep)
        rows.append((term_label(gam, X, i), kprime, round(edf, 2), round(kk, 2), p))
    tab = pd.DataFrame(rows, columns=["term", "k'", "edf", "k-index", "p-value"]).set_index("term")
    print(tab.to_string())
    if plots:
        from scipy import stats
        fig, ax = plt.subplots(2, 2, figsize=(8.5, 7))
        stats.probplot(res, dist="norm", plot=ax[0, 0])
        ax[0, 0].get_lines()[0].set(marker="o", mfc="none", color="#555", ms=4)
        ax[0, 0].get_lines()[1].set(color=THEME)
        ax[0, 0].set_title("Q-Q plot of residuals"); ax[0, 0].set_xlabel("theoretical quantiles"); ax[0, 0].set_ylabel("deviance residuals")
        ax[0, 1].plot(eta, res, "o", mfc="none", color="#555", ms=4)
        ax[0, 1].axhline(0, color=THEME); ax[0, 1].set_title("Resids vs. linear pred.")
        ax[0, 1].set_xlabel("linear predictor"); ax[0, 1].set_ylabel("residuals")
        ax[1, 0].hist(res, bins=20, color="#ccc", edgecolor="#555")
        ax[1, 0].set_title("Histogram of residuals"); ax[1, 0].set_xlabel("residuals")
        ax[1, 1].plot(mu, ya, "o", mfc="none", color="#555", ms=4)
        ax[1, 1].set_title("Response vs. fitted values"); ax[1, 1].set_xlabel("fitted values"); ax[1, 1].set_ylabel("response")
        fig.tight_layout()
    return tab


def concurvity(gam, X, full=True):
    """Simplified concurvity measure (0 = none, 1 = total).

    For each smooth term we ask how well its fitted curve can be reproduced by
    the basis functions of the other smooth terms (an R-squared).
    full=True  : one value per term, against all other terms combined ("worst"-like)
    full=False : pairwise matrix; entry [a, b] is how much term a is explained by term b
    """
    Xa = np.asarray(X, dtype=float)
    idx = _smooth_terms(gam)
    labels = [term_label(gam, X, i) for i in idx]
    M = gam._modelmat(Xa).toarray()
    fits = {i: gam.partial_dependence(term=i, X=Xa) for i in idx}
    cols = {i: gam.terms.get_coef_indices(i) for i in idx}

    def r2(target, others):
        B = np.column_stack([np.ones(len(Xa))] + [M[:, cols[j]] for j in others])
        coef, *_ = np.linalg.lstsq(B, target, rcond=None)
        resid = target - B @ coef
        tot = np.sum((target - target.mean()) ** 2)
        return 1 - np.sum(resid ** 2) / tot if tot > 0 else 0.0

    if full:
        vals = [r2(fits[i], [j for j in idx if j != i]) for i in idx]
        return pd.Series(np.round(vals, 3), index=labels, name="concurvity")
    mat = np.eye(len(idx))
    for a, i in enumerate(idx):
        for b, j in enumerate(idx):
            if a != b:
                mat[a, b] = r2(fits[i], [j])
    return pd.DataFrame(np.round(mat, 3), index=labels, columns=labels)


def vis_gam(gam, X, view, plot_type="persp", too_far=None, n_grid=40, cond=None,
            theta=-60, phi=30, trans=None, cmap="viridis", ax=None):
    """Plot model predictions over two variables, like mgcv's vis.gam().

    view     : two column names to put on the axes
    plot_type: "persp" (3D surface) or "contour"
    too_far  : hide grid points farther than this from any data point
               (distance measured after scaling both axes to [0, 1])
    cond     : dict of fixed values for the other columns (default: median / mode)
    theta    : horizontal rotation of the 3D plot, phi: vertical rotation
    """
    names = _names(X)
    df = X if isinstance(X, pd.DataFrame) else pd.DataFrame(X, columns=names)
    a, b = view
    ga = np.linspace(df[a].min(), df[a].max(), n_grid)
    gb = np.linspace(df[b].min(), df[b].max(), n_grid)
    A, B = np.meshgrid(ga, gb)
    base = {}
    for c in names:
        col = df[c]
        base[c] = col.mode().iloc[0] if col.nunique() <= 10 else col.median()
    base.update(cond or {})
    grid = pd.DataFrame({c: np.full(A.size, base[c], dtype=float) for c in names})
    grid[a] = A.ravel(); grid[b] = B.ravel()
    Z = gam.predict(grid[names].to_numpy()).reshape(A.shape)
    if trans is not None:
        Z = trans(Z)
    if too_far is not None:
        sa = (df[a] - df[a].min()) / (df[a].max() - df[a].min())
        sb = (df[b] - df[b].min()) / (df[b].max() - df[b].min())
        ga_s = (A - df[a].min()) / (df[a].max() - df[a].min())
        gb_s = (B - df[b].min()) / (df[b].max() - df[b].min())
        d = np.sqrt((ga_s.ravel()[:, None] - sa.values[None, :]) ** 2 +
                    (gb_s.ravel()[:, None] - sb.values[None, :]) ** 2).min(axis=1)
        Z = np.where(d.reshape(A.shape) > too_far, np.nan, Z)
    if plot_type == "persp":
        if ax is None:
            fig = plt.figure(figsize=(6.5, 5))
            ax = fig.add_subplot(projection="3d")
        ax.plot_surface(A, B, np.ma.masked_invalid(Z), cmap=cmap, edgecolor="k", lw=0.15, alpha=0.95)
        ax.view_init(elev=phi, azim=theta)
        ax.set_xlabel(a); ax.set_ylabel(b); ax.set_zlabel("prediction")
    else:
        if ax is None:
            fig, ax = plt.subplots(figsize=(6, 5))
        cs = ax.contourf(A, B, Z, levels=14, cmap=cmap)
        ax.contour(A, B, Z, levels=14, colors="k", linewidths=0.3)
        ax.figure.colorbar(cs, ax=ax, label="prediction")
        ax.tick_params(axis="x", labelrotation=30)
        ax.set_xlabel(a); ax.set_ylabel(b)
    return ax


def gam_sim(n=400, scale=2.0, seed=0):
    """Simulated data like mgcv's gamSim(1): y = f0(x0) + f1(x1) + f2(x2) + 0 * x3 + noise.

    f0 is a sine wave, f1 an exponential curve, f2 a wiggly double hump, and x3 has no effect.
    """
    rng = np.random.default_rng(seed)
    x0, x1, x2, x3 = rng.uniform(size=(4, n))
    f0 = 2 * np.sin(np.pi * x0)
    f1 = np.exp(2 * x1)
    f2 = 0.2 * x2 ** 11 * (10 * (1 - x2)) ** 6 + 10 * (10 * x2) ** 3 * (1 - x2) ** 10
    y = f0 + f1 + f2 + rng.normal(scale=scale, size=n)
    return pd.DataFrame({"y": y, "x0": x0, "x1": x1, "x2": x2, "x3": x3})
