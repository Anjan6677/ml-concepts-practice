from collections import Counter

friends = {
    "anjan": {"rahim", "karim"},
    "rahim": {"anjan", "sara", "tanvir"},
    "karim": {"anjan", "sara"},
    "sara": {"rahim", "karim"},
    "tanvir": {"rahim"},
}
user = "anjan"
suggestions = Counter()
for friend in friends[user]:
    for candidate in friends[friend]:
        if candidate != user and candidate not in friends[user]:
            suggestions[candidate] += 1
print("friend suggestions for", user, ":", suggestions.most_common())
