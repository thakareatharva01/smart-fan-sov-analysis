import pandas as pd

# List of brands (must match your mentions script)
BRANDS = ["atomberg", "havells", "crompton", "orient", "bajaj"]

if __name__ == "__main__":
    df = pd.read_csv("youtube_sentiment_output.csv")

    # Flatten mention lists into a single brand per row
    df["final_brand"] = df["title_mentions"].apply(
        lambda x: eval(x)[0] if isinstance(x, str) else "none"
    )

    # Filter out rows with no brand
    df = df[df["final_brand"] != "none"]

    # Total mentions across all brands
    total_mentions = len(df)

    results = []

    for brand in BRANDS:
        brand_df = df[df["final_brand"] == brand]

        mention_count = len(brand_df)
        sov = (mention_count / total_mentions) * 100 if total_mentions > 0 else 0

        # Sentiment calculation
        positive = len(brand_df[brand_df["sentiment"] == "positive"])
        total_brand_rows = len(brand_df)
        sopv = (positive / total_brand_rows) * 100 if total_brand_rows > 0 else 0

        # Engagement score (simple — using title length)
        engagement = brand_df["title"].apply(len).sum()
        total_engagement = df["title"].apply(len).sum()
        soev = (engagement / total_engagement) * 100 if total_engagement > 0 else 0

        results.append({
            "brand": brand,
            "mentions": mention_count,
            "SoV (%)": round(sov, 2),
            "SoPV (%)": round(sopv, 2),
            "SoEV (%)": round(soev, 2)
        })

    summary = pd.DataFrame(results)
    summary.to_csv("brand_sov_summary.csv", index=False, encoding="utf-8")

    print("Saved → brand_sov_summary.csv")
