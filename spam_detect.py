spam_words = {"free", "win", "prize", "click", "money", "offer"}

def is_spam(text):
    words = text.lower().split()
    score = sum(w in spam_words for w in words)
    return score >= 2

for text in ["win free money now", "meeting at 3 pm tomorrow", "click to claim your prize"]:
    print(text, "->", "spam" if is_spam(text) else "ham")
