import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
file_path = "superstore cleaned2.xlsx"
df = pd.read_excel("superstore cleaned2.xlsx")
print(df.head())
print("Shape:", df.shape)
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.columns)
df.info()
print(df.describe())
print(df.head())
print(df.tail())
# Count missing values
print(df.isnull().sum())

# Total missing values
print("Total missing values:",
      df.isnull().sum().sum())
# Fill missing numerical values with median
num_cols = df.select_dtypes(
    include=np.number
).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Fill missing categorical values with mode
cat_cols = df.select_dtypes(
    include="object"
).columns

for col in cat_cols:
    if df[col].isnull().any():
        df[col] = df[col].fillna(
            df[col].mode()[0]
        )
        # Check duplicates
print("Duplicates before cleaning:",
      df.duplicated().sum())

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Check again
print("Duplicates after cleaning:",
      df.duplicated().sum())
# Remove leading and trailing spaces
for col in df.select_dtypes(
    include="object"
).columns:

    df[col] = df[col].str.strip()

print("Spaces removed successfully")
# Convert Order Date
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

# Convert Ship Date
df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

print(df[["Order Date", "Ship Date"]].dtypes)
# Convert postal code to string
df["Postal Code"] = (
    df["Postal Code"]
    .astype("Int64")
    .astype("string")
    .str.zfill(5)
)

print(df["Postal Code"].head())
# Check numerical columns
print(df[
    ["Sales", "Quantity", "Discount", "Profit"]
].describe())
# Sales should be positive
print("Invalid Sales:",
      (df["Sales"] <= 0).sum())

# Quantity should be positive
print("Invalid Quantity:",
      (df["Quantity"] <= 0).sum())

# Discount should be between 0 and 1
print("Invalid Discount:",
      ((df["Discount"] < 0) |
       (df["Discount"] > 1)).sum())
# Check whether shipping date is before order date
invalid_dates = df[
    df["Ship Date"] < df["Order Date"]
]

print("Invalid date records:",
      len(invalid_dates))
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print(df["Shipping Days"].describe())
print("Final Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nCleaned Data:")
print(df.head())
output_file = "Superstore_Final_Cleaned.xlsx"

df.to_excel(
    output_file,
    index=False
)

print("Data cleaning completed successfully!")

print("File saved as:", output_file)
df.to_csv(
    "Superstore_Final_Cleaned.csv",
    index=False
)