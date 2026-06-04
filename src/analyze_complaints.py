import pandas as pd
from pathlib import Path

# Load combined complaint data
complaints = pd.read_csv("data/cleaned/combined_complaints.csv")

print("Complaint data loaded successfully.")
print("Rows:", complaints.shape[0])
print("Columns:", complaints.shape[1])
print()

# Create output folder for analysis tables
output_folder = Path("data/cleaned/analysis_outputs")
output_folder.mkdir(parents=True, exist_ok=True)

# 1. Total complaints by bank
complaints_by_bank = (
    complaints["bank"]
    .value_counts()
    .reset_index()
)

complaints_by_bank.columns = ["bank", "complaint_count"]

complaints_by_bank.to_csv(
    output_folder / "complaints_by_bank.csv",
    index=False
)

print("Complaints by bank:")
print(complaints_by_bank)
print()

# 2. Complaints by year and bank
complaints_by_year = (
    complaints
    .groupby(["bank", "year"])
    .size()
    .reset_index(name="complaint_count")
    .sort_values(["bank", "year"])
)

complaints_by_year.to_csv(
    output_folder / "complaints_by_year.csv",
    index=False
)

print("Complaints by year:")
print(complaints_by_year.head(20))
print()

# 3. Top products by bank
top_products = (
    complaints
    .groupby(["bank", "product"])
    .size()
    .reset_index(name="complaint_count")
    .sort_values(["bank", "complaint_count"], ascending=[True, False])
)

top_products_top10 = top_products.groupby("bank").head(10)

top_products_top10.to_csv(
    output_folder / "top_products_by_bank.csv",
    index=False
)

print("Top products by bank:")
print(top_products_top10)
print()

# 4. Top issues by bank
top_issues = (
    complaints
    .groupby(["bank", "issue"])
    .size()
    .reset_index(name="complaint_count")
    .sort_values(["bank", "complaint_count"], ascending=[True, False])
)

top_issues_top10 = top_issues.groupby("bank").head(10)

top_issues_top10.to_csv(
    output_folder / "top_issues_by_bank.csv",
    index=False
)

print("Top issues by bank:")
print(top_issues_top10)
print()

# 5. Timely response rate by bank
timely_response = (
    complaints
    .groupby(["bank", "timely_response"])
    .size()
    .reset_index(name="count")
)

timely_response.to_csv(
    output_folder / "timely_response_by_bank.csv",
    index=False
)

print("Timely response by bank:")
print(timely_response)
print()

print("Analysis tables saved successfully.")
print(f"Saved to: {output_folder}")