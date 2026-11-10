import numpy as np
from scipy.stats import norm


def bs_price(S, K, T, r, sigma):
    """Black-Scholes European (call, put). Works on scalars or numpy arrays."""
    S, sigma = np.asarray(S, float), np.asarray(sigma, float)
    d1 = (np.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    call = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    put = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    return call, put


if __name__ == "__main__":
    # known value: S=100 K=100 T=1 r=5% vol=20% -> call 10.4506, put 5.5735
    c, p = bs_price(100, 100, 1, 0.05, 0.2)
    assert abs(c - 10.4506) < 1e-3 and abs(p - 5.5735) < 1e-3
    assert abs((c - p) - (100 - 100 * np.exp(-0.05))) < 1e-9  # put-call parity
    print("ok")
