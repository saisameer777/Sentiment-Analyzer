positive = ["good", "great", "awesome", "excellent"]
negative = ["bad", "poor", "terrible", "worst"]

text = input("Enter Text: ").lower()

score = 0

for word in positive:
    if word in text:
        score += 1

for word in negative:
    if word in text:
        score -= 1

if score > 0:
    print("Positive Sentiment")
elif score < 0:
    print("Negative Sentiment")
else:
    print("Neutral Sentiment")
