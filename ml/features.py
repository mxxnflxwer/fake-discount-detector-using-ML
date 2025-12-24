import numpy as np

def extract_features(prices):
    prices = np.array(prices)

    volatility = np.std(prices) / np.mean(prices)
    max_spike = np.max(prices) / np.mean(prices)
    price_range = np.max(prices) - np.min(prices)

    return [volatility, max_spike, price_range]
