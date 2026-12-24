import pandas as pd

# Create DataFrame
data = {
    "Student": ["Asha", "Kabir", "Meera", "Dev"],
    "Hours": [2, 3, 1, 4],
    "Score": [70, 88, 65, 92]
}
df = pd.DataFrame(data)

print("=== Full DataFrame ===")
print(df)

print("\n=== First 5 Rows (head) ===")
print(df.head())

print("\n=== Mean Score ===")
print(df["Score"].mean())

print("\n=== Summary Statistics (describe) ===")
print(df.describe())

# Add a new student record
df.loc[len(df)] = ["Riya", 5, 85]

print("=== Updated DataFrame ===")
print(df)
print("\n=== Updated describe() ===")
print(df.describe())