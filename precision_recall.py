tp, fp, fn, tn = 80, 20, 10, 890
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
print("precision:", round(precision, 3))
print("recall:", round(recall, 3))
print("f1:", round(f1, 3))







