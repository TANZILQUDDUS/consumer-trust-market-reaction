import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Create output folder for charts
chart_folder = Path("dashboard/charts")
chart_folder.mkdir(parents=True, exist_ok=True)

# Load analysis tables
complaints_by_bank = pd.read_csv("data/cleaned/analysis_outputs/complaints_by_bank.csv")
complaints_by_year = pd.read_csv("data/cleaned/analysis_outputs/complaints_by_year.csv")
top_products = pd.read_csv("data/cleaned/analysis_outputs/top_products_by_bank.csv")
top_issues = pd.read_csv("data/cleaned/analysis_outputs/top_issues_by_bank.csv")
timely_response = pd.read_csv("data/cleaned/analysis_outputs/timely_response_by_bank.csv")

print("Analysis tables loaded successfully.")

# Chart 1: Total complaints by bank
plt.figure(figsize=(8, 5))
plt.bar(complaints_by_bank["bank"], complaints_by_bank["complaint_count"])
plt.title("Total Consumer Complaints by Bank")
plt.xlabel("Bank")
plt.ylabel("Complaint Count")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(chart_folder / "total_complaints_by_bank.png", dpi=300)
plt.close()

print("Saved: total_complaints_by_bank.png")

# Chart 2: Complaints by year
plt.figure(figsize=(10, 6))

for bank in complaints_by_year["bank"].unique():
    subset = complaints_by_year[complaints_by_year["bank"] == bank]
    plt.plot(subset["year"], subset["complaint_count"], marker="o", label=bank)

plt.title("Consumer Complaints by Year")
plt.xlabel("Year")
plt.ylabel("Complaint Count")
plt.legend()
plt.tight_layout()
plt.savefig(chart_folder / "complaints_by_year.png", dpi=300)
plt.close()

print("Saved: complaints_by_year.png")

# Chart 3: Top products overall
top_products_overall = (
    top_products
    .groupby("product")["complaint_count"]
    .sum()
    .reset_index()
    .sort_values("complaint_count", ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
plt.barh(top_products_overall["product"], top_products_overall["complaint_count"])
plt.title("Top Complaint Products Across Banks")
plt.xlabel("Complaint Count")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(chart_folder / "top_products_overall.png", dpi=300)
plt.close()

print("Saved: top_products_overall.png")

# Chart 4: Top issues overall
top_issues_overall = (
    top_issues
    .groupby("issue")["complaint_count"]
    .sum()
    .reset_index()
    .sort_values("complaint_count", ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
plt.barh(top_issues_overall["issue"], top_issues_overall["complaint_count"])
plt.title("Top Complaint Issues Across Banks")
plt.xlabel("Complaint Count")
plt.ylabel("Issue")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(chart_folder / "top_issues_overall.png", dpi=300)
plt.close()

print("Saved: top_issues_overall.png")

# Chart 5: Timely response rate by bank
timely_pivot = timely_response.pivot(
    index="bank",
    columns="timely_response",
    values="count"
).fillna(0)

timely_pivot["total"] = timely_pivot.sum(axis=1)
timely_pivot["yes_rate"] = timely_pivot["Yes"] / timely_pivot["total"]

plt.figure(figsize=(8, 5))
plt.bar(timely_pivot.index, timely_pivot["yes_rate"])
plt.title("Timely Response Rate by Bank")
plt.xlabel("Bank")
plt.ylabel("Timely Response Rate")
plt.ylim(0, 1)
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(chart_folder / "timely_response_rate_by_bank.png", dpi=300)
plt.close()

print("Saved: timely_response_rate_by_bank.png")

print()
print("All charts saved successfully.")
print(f"Charts saved to: {chart_folder}")