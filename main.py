import os
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt

# =============================
# CREATE FOLDERS (AUTO)
# =============================
folders = ["data", "outputs", "reports"]
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# =============================
# FETCH DATA
# =============================
def fetch_data(ticker, start="2020-01-01"):
    print(f"Fetching data for {ticker}...")
    df = yf.download(ticker, start=start)
    df.to_csv(f"data/{ticker}.csv")
    return df

# =============================
# CLEAN DATA
# =============================
def clean_data(df):
    df = df.dropna()
    return df

# =============================
# CALCULATIONS
# =============================
def calculate_metrics(df):
    df['Daily Return'] = df['Close'].pct_change()

    df['SMA20'] = df['Close'].rolling(window=20).mean()
    df['SMA50'] = df['Close'].rolling(window=50).mean()

    volatility = df['Daily Return'].std()

    return df, volatility

# =============================
# VISUALIZATION
# =============================
def plot_price(df, ticker):
    plt.figure()
    plt.plot(df['Close'])
    plt.title(f"{ticker} Closing Price")
    plt.savefig(f"outputs/{ticker}_price.png")

def plot_moving_avg(df, ticker):
    plt.figure()
    plt.plot(df['Close'], label='Close')
    plt.plot(df['SMA20'], label='SMA20')
    plt.plot(df['SMA50'], label='SMA50')
    plt.legend()
    plt.title("Moving Average")
    plt.savefig(f"outputs/{ticker}_moving_avg.png")

def plot_returns(df, ticker):
    plt.figure()
    df['Daily Return'].hist(bins=50)
    plt.title("Daily Returns Distribution")
    plt.savefig(f"outputs/{ticker}_returns.png")

# =============================
# REPORT
# =============================
def generate_report(df, volatility, ticker):
    report = f"""
Stock Analysis Report: {ticker}

Highest Price: {df['High'].max()}
Lowest Price: {df['Low'].min()}
Average Price: {df['Close'].mean()}

Volatility: {volatility}

Total Records: {len(df)}
"""
    with open(f"reports/{ticker}_report.txt", "w") as f:
        f.write(report)

# =============================
# MAIN
# =============================
if __name__ == "__main__":
    ticker = input("Enter stock ticker: ").upper()

    df = fetch_data(ticker)
    df = clean_data(df)

    df, vol = calculate_metrics(df)

    plot_price(df, ticker)
    plot_moving_avg(df, ticker)
    plot_returns(df, ticker)

    generate_report(df, vol, ticker)

    print("Analysis Complete! Check outputs folder.")