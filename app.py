from flask import Flask, render_template, request
from ml.data_generator import generate_price_history
from ml.detector import detect_discount
from ml.explanation import generate_explanation
from ml.train_model import update_dataset_and_model_from_price

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # make sure index.html exists in templates folder

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # Get input price from form
        current_price = float(request.form['price'])
        category = request.form.get('category', 'electronics')
    except (ValueError, KeyError):
        return render_template('index.html', error="Please enter a valid number")

    # Generate historical price data for this discounted price and category
    history_df = generate_price_history(current_price, category=category)
    historical_prices = history_df["price"].tolist()
    current_price = historical_prices[-1]

    # Detect discount using statistical detector
    status, volatility, z_score, confidence = detect_discount(historical_prices)

    # Append new training samples for this price/category and retrain the model
    try:
        update_dataset_and_model_from_price(current_price, category=category)
    except Exception as e:
        print(f"Dataset/model update failed: {e}")

    # Generate plain-language explanation
    explanation = generate_explanation(status, volatility, historical_prices)

    return render_template(
        'result.html',  # make sure result.html exists in templates
        current_price=current_price,
        status=status,
        volatility=volatility,
        explanation=explanation,
        category=category,
        historical_prices=historical_prices,
        confidence=confidence
    )

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

if __name__ == '__main__':
    app.run(debug=True)
