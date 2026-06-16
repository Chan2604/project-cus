import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

# Load dataset
data = pd.read_csv("feedback.csv")

# Analyze sentiment
sentiments = []

for text in data["Feedback"]:
    analysis = TextBlob(text)

    if analysis.sentiment.polarity > 0:
        sentiments.append("Positive")
    elif analysis.sentiment.polarity < 0:
        sentiments.append("Negative")
    else:
        sentiments.append("Neutral")

# Count sentiments
result = pd.Series(sentiments).value_counts()

# Plot chart
plt.figure(figsize=(6,4))
result.plot(kind='bar')

# Titles
plt.title("Customer Feedback Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Count")

# Save output
plt.savefig("output.png")

# Show graph
plt.show()