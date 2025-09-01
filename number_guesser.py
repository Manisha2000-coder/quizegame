# (Conceptual) Example for Financial Portfolio
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def get_portfolio_data(tickers, start_date, end_date):
    data = yf.download(tickers, start=start_date, end=end_date)['Adj Close']
    return data

def calculate_returns(portfolio_data):
    returns = portfolio_data.pct_change().dropna()
    return returns

def calculate_portfolio_value(returns, initial_investment, weights):
    # This is a simplified example.
    # A more robust approach would involve matrix multiplication of returns and weights
    # and then compounding.
    weighted_returns = returns * weights
    portfolio_daily_returns = weighted_returns.sum(axis=1)
    portfolio_cumulative_returns = (1 + portfolio_daily_returns).cumprod()
    portfolio_value = initial_investment * portfolio_cumulative_returns
    return portfolio_value

if __name__ == "__main__":
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']
    weights = np.array([0.25, 0.25, 0.25, 0.25]) # Equal weights for simplicity
    start_date = '2023-01-01'
    end_date = '2024-12-31'
    initial_investment = 10000

    portfolio_data = get_portfolio_data(tickers, start_date, end_date)
    returns = calculate_returns(portfolio_data)

    # Align the weights with the returns DataFrame columns
    # For a simple case like this, ensure order matches or use a Series for weights
    weighted_returns_df = returns[tickers] * weights
    portfolio_daily_returns = weighted_returns_df.sum(axis=1)

    portfolio_cumulative_returns = (1 + portfolio_daily_returns).cumprod()
    portfolio_value = initial_investment * portfolio_cumulative_returns

    plt.figure(figsize=(12, 6))
    plt.plot(portfolio_value)
    plt.title('Portfolio Value Over Time')
    plt.xlabel('Date')
    plt.ylabel('Portfolio Value ($)')
    plt.grid(True)
    plt.show()
