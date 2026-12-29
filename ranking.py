posts = [
    {"title": "AI tips", "likes": 100, "comments": 20, "age_hours": 2},
    {"title": "Old news", "likes": 500, "comments": 50, "age_hours": 72},
    {"title": "New tutorial", "likes": 80, "comments": 40, "age_hours": 1},
]
for p in posts:
    p["score"] = (p["likes"] + 3 * p["comments"]) / (p["age_hours"] + 1)
for p in sorted(posts, key=lambda p: -p["score"]):
    print(p["title"], round(p["score"], 1))
