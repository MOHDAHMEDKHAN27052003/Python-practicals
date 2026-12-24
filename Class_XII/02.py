import pandas as pd 
df = pd.DataFrame({ 
"Hours": [2, 3, None, 4, 5], 
"Score": [65, None, 78, 88, 92] 
}) 
print("Missing values:") 
print(df.isna().sum()) 
df["Hours"] = df["Hours"].fillna(df["Hours"].median()) 
df["Score"] = df["Score"].fillna(df["Score"].mean()) 
df.to_csv("cleaned_data.csv", index=False) 
print(df)