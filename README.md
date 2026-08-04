# Monte Carlo Stock Price Simulation (ENVX)

## Overview

This project uses a **Monte Carlo simulation** to estimate the probability that **Enovix Corporation (ENVX)** stock price will exceed **$10** after one month. Historical stock prices are downloaded from Yahoo Finance, daily log returns are calculated, and thousands of random price paths are simulated using a geometric random walk.

---

## Libraries Used

### `yfinance`

* Downloads historical stock market data directly from Yahoo Finance.
* Used to retrieve the last **2 years** of daily closing prices for ENVX.

### `NumPy`

* Performs numerical computations.
* Calculates log returns.
* Generates random daily returns from a normal distribution.
* Stores and processes simulation results efficiently.

### `Pandas`

* Organizes and manipulates historical stock price data.
* Calculates daily log returns using DataFrame operations.
* Removes missing values after return calculation.

### `Matplotlib`

* Visualizes the Monte Carlo simulation results.
* Displays a histogram of simulated month-end prices.
* Highlights the target price threshold with a vertical line.

---

## Methodology

### 1. Download Historical Data

Historical daily stock prices for **ENVX** over the past **2 years** are downloaded using `yfinance`.

### 2. Calculate Daily Log Returns

Daily log returns are computed using:

[
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
]

where:

* (P_t) = today's closing price
* (P_{t-1}) = previous day's closing price

Log returns are commonly used because they are additive over time and work well with financial models.

### 3. Estimate Historical Parameters

The simulation estimates:

* **Mean daily return (μ)** from historical data
* **Daily volatility (σ)** using the standard deviation of historical log returns

These statistics are assumed to represent future market behavior.

### 4. Monte Carlo Simulation

The program performs **100,000 simulations**.

For each simulation:

1. Generate 21 random daily returns from a normal distribution:

   ```
   N(μ, σ)
   ```

2. Simulate a one-month stock price path using:

   ```
   S_t = S_0 × exp(cumulative log returns)
   ```

3. Record the simulated stock price at the end of the month.

### 5. Estimate Probability

After all simulations, the probability that the stock finishes above **$10** is estimated using:

```
Probability = Number of simulations above $10 / Total simulations
```

---

## Output

The program prints:

* Recent historical data
* Estimated probability that ENVX will be above **$10** after one month

It also generates a histogram showing:

* Distribution of simulated month-end prices
* Red dashed line indicating the **$10** threshold

---

## Assumptions

This simulation makes several simplifying assumptions:

* Future returns follow a **normal distribution**.
* Historical mean return and volatility remain constant.
* No dividends or stock splits occur during the simulation.
* Market events and company-specific news are not modeled.
* Returns are assumed to be independent from day to day.

Because of these assumptions, the results should be interpreted as an estimate rather than a prediction.

---

## Example Parameters

| Parameter       |           Value |
| --------------- | --------------: |
| Stock           |            ENVX |
| Historical Data |         2 years |
| Time Horizon    | 21 trading days |
| Simulations     |         100,000 |
| Target Price    |             $10 |

---

## Running the Project

Install the required dependencies:

```bash
pip install yfinance numpy pandas matplotlib
```

Run the script:

```bash
python Envx_price_prediction.py
```

---

## Disclaimer

This project is intended for educational purposes only. Monte Carlo simulations provide probabilistic estimates based on historical data and simplifying assumptions. They should not be considered financial advice or guarantees of future stock performance.
