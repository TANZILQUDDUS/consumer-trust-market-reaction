import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Output folder
chart_folder = Path("dashboard/charts")
chart_folder.mkdir(parents=True, exist_ok=True)

# Load sentiment outputs
sentiment_counts = pd.read_csv("data/cleaned/analysis_outputs/sentiment_counts_by_bank.csv")
avg_sentiment = pd.read_csv("data/cleaned/analysis_outputs/avg_sentiment_by_bank.csv")

print("Sentiment tables loaded successfully.")

# Chart 1: Average sentiment by bank
plt.figure(figsize=(8, 5))
plt.bar(avg_sentiment["bank"], avg_sentiment["sentiment_score"])
plt.title("Average Complaint Sentiment by Bank")
plt.xlabel("Bank")
plt.ylabel("Average Sentiment Score")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(chart_folder / "avg_sentiment_by_bank.png", dpi=300)
plt.close()

print("Saved: avg_sentiment_by_bank.png")

# Chart 2: Sentiment distribution by bank
sentiment_pivot = sentiment_counts.pivot(
    index="bank",
    columns="sentiment_label",
    values="count"
).fillna(0)

sentiment_pivot.plot(kind="bar", figsize=(10, 6))
plt.title("Sentiment Distribution by Bank")
plt.xlabel("Bank")
plt.ylabel("Complaint Count")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(chart_folder / "sentiment_distribution_by_bank.png", dpi=300)
plt.close()

print("Saved: sentiment_distribution_by_bank.png")

print()
print("Sentiment charts saved successfully.")
print(f"Saved to: {chart_folder}")