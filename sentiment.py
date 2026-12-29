positive = {"great", "love", "good", "excellent", "happy"}
negative = {"bad", "hate", "poor", "terrible", "sad"}

def sentiment(text):
    words = text.lower().split()
    score = sum(w in positive for w in words) - sum(w in negative for w in words)
    return "positive" if score > 0 else "negative" if score < 0 else "neutral"

for text in ["I love this great product", "bad and terrible", "it is a day"]:
    print(text, "->", sentiment(text))
