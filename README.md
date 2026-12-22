# Black-Scholes Option Pricer

A small Streamlit app that prices European calls and puts with the Black-Scholes model and shows how those prices change across spot price and volatility.

![Changing volatility and then spot price in the app, with the call and put values updating](docs/demo.gif)

## Features

- Call and put prices for your spot, strike, maturity, volatility and risk-free rate
- Side-by-side 10 × 10 heatmaps of call and put prices over spot × volatility
- Adjustable heatmap ranges
- A pricing function you can import on its own, which works on scalars or NumPy arrays

## Quick start

```sh
git clone https://github.com/xandermckie/black-scholes-pricer.git
cd black-scholes-pricer
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local URL (usually http://localhost:8501) to open in your browser.

## Using the app

![The app with default inputs, showing call 10.4506 and put 5.5735 above two heatmaps](docs/app.png)

| Sidebar input | Default | Meaning |
| --- | --- | --- |
| Spot price | 100 | Current price of the underlying |
| Strike price | 100 | Exercise price |
| Time to maturity | 1 | In years |
| Volatility (σ) | 0.20 | Annualised, as a decimal (0.20 = 20%) |
| Risk-free rate | 0.05 | Annual, continuously compounded |
| Spot range | ±20% of spot | Horizontal axis of the heatmaps |
| Volatility range | 0.10 to 0.30 | Vertical axis of the heatmaps |

The heatmaps take their spot and volatility values from the range sliders, so changing **Volatility (σ)** updates the two headline prices but not the heatmaps. Changing **Spot price** resets the spot range to ±20% around the new value.

## Use the pricer in your own code

```python
from bs import bs_price

call, put = bs_price(S=100, K=100, T=1, r=0.05, sigma=0.2)
print(f"{call:.4f} {put:.4f}")   # 10.4506 5.5735
```

`S` and `sigma` can be NumPy arrays, which is how the app fills each heatmap in one call.

## The model

$$d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)\,T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$

$$C = S\,N(d_1) - K e^{-rT} N(d_2), \qquad P = K e^{-rT} N(-d_2) - S\,N(-d_1)$$

$N$ is the standard normal cumulative distribution function.

It assumes European exercise, no dividends, and constant volatility and interest rate.

## Check the math

```sh
python bs.py    # prints "ok"
```

This compares the at-the-money case above with its known values and checks put-call parity.

## Project layout

| File | Contents |
| --- | --- |
| `bs.py` | Pricing function and self-check |
| `app.py` | Streamlit interface and heatmaps |
| `requirements.txt` | Dependencies |
