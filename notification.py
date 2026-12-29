events = [
    {"type": "like", "importance": 0.3, "hours_ago": 1},
    {"type": "message", "importance": 0.9, "hours_ago": 5},
    {"type": "follow", "importance": 0.5, "hours_ago": 0},
    {"type": "mention", "importance": 0.8, "hours_ago": 2},
]
for e in events:
    e["score"] = e["importance"] / (1 + e["hours_ago"] * 0.1)
for e in sorted(events, key=lambda e: -e["score"]):
    print(e["type"], round(e["score"], 2))
