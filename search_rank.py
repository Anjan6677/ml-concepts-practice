docs = [
    "python tutorial for beginners",
    "advanced python machine learning",
    "cooking recipes easy",
    "machine learning with python guide",
]
query = "python machine learning".split()
scored = []
for doc in docs:
    score = sum(1 for word in query if word in doc.split())
    scored.append((score, doc))
for score, doc in sorted(scored, reverse=True):
    print(score, doc)
