import os
import random
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

from ml.data_generator import generate_price_history
from ml.features import extract_features

# Use absolute paths based on this file's location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "data", "training_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "ml", "discount_model.pkl")

CATEGORIES = ["electronics", "groceries", "fashion"]

# Number of new samples per training run
NEW_SAMPLES = 300

def generate_training_data(n_samples, discount_price=None, category=None):
    rows = []

    for _ in range(n_samples):
        if discount_price is None:
            dp = np.random.uniform(500, 5000)
        else:
            dp = discount_price

        if category is None:
            cat = random.choice(CATEGORIES)
        else:
            cat = category

        df = generate_price_history(dp, category=cat)
        features = extract_features(df["price"])

        rows.append({
            "category": cat,
            "volatility": features[0],
            "max_spike": features[1],
            "price_range": features[2]
        })

    return pd.DataFrame(rows)


def append_and_train(new_data):
    # If dataset exists, try to append; handle empty or corrupt file
    if os.path.exists(DATASET_PATH):
        try:
            existing_data = pd.read_csv(DATASET_PATH)
            full_data = pd.concat([existing_data, new_data], ignore_index=True)
        except (pd.errors.EmptyDataError, pd.errors.ParserError):
            # File exists but is empty or invalid; start fresh
            full_data = new_data
    else:
        full_data = new_data

    # Save updated dataset
    os.makedirs(os.path.dirname(DATASET_PATH), exist_ok=True)
    full_data.to_csv(DATASET_PATH, index=False)

    # Train model on numeric features only
    feature_cols = ["volatility", "max_spike", "price_range"]
    X = full_data[feature_cols].values

    model = IsolationForest(
        contamination=0.25,
        random_state=42
    )

    model.fit(X)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return full_data


def update_dataset_and_model_from_price(discount_price, category=None, n_samples=NEW_SAMPLES):
    """
    Generate n_samples based on a given discount_price and category,
    append to dataset, retrain the model, and return the new dataset size.
    """
    new_data = generate_training_data(n_samples, discount_price=discount_price, category=category)
    full_data = append_and_train(new_data)
    return len(full_data)


def main():
    # CLI / offline training: use random discount prices & random categories
    new_data = generate_training_data(NEW_SAMPLES)
    full_data = append_and_train(new_data)

    print(f"Dataset size: {len(full_data)} samples")
    print("Model trained and saved successfully.")


if __name__ == "__main__":
    main()
