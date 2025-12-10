import pandas as pd

# List of competitors
BRANDS = {
    "atomberg": ["atomberg", "atom berg"],
    "havells": ["havells"],
    "crompton": ["crompton"],
    "orient": ["orient"],
    "bajaj": ["bajaj"],
}

def detect_mentions(text):
    text = str(text).lower()   # 🔥 Converts ANY value to text safely

    detected = []
    for brand, keywords in BRANDS.items():
        for kw in keywords:
            if kw in text:
                detected.append(brand)
                break

    return detected if detected else ["none"]

if __name__ == "__main__":
    df = pd.read_csv("youtube_search_smartfan.csv")

    # EXTRA SAFETY
    df["title"] = df["title"].astype(str)
    df["description"] = df["description"].astype(str)

    df["title_mentions"] = df["title"].apply(detect_mentions)
    df["desc_mentions"] = df["description"].apply(detect_mentions)

    df.to_csv("youtube_mentions_output.csv", index=False, encoding="utf-8")
    print("Saved → youtube_mentions_output.csv")
