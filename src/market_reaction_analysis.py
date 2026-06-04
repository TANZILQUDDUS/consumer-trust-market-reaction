import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Create output folders
output_folder = Path("data/cleaned/analysis_outputs")
output_folder.mkdir(parents=True, exist_ok=True)

chart_folder = Path("dashboard/charts")
chart_folder.mkdir(parents=True, exist_ok=True)

# Load data
complaints = pd.read_csv("data/cleaned/combined_complaints.csv")
stock = pd.read_csv("data/raw/stock_data.csv")

print("Data loaded successfully.")
print("Complaint rows:", complaints.shape[0])
print("Stock rows:", stock.shape[0])

# Clean dates
complaints["date_received"] = pd.to_datetime(complaints["date_received"], errors="coerce")
stock["Date"] = pd.to_datetime(stock["Date"], errors="coerce")

# Create month columns
complaints["month"] = complaints["date_received"].dt.to_period("M").astype(str)
stock["month"] = stock["Date"].dt.to_period("M").astype(str)

# Monthly complaints by bank
monthly_complaints = (
    complaints
    .groupby(["bank", "month"])
    .size()
    .reset_index(name="complaint_count")
)

# Calculate daily returns
stock["daily_return"] = stock.groupby("ticker")["Close"].pct_change()

# Monthly average stock return by company
monthly_stock = (
    stock
    .groupby(["company", "ticker", "month"])["daily_return"]
    .mean()
    .reset_index(name="avg_daily_return")
)

# Match bank names to stock company names
bank_to_company = {
    "JPMorgan Chase": "JPMorgan Chase",
    "Bank of America": "Bank of America",
    "Wells Fargo": "Wells Fargo"
}

monthly_complaints["company"] = monthly_complaints["bank"].map(bank_to_company)

# Merge complaint and stock data
merged = monthly_complaints.merge(
    monthly_stock,
    on=["company", "month"],
    how="inner"
)

# Save merged dataset
merged.to_csv(output_folder / "complaints_stock_monthly.csv", index=False)

print()
print("Merged monthly complaint + stock data saved.")
print("Rows:", merged.shape[0])
print(merged.head())

# Correlation by bank
correlations = (
    merged
    .groupby("bank")[["complaint_count", "avg_daily_return"]]
    .corr()
    .reset_index()
)

correlations.to_csv(output_folder / "complaints_stock_correlations.csv", index=False)

print()
print("Correlation output:")
print(correlations)

# Chart 1: Complaint count vs stock return scatter
plt.figure(figsize=(8, 5))
plt.scatter(merged["complaint_count"], merged["avg_daily_return"])
plt.title("Monthly Complaints vs. Average Daily Stock Return")
plt.xlabel("Monthly Complaint Count")
plt.ylabel("Average Daily Stock Return")
plt.tight_layout()
plt.savefig(chart_folder / "complaints_vs_stock_return.png", dpi=300)
plt.close()

print("Saved: complaints_vs_stock_return.png")

# Chart 2: Monthly complaints and stock return by bank
for bank in merged["bank"].unique():
    subset = merged[merged["bank"] == bank].copy()

    fig, ax1 = plt.subplots(figsize=(11, 5))

    ax1.plot(subset["month"], subset["complaint_count"], marker="o")
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Complaint Count")
    ax1.tick_params(axis="x", rotation=90)

    ax2 = ax1.twinx()
    ax2.plot(subset["month"], subset["avg_daily_return"], marker="x")
    ax2.set_ylabel("Average Daily Stock Return")

    plt.title(f"Complaints and Stock Returns Over Time: {bank}")
    fig.tight_layout()

    safe_bank_name = bank.lower().replace(" ", "_")
    plt.savefig(chart_folder / f"complaints_stock_trend_{safe_bank_name}.png", dpi=300)
    plt.close()

    print(f"Saved: complaints_stock_trend_{safe_bank_name}.png")

print()
print("Market reaction analysis complete.")