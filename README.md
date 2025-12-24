# Fake Discount Detector

A Flask-based machine learning application that detects misleading discounts by analyzing historical price patterns using synthetic data.

## Features

- **Real-time discount analysis** using statistical methods
- **Category-aware detection** (Electronics, Groceries, Fashion)
- **Interactive visualization** of price history
- **Confidence scoring** for predictions
- **Self-learning system** that improves over time
- **Analytics dashboard** for system metrics
- **Professional UI/UX** with modern design

## How It Works

1. **Input**: User enters a discounted price and selects product category
2. **Synthetic Generation**: System creates realistic price history for that item
3. **Feature Extraction**: Calculates volatility, price spikes, and range
4. **Detection**: Uses statistical analysis and Isolation Forest to classify discount
5. **Output**: Shows "Genuine", "Might be Genuine", or "Suspicious" with confidence
6. **Learning**: Generates 300 new synthetic samples to improve model

## Architecture
├── app.py # Flask application entry point
├── requirements.txt # Python dependencies
├── templates/ # HTML templates
│ ├── index.html # Front page
│ ├── result.html # Results page
│ └── analytics.html # Analytics dashboard
└── ml/ # Machine learning modules
├── data_generator.py # Synthetic price history generation
├── detector.py # Statistical detection algorithm
├── explanation.py # Human-readable explanations
├── features.py # Feature extraction
├── train_model.py # Model training and dataset management
└── volatility.py # Volatility calculations


## Installation

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1

   Install dependencies:
pip install -r requirements.txt

Run the application:
python app.py

Usage
Navigate to http://localhost:5000
Enter a discounted price
Select product category
Click "Analyze Now"
View results with confidence score and explanation
Check analytics at http://localhost:5000/analytics

Models Used
Statistical Detection: Z-score based anomaly detection
Isolation Forest: Unsupervised anomaly detection
Synthetic Data: Self-generated training data based on patterns 

Technologies
Python 3.8+
Flask - Web framework
scikit-learn - Machine learning
pandas - Data manipulation
numpy - Numerical computations
Chart.js - Data visualization
Bootstrap - UI framework

Project Goals
Demonstrate ML-powered anomaly detection
Provide explainable AI predictions
Create self-improving system
Showcase modern web application design

Notes
Uses 100% synthetic data (no real pricing data required)
Self-learning system grows dataset with each analysis
Category-specific detection for improved accuracy
Professional UI with responsive design