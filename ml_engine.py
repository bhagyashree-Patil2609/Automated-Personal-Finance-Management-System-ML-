import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# -----------------------------
# EXPENSE PREDICTION (ML CORE)
# -----------------------------
def predict_expense(data):

    if len(data) < 3:
        return None

    df = pd.DataFrame(data)

    df["month_index"] = range(1, len(df) + 1)

    # FEATURES
    X = df[[
        "income", "rent", "bills", "food",
        "travel", "shopping", "entertainment",
        "other_exp", "emi", "month_index"
    ]]

    y = df["total_expense"]

    # MODEL
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X, y)

    # NEXT MONTH INPUT
    last = df.iloc[-1]

    next_input = pd.DataFrame([{
        "income": last["income"],
        "rent": last["rent"],
        "bills": last["bills"],
        "food": last["food"],
        "travel": last["travel"],
        "shopping": last["shopping"],
        "entertainment": last["entertainment"],
        "other_exp": last["other_exp"],
        "emi": last["emi"],
        "month_index": len(df) + 1
    }])

    prediction = model.predict(next_input)[0]

    return int(prediction)


# -----------------------------
# FINANCIAL HEALTH SCORE (ML-BASED LOGIC)
# -----------------------------
def calculate_health_score(data):

    if not data:
        return 0

    latest = data[-1]

    income = latest["income"]
    savings = latest["savings"]

    if income == 0:
        return 0

    savings_ratio = savings / income

    score = 50

    # Savings strength
    if savings_ratio > 0.3:
        score += 30
    elif savings_ratio > 0.2:
        score += 20
    elif savings_ratio > 0.1:
        score += 10
    else:
        score -= 20

    # High spending penalties
    if latest["shopping"] > income * 0.15:
        score -= 10

    if latest["entertainment"] > income * 0.1:
        score -= 10

    if latest["travel"] > income * 0.1:
        score -= 5

    return max(0, min(100, score))


# -----------------------------
# FEATURE IMPORTANCE (EXPLAINABLE AI)
# -----------------------------
def get_feature_importance(data):

    if len(data) < 3:
        return None

    df = pd.DataFrame(data)

    df["month_index"] = range(1, len(df) + 1)

    X = df[[
        "income", "rent", "bills", "food",
        "travel", "shopping", "entertainment",
        "other_exp", "emi", "month_index"
    ]]

    y = df["total_expense"]

    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X, y)

    importance = model.feature_importances_

    imp_df = pd.DataFrame({
        "Feature": X.columns,
        "Importance": importance
    }).sort_values(by="Importance", ascending=False)

    return imp_df