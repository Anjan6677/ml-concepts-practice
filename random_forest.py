import random
from collections import Counter

random.seed(0)
# 5 simple trees, each votes based on a random feature threshold
features = {"income": 50000, "credit": 720, "age": 30}
trees = [
    lambda f: f["income"] > 30000,
    lambda f: f["credit"] > 650,
    lambda f: f["age"] > 21,
    lambda f: f["income"] > 80000,
    lambda f: f["credit"] > 700,
]
votes = [tree(features) for tree in trees]
print("votes:", votes)
print("majority:", Counter(votes).most_common(1)[0][0])
