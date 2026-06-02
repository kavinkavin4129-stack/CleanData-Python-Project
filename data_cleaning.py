import pandas as pd

df = pd.read_csv("dirty_data.csv")

df = df.drop_duplicates()
df["Name"] = df["Name"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].median())
df.loc[df["Age"] > 100, "Age"] = df["Age"].median()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")

df.to_csv("cleaned_data.csv", index=False)

print("Data cleaning completed!")
