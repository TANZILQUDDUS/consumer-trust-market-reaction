import pandas as pd
from pathlib import Path
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Load combined complaints
complaints = pd.read_csv("data/cleaned/combined_complaints.csv")

print("Complaint data loaded successfully.")
print("Rows:", complaints.shape[0])
print("Columns:", complaints.columns.tolist())

# Make sure narrative text is usable
complaints["consumer_complaint_narrative"] = complaints["consumer_complaint_narrative"].fillna("")

# Keep only rows with actual complaint text
text_complaints = complaints[
    complaints["consumer_complaint_narrative"].str.strip() != ""
].copy()

print("Rows with complaint narrative:", text_complaints.shape[0])

# Smaller sample so it runs fast
sample_size_per_bank = 5000

sample_frames = []

for bank_name in text_complaints["bank"].unique():
    bank_data = text_complaints[text_complaints["bank"] == bank_name].copy()

    sample_n = min(sample_size_per_bank, len(bank_data))

    bank_sample = bank_data.sample(n=sample_n, random_state=42)

    sample_frames.append(bank_sample)

sentiment_sample = pd.concat(sample_frames, ignore_index=True)

print("Sample size used for sentiment analysis:", sentiment_sample.shape[0])
print()
print("Sample by bank:")
print(sentiment_sample["bank"].value_counts())

# Sentiment analysis
analyzer = SentimentIntensityAnalyzer()

print()
print("Scoring sentiment sample...")

sentiment_sample["sentiment_score"] = sentiment_sample["consumer_complaint_narrative"].apply(
    lambda text: analyzer.polarity_scores(text)["compound"]
)

def label_sentiment(score):
    if score <= -0.05:
        return "negative"
    elif score >= 0.05:
        return "positive"
    else:
        return "neutral"

sentiment_sample["sentiment_label"] = sentiment_sample["sentiment_score"].apply(label_sentiment)

# Save sentiment sample
output_path = Path("data/cleaned/sentiment_sample.csv")
sentiment_sample.to_csv(output_path, index=False)

print()
print("Sentiment sample saved successfully.")
print(f"Saved to: {output_path}")

# Create output folder
summary_folder = Path("data/cleaned/analysis_outputs")
summary_folder.mkdir(parents=True, exist_ok=True)

# Sentiment counts by bank
sentiment_counts = (
    sentiment_sample
    .groupby(["bank", "sentiment_label"])
    .size()
    .reset_index(name="count")
)

sentiment_counts.to_csv(
    summary_folder / "sentiment_counts_by_bank.csv",
    index=False
)

print()
print("Sentiment counts by bank:")
print(sentiment_counts)

# Average sentiment by bank
avg_sentiment = (
    sentiment_sample
    .groupby("bank")["sentiment_score"]
    .mean()
    .reset_index()
    .sort_values("sentiment_score")
)

avg_sentiment.to_csv(
    summary_folder / "avg_sentiment_by_bank.csv",
    index=False
)

print()
print("Average sentiment by bank:")
print(avg_sentiment)

print()
print("Fast sentiment analysis complete.")