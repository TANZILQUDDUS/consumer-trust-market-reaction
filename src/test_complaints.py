import pandas as pd
from pathlib import Path

file_path = Path("data/raw/jpm_complaints.csv")

complaints = pd.read_csv(file_path)

print("File loaded successfully.")
print("Rows:", complaints.shape[0])
print("Columns:", complaints.shape[1])
print()
print("Column names:")
print(complaints.columns.tolist())
print()
print("First 5 rows:")
print(complaints.head())