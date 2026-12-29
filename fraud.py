def fraud_score(amount, country_match, hour):
    score = 0
    if amount > 1000:
        score += 40
    if not country_match:
        score += 40
    if hour < 5:
        score += 20
    return score

for tx in [(50, True, 12), (5000, False, 2), (2000, True, 10)]:
    s = fraud_score(*tx)
    print(tx, "score", s, "fraud" if s >= 60 else "ok")
