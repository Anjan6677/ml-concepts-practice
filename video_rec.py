videos = [
    {"title": "AI basics", "watch_ratio": 0.9, "likes": 1000},
    {"title": "Cooking show", "watch_ratio": 0.4, "likes": 5000},
    {"title": "Python tutorial", "watch_ratio": 0.8, "likes": 2000},
]
for v in videos:
    v["score"] = v["watch_ratio"] * 10 + v["likes"] / 1000
for v in sorted(videos, key=lambda v: -v["score"]):
    print(v["title"], round(v["score"], 2))
