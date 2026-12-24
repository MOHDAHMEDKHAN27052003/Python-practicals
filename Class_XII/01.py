import pandas as pd

# Load the CSV file into a DataFrame
df = pd.read_csv("study_data.csv")

# Inspect the structure
print(df.head())                 # first 5 rows
print("Shape:", df.shape)        # (rows, columns)
print("Columns:", list(df.columns))
print(df.info())                 # dtypes, non-null counts, memory