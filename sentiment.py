import pandas as pd
from textblob import TextBlob

def get_sentiment(text):
    text = str(text)
    score = TextBlob(text).sentiment.polarity

    if score > 0.1:
        return "positive"
    elif score < -0.1:
        return "negative"
    else:
        return "neutral"

if __name__ == "__main__":
    df = pd.read_csv("youtube_mentions_output.csv")

    # Combined text for sentiment
    df["combined_text"] = df["title"].astype(str) + " " + df["description"].astype(str)

    df["sentiment"] = df["combined_text"].apply(get_sentiment)

    df.to_csv("youtube_sentiment_output.csv", index=False, encoding="utf-8")

    print("Saved → youtube_sentiment_output.csv")
