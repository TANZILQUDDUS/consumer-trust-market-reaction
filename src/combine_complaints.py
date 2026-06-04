import pandas as pd
from pathlib import Path

files = {
    "JPMorgan Chase": "data/raw/jpm_complaints.csv",
    "Bank of America": "data/raw/bac_complaints.csv",
    "Wells Fargo": "data/raw/wfc_complaints.csv"
}

complaint_frames = []

for company_name, file_path in files.items():
    print(f"Reading {company_name} complaints...")

    df = pd.read_csv(file_path)

    # Add a clean company label so we can compare banks later
    df["bank"] = company_name

    complaint_frames.append(df)

complaints = pd.concat(complaint_frames, ignore_index=True)

# Clean column names
complaints.columns = (
    complaints.columns
    .str.lower()
    .str.strip()
    .str.replace(" ", "_")
    .str.replace("-", "_")
    .str.replace("?", "", regex=False)
)

# Convert date columns
complaints["date_received"] = pd.to_datetime(
    complaints["date_received"],
    errors="coerce"
)

complaints["date_sent_to_company"] = pd.to_datetime(
    complaints["date_sent_to_company"],
    errors="coerce"
)

# Create time variables
complaints["year"] = complaints["date_received"].dt.year
complaints["month"] = complaints["date_received"].dt.to_period("M").astype(str)

# Save combined file
output_path = Path("data/cleaned/combined_complaints.csv")
complaints.to_csv(output_path, index=False)

print("Combined complaint data saved successfully.")
print(f"Saved to: {output_path}")
print("Rows:", complaints.shape[0])
print("Columns:", complaints.shape[1])
print()
print("Banks included:")
print(complaints["bank"].value_counts())
print()
print("Column names:")
print(complaints.columns.tolist())