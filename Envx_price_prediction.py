import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Download last 2 years of daily prices for ENVX
ticker = "ENVX"
data = yf.download(ticker, period="2y", interval="1d")
# Compute daily log returns
data['log_return'] = np.log(data['Close'] / data['Close'].shift(1))
data.dropna(inplace=True)

print(data.tail())

# Simulation parameters
S0 = float(data['Close']['ENVX'].iloc[-1])
   # today’s price
T = 21                         # 1 month ≈ 21 trading days
num_simulations = 100000

# Historical statistics
mu = data['log_return'].mean()
sigma = data['log_return'].std()

# Run simulation
simulated_prices = []

for i in range(num_simulations):
    daily_returns = np.random.normal(mu, sigma, T)
    price_path = S0 * np.exp(np.cumsum(daily_returns))  # cumulative product
    simulated_prices.append(price_path[-1])  # take final price at end of month

simulated_prices = np.array(simulated_prices)

threshold = 10
prob_above_10 = np.mean(simulated_prices > threshold)
print(f"Estimated probability ENVX > $10 in 1 month: {prob_above_10:.2%}")


plt.hist(simulated_prices, bins=50, color='skyblue', edgecolor='black')
plt.axvline(threshold, color='red', linestyle='--', label='$10 threshold')
plt.xlabel('Simulated Month-End Price')
plt.ylabel('Frequency')
plt.title(f'{ticker} Price Monte Carlo Simulation')
plt.legend()
plt.show()

