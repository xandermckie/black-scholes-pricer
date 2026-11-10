import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from bs import bs_price

st.set_page_config(page_title="Black-Scholes Pricer", layout="wide")
st.title("Black-Scholes Option Pricer")

with st.sidebar:
    S = st.number_input("Spot price", value=100.0, min_value=0.01)
    K = st.number_input("Strike price", value=100.0, min_value=0.01)
    T = st.number_input("Time to maturity (years)", value=1.0, min_value=0.01)
    sigma = st.number_input("Volatility (σ)", value=0.20, min_value=0.01)
    r = st.number_input("Risk-free rate", value=0.05)
    st.header("Heatmap range")
    s_lo, s_hi = st.slider("Spot range", 0.5 * S, 1.5 * S, (0.8 * S, 1.2 * S))
    v_lo, v_hi = st.slider("Volatility range", 0.01, 1.0, (0.10, 0.30))

call, put = bs_price(S, K, T, r, sigma)
a, b = st.columns(2)
a.metric("CALL value", f"{call:.4f}")
b.metric("PUT value", f"{put:.4f}")

spots = np.linspace(s_lo, s_hi, 10)
vols = np.linspace(v_lo, v_hi, 10)
SS, VV = np.meshgrid(spots, vols)
grids = dict(zip(("Call", "Put"), bs_price(SS, K, T, r, VV)))

for col, (name, grid) in zip(st.columns(2), grids.items()):
    fig, ax = plt.subplots()
    im = ax.imshow(grid, origin="lower", cmap="viridis", aspect="auto")
    ax.set_xticks(range(10), [f"{x:.1f}" for x in spots], rotation=45)
    ax.set_yticks(range(10), [f"{v:.2f}" for v in vols])
    ax.set(xlabel="Spot price", ylabel="Volatility", title=f"{name} price heatmap")
    for i in range(10):
        for j in range(10):
            ax.text(j, i, f"{grid[i, j]:.2f}", ha="center", va="center", fontsize=6, color="w")
    fig.colorbar(im)
    col.pyplot(fig)
