def analyze_finances(income, expenses, savings):
    if savings <= 0:
        return "Your expenses exceed income. Reduce unnecessary spending."
    elif savings < income * 0.2:
        return "Your savings are low. Aim to save at least 20%."
    elif savings < income * 0.4:
        return "Good savings! Consider mutual funds or SIP investments."
    else:
        return "Excellent financial health! Consider long-term investments."
