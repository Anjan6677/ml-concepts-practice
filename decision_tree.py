def loan_decision(income, credit_score, employed):
    if income < 20000:
        return "reject: low income"
    if credit_score < 600:
        return "reject: low credit score"
    if not employed:
        return "review: not employed"
    return "approve"

for applicant in [(50000, 750, True), (15000, 700, True), (60000, 500, True), (40000, 700, False)]:
    print(applicant, "->", loan_decision(*applicant))
