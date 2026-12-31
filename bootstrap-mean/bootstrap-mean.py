
import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)

    x = np.array(x)
    n = len(x)

    means = []

    for i in range(n_bootstrap):
        sample = rng.choice(x, size=n, replace=True)
        means.append(np.mean(sample))

    bootstrap_mean = np.mean(means)

    alpha = (1 - ci) / 2

    lower = np.quantile(means, alpha)
    upper = np.quantile(means, 1 - alpha)

    return {
        "bootstrap_mean": float(bootstrap_mean),
        "lower": float(lower),
        "upper": float(upper)
    }
