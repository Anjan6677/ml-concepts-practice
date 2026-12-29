buckets = [(0.1, 12, 100), (0.5, 45, 100), (0.9, 88, 100)]
for predicted, positives, total in buckets:
    actual = positives / total
    print("predicted", predicted, "actual", round(actual, 2), "gap", round(abs(predicted - actual), 2))




