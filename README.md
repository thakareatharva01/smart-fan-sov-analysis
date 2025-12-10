Smart Fan – Share of Voice (SoV) Analysis
Atomberg AI & Data Science Internship – Final Submission

Author: Atharva Thakare

📄 Overview

This project performs Share of Voice (SoV), Share of Positive Voice (SoPV), and Share of Engagement Voice (SoEV) analysis for the keyword “smart fan” using the top 25 YouTube search results.

Atomberg’s brand visibility, sentiment, and engagement dominance are quantified using programmatic scraping, processing, and sentiment scoring.

🔧 Tech Stack

Python 3

YouTube Data API v3 – fetching top video results

Pandas – data wrangling

TextBlob – sentiment analysis

Regex + rule-based NLP – brand detection

ReportLab – automated PDF generation

CSV pipeline – transparent outputs

📁 Repository Structure
smart-fan-sov-analysis/
│── youtube_fetch.py                # Fetch YouTube data
│── mentions.py                     # Detect brand mentions
│── sentiment.py                    # Compute sentiment
│── sov_compute.py                  # Calculate SoV, SoPV, SoEV
│── requirements.txt                # Dependencies
│── youtube_search_smartfan.csv     # Raw scraped YouTube data
│── youtube_mentions_output.csv     # Brand detection output
│── youtube_sentiment_output.csv    # Sentiment analysis output
│── brand_sov_summary.csv           # Final SoV results
│── Atomberg_Assessment_Atharva_Thakare.pdf  # Final 2-page report

📊 Final Share of Voice Results
Brand	SoV (%)	SoPV (%)	SoEV (%)
Atomberg	93.75%	73.33%	94.05%
Havells	6.25%	100%	5.95%
Crompton	0	0	0
Orient	0	0	0
Bajaj	0	0	0

Atomberg overwhelmingly dominates YouTube visibility for the keyword “smart fan.”

📄 Final Report

The complete 2-page assessment (PDF) is included here:
📎 Atomberg_Assessment_Atharva_Thakare.pdf

🚀 How to Reproduce

Install dependencies:

pip install -r requirements.txt


Add your YouTube API key in a .env file:

YOUTUBE_API_KEY=your_key


Run scripts in order:

python youtube_fetch.py
python mentions.py
python sentiment.py
python sov_compute.py


Final output generated:

brand_sov_summary.csv

📬 Contact

Atharva Thakare
AI & Data Science
Email: thakareatharva01@gmail.com
