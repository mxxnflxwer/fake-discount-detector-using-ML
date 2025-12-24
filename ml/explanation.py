def generate_explanation(status, volatility, prices=None, features=None, category=None):
    if features:
        vol, max_spike, price_range = features
    else:
        vol = volatility
        max_spike = 0  # placeholder
        price_range = 0  # placeholder

    # Base explanation
    if status == "Suspicious":
        base_text = (
            f"The pricing behavior deviates significantly from normal historical patterns "
            f"(volatility ≈ {vol:.2f}), indicating potential manipulation."
        )
    elif status == "Might be Genuine":
        base_text = (
            f"The discount shows some anomalies compared to typical pricing behavior "
            f"(volatility ≈ {vol:.2f}), so it is uncertain whether this is a genuine discount."
        )
    else:
        base_text = (
            f"The pricing pattern aligns well with normal historical behavior "
            f"(volatility ≈ {vol:.2f}), suggesting a genuine discount."
        )

    # Feature breakdown
    feature_breakdown = []
    if vol < 0.05:
        feature_breakdown.append("Very stable price history (low volatility)")
    elif vol < 0.15:
        feature_breakdown.append("Moderate price fluctuations")
    else:
        feature_breakdown.append("Highly volatile pricing (potential red flag)")

    if max_spike > 1.5:
        feature_breakdown.append("Large price spikes detected (possible fake original price)")
    elif max_spike > 1.2:
        feature_breakdown.append("Some price spikes observed")

    if price_range > 1000:
        feature_breakdown.append("Wide price range over history (unusual)")
    elif price_range > 500:
        feature_breakdown.append("Moderate price range")

    # Category insight
    category_insight = ""
    if category:
        if category == "electronics" and vol > 0.1:
            category_insight = f"Electronics typically have lower volatility than this ({vol:.2f})."
        elif category == "groceries" and vol > 0.05:
            category_insight = f"Groceries typically have very stable pricing (lower volatility than {vol:.2f})."
        elif category == "fashion" and vol > 0.15:
            category_insight = f"Fashion prices can be more volatile, but this is still high ({vol:.2f})."

    # Combine all parts
    explanation_parts = [base_text]
    if feature_breakdown:
        explanation_parts.append("\nFeature breakdown:")
        for item in feature_breakdown:
            explanation_parts.append(f"• {item}")
    if category_insight:
        explanation_parts.append(f"\nCategory insight: {category_insight}")

    return "\n".join(explanation_parts)


def explain_ml_result(status, score):
    # Backwards-compatible wrapper
    return generate_explanation(status, score)