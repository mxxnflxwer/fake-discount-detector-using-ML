import pandas as pd
import random
from datetime import datetime

CATEGORY_CONFIG = {
    "electronics": {"base_mult_min": 1.2, "base_mult_max": 1.8, "volatility": 0.08},
    "groceries":   {"base_mult_min": 1.05, "base_mult_max": 1.3, "volatility": 0.03},
    "fashion":     {"base_mult_min": 1.1, "base_mult_max": 1.6, "volatility": 0.06},
}

def generate_price_history(discount_price, category="electronics"):
    category = (category or "electronics").lower()
    config = CATEGORY_CONFIG.get(category, CATEGORY_CONFIG["electronics"])

    pattern_type = random.choice(["genuine", "maybe", "suspicious"])

    prices = []
    base_price = discount_price * random.uniform(
        config["base_mult_min"], config["base_mult_max"]
    )

    for _ in range(18):
        fluctuation = random.uniform(-config["volatility"], config["volatility"])
        base_price += base_price * fluctuation
        prices.append(round(base_price, 2))

    if pattern_type == "genuine":
        prices[-1] = discount_price
    elif pattern_type == "maybe":
        prices[-3] *= random.uniform(1.15, 1.3)
        prices[-1] = discount_price
    else:  # suspicious
        prices[-5] *= random.uniform(1.4, 1.7)
        prices[-3] *= random.uniform(1.5, 2.0)
        prices[-1] = discount_price

    return pd.DataFrame({
        "date": pd.date_range(end=datetime.now(), periods=len(prices)),
        "price": prices
    })
