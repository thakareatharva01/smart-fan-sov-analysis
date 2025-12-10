import os
import pandas as pd
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")

youtube = build("youtube", "v3", developerKey=API_KEY)

def fetch_youtube_results(query="smart fan", max_results=25):
    request = youtube.search().list(
        part="snippet",
        q=query,
        maxResults=max_results,
        type="video"
    )
    response = request.execute()

    items = response.get("items", [])

    data = []

    for vid in items:
        data.append({
            "videoId": vid["id"]["videoId"],
            "title": vid["snippet"]["title"],
            "channel": vid["snippet"]["channelTitle"],
            "description": vid["snippet"]["description"],
            "publishedAt": vid["snippet"]["publishedAt"]
        })

    return pd.DataFrame(data)


if __name__ == "__main__":
    print("Fetching YouTube results for: smart fan...")
    df = fetch_youtube_results()
    df.to_csv("youtube_search_smartfan.csv", index=False, encoding="utf-8")
    print("Saved → youtube_search_smartfan.csv")
