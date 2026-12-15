import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

# ---------- 1. Data preparation ----------
mdata = pd.read_csv("MultipleLR.csv")
X_raw = mdata.iloc[:, :-1].values.astype(float)
y = mdata.iloc[:, -1].values.astype(float)
m = len(y)

# Unscaled: raw features + bias column
X_unscaled = np.c_[np.ones(m), X_raw]

# Scaled: scale features FIRST, then add the bias column
X_scaled = np.c_[np.ones(m), StandardScaler().fit_transform(X_raw)]

# ---------- 2. Gradient descent ----------
def gradient_descent(X, y, alpha, n_iters):
    m, n = X.shape
    theta = np.zeros(n)
    costs, grad_norms = [], []
    diverged_at = None

    for i in range(n_iters):
        with np.errstate(all="ignore"):
            error = X @ theta - y
            cost = np.sum(error**2) / (2 * m)
            grad = X.T @ error / m
            grad_norm = np.linalg.norm(grad)

        # Safety check: stop if the cost explodes
        if not np.isfinite(cost) or not np.isfinite(grad_norm):
            diverged_at = i
            break

        costs.append(cost)
        grad_norms.append(grad_norm)
        theta = theta - alpha * grad

    return theta, np.array(costs), np.array(grad_norms), diverged_at

alphas = [1, 0.1, 0.01, 0.001, 0.0001]
n_iters = 1000

results = {"Unscaled": {}, "Scaled": {}}
for name, X in [("Unscaled", X_unscaled), ("Scaled", X_scaled)]:
    for a in alphas:
        results[name][a] = gradient_descent(X, y, a, n_iters)

# ---------- 3. Visualization ----------
def plot_grid(metric_index, ylabel, title):
    fig, axes = plt.subplots(2, 5, figsize=(22, 8), sharex=True)
    for r, name in enumerate(["Unscaled", "Scaled"]):
        for c, a in enumerate(alphas):
            ax = axes[r, c]
            hist = results[name][a][metric_index]
            div = results[name][a][3]
            if len(hist) > 0:
                ax.plot(hist)
            ax.set_yscale("log")
            ax.set_title(f"{name}, α={a}")
            if div is not None:
                ax.text(0.5, 0.5, f"Diverged\n(iter {div})", transform=ax.transAxes,
                        ha="center", va="center", color="red", fontsize=11)
            if c == 0:
                ax.set_ylabel(ylabel)
            if r == 1:
                ax.set_xlabel("Iteration")
            ax.grid(alpha=0.3)
    fig.suptitle(title, fontsize=15)
    plt.tight_layout()
    plt.show()

plot_grid(1, "Cost J (log)", "Cost vs. Iterations")
plot_grid(2, "Gradient norm (log)", "Gradient Norm vs. Iterations")

# Summary table
for name in results:
    for a in alphas:
        _, costs, _, div = results[name][a]
        final = costs[-1] if len(costs) else np.nan
        print(f"{name:9s} α={a:<7} final cost={final:.4e}  diverged_at={div}")