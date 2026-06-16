def run_automation(data):

    actions = []

    if not data:
        return actions

    latest = data[-1]

    income = latest["income"]
    expense = latest["total_expense"]
    savings = latest["savings"]

    # -----------------------------
    # CRITICAL DECISIONS
    # -----------------------------
    if expense > income:
        actions.append("🚨 CRITICAL: You are overspending! Immediate expense reduction required.")

    if savings < 0:
        actions.append("💀 Negative savings! You are in financial loss.")

    if savings < income * 0.2:
        actions.append("⚠️ Savings below 20%. Improve savings habit.")

    # -----------------------------
    # TREND ANALYSIS
    # -----------------------------
    if len(data) >= 2:
        prev = data[-2]
        if latest["total_expense"] > prev["total_expense"]:
            actions.append("📈 Expenses are increasing compared to last month.")

    # -----------------------------
    # CATEGORY-BASED AUTOMATION
    # -----------------------------
    categories = {
        "Shopping": latest["shopping"],
        "Entertainment": latest["entertainment"],
        "Travel": latest["travel"],
        "Food": latest["food"]
    }

    # Find highest spending category
    highest_category = max(categories, key=categories.get)

    actions.append(f"⚡ Focus on reducing: {highest_category} (highest spending category)")

    # Specific category rules
    if latest["shopping"] > income * 0.15:
        actions.append("🛍️ Reduce shopping budget by at least 30%.")

    if latest["entertainment"] > income * 0.1:
        actions.append("🎬 Cut down entertainment expenses.")

    if latest["travel"] > income * 0.1:
        actions.append("✈️ Optimize travel costs.")

    # -----------------------------
    # INVESTMENT AUTOMATION
    # -----------------------------
    if savings > income * 0.3:
        actions.append("💰 Good savings! Consider investing in SIP or mutual funds.")

    # -----------------------------
    # FUTURE AWARE AUTOMATION (ML LINK)
    # -----------------------------
    if len(data) >= 3:
        recent = [d["total_expense"] for d in data[-3:]]

        if recent[2] > recent[1] > recent[0]:
            actions.append("🔥 Consistent expense growth detected! Take action immediately.")

    return actions