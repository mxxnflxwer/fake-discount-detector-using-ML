import numpy as np

def detect_discount(prices):
    prices = np.array(prices)

    mean_price = np.mean(prices)
    std_price = np.std(prices)

    current_price = prices[-1]

    z_score = (current_price - mean_price) / (std_price + 1e-6)

    if mean_price == 0:
        volatility = 0.0
    else:
        volatility = round(std_price / mean_price, 2)

    # Classification based on z-score
    if z_score < -2:
        status = "Genuine"
        boundary = -2.0
    elif z_score > -0.5:
        status = "Suspicious"
        boundary = -0.5
    else:
        status = "Might be Genuine"
        # middle region: nearest boundary
        boundary = -2.0 if abs(z_score + 2) < abs(z_score + 0.5) else -0.5

    # Distance-based confidence: farther from boundary -> higher confidence
    distance = abs(z_score - boundary)
    # Normalize: distance 0 -> 0.5, distance >= 3 -> 1.0
    confidence = 0.5 + min(distance / 3.0, 0.5)

    return status, volatility, z_score, confidence
