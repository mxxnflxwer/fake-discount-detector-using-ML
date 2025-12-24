import numpy as np

def calculate_volatility(prices):
    return np.std(prices) / np.mean(prices)
