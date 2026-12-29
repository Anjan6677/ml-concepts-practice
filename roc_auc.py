labels = [1, 1, 0, 0, 1, 0]
scores = [0.9, 0.8, 0.7, 0.2, 0.6, 0.1]
pos = [s for s, y in zip(scores, labels) if y == 1]
neg = [s for s, y in zip(scores, labels) if y == 0]
wins = sum(1 for p in pos for n in neg if p > n)
auc = wins / (len(pos) * len(neg))
print("ROC AUC:", round(auc, 3))
