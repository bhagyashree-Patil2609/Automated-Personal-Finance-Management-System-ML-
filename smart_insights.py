def get_insights(data):

    if not data:
        return ["No data available"]

    latest = data[-1]
    insights = []

    # Fixed expense logic
    insights.append("🏠 Rent is fixed. Consider long-term optimization (shift/shared housing).")

    # Savings check
    if latest["savings"] < latest["income"] * 0.25:
        insights.append("⚠️ Savings below 25% — increase savings.")

    # Shopping control
    if latest["shopping"] > latest["income"] * 0.1:
        insights.append("🛍️ High shopping — reduce unnecessary spending.")

    # Festival intelligence
    if latest["month"] in ["October", "November", "December"]:
        insights.append("🎉 Festival season — controlled spending is okay.")
    else:
        insights.append("💡 No major events — focus on saving.")

    # Trend analysis
    if len(data) >= 2:
        prev = data[-2]

        if latest["total_expense"] > prev["total_expense"]:
            insights.append("📈 Expenses increasing — caution!")
        else:
            insights.append("📉 Good — expenses reduced!")

    # Investment suggestion
    insights.append("💰 Suggestion: Invest surplus in SIP.")

    return insights