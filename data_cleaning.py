# ==========================================
# TASK 1: NETFLIX DATA CLEANING & PREPARATION
# ==========================================

# Import required libraries
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("Dataset.csv")

# Display first five records
print("\n----- FIRST FIVE RECORDS -----")
print(df.head())

# Dataset dimensions
print("\n----- DATASET SHAPE -----")
print("Rows and Columns:", df.shape)

# Dataset information
print("\n----- DATASET INFORMATION -----")
df.info()

# Check missing values
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# Check duplicate records
print("\n----- DUPLICATE RECORDS -----")
print("Total Duplicates:", df.duplicated().sum())

# Statistical summary
print("\n----- DATASET SUMMARY -----")
print(df.describe(include="all"))

# ==========================================
# DATA QUALITY INVESTIGATION
# ==========================================

# 1. Check placeholder values
print("\n----- PLACEHOLDER VALUES -----")

for column in df.columns:
    count = df[column].astype(str).str.strip().str.lower().isin(
        ["not given", "unknown", "n/a", "na", ""]
    ).sum()

    if count > 0:
        print(f"{column}: {count}")

# 2. Check unique content types
print("\n----- CONTENT TYPES -----")
print(df["type"].value_counts())

# 3. Check unique ratings
print("\n----- RATINGS -----")
print(df["rating"].value_counts())

# 4. Check country values
print("\n----- TOP 15 COUNTRIES -----")
print(df["country"].value_counts().head(15))

# 5. Check leading/trailing spaces
print("\n----- WHITESPACE CHECK -----")

for column in df.select_dtypes(include="object").columns:
    count = df[column].ne(df[column].str.strip()).sum()
    print(f"{column}: {count}")

# 6. Check repeated titles
print("\n----- REPEATED TITLES -----")
print("Repeated titles:", df["title"].duplicated().sum())

# ==========================================
# INVESTIGATE AFFECTED RECORDS
# ==========================================

print("\n----- RECORDS WITH MISSING DIRECTORS -----")
print(df[df["director"].str.strip().str.lower() == "not given"]
      [["show_id", "title", "director"]].head(10))

print("\n----- RECORDS WITH MISSING COUNTRIES -----")
print(df[df["country"].str.strip().str.lower() == "not given"]
      [["show_id", "title", "country"]].head(10))

print("\n----- RECORDS WITH PLACEHOLDER TITLES -----")
print(df[df["title"].str.strip().str.lower().isin(
    ["not given", "unknown", "n/a", "na", ""]
)])

print("\n----- TITLES WITH EXTRA SPACES -----")
print(df[df["title"] != df["title"].str.strip()]
      [["show_id", "title"]])

print("\n----- REPEATED TITLE DETAILS -----")
print(df[df["title"].duplicated(keep=False)]
      [["show_id", "type", "title", "release_year"]]
      .sort_values("title"))


# ==========================================
# TASK 1: ACTUAL DATA CLEANING
# ==========================================

# Create a copy of the original dataset
cleaned_df = df.copy()

# 1. Remove unnecessary spaces from text columns
text_columns = cleaned_df.select_dtypes(include="object").columns

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].str.strip()

print("\nWhitespace removed successfully!")

# 2. Replace placeholder values with missing values
cleaned_df.replace(
    ["Not Given", "Unknown", "N/A", "NA", ""],
    np.nan,
    inplace=True
)

print("Placeholder values handled!")

# 3. Standardize Type column
cleaned_df["type"] = cleaned_df["type"].str.strip().str.title()

# 4. Standardize Rating column
cleaned_df["rating"] = cleaned_df["rating"].str.strip().str.upper()

# 5. Convert date_added into datetime format
cleaned_df["date_added"] = pd.to_datetime(
    cleaned_df["date_added"],
    errors="coerce"
)

print("Date conversion completed!")

# 6. Check duplicate records again
print("\n----- DUPLICATE CHECK AFTER CLEANING -----")
print("Duplicates:", cleaned_df.duplicated().sum())

# 7. Check missing values after cleaning
print("\n----- MISSING VALUES AFTER CLEANING -----")
print(cleaned_df.isnull().sum())

# 8. Check final dataset dimensions
print("\n----- FINAL DATASET SHAPE -----")
print(cleaned_df.shape)

# 9. Export cleaned dataset
cleaned_df.to_csv("Netflix_Cleaned.csv", index=False)

print("\nCleaned dataset exported successfully!")

# Investigate missing titles
print("\n--- RECORD WITH MISSING TITLE ---")
print(df[df["title"].isna()])

print("\n--- TITLE PLACEHOLDER CHECK ---")
print("Missing titles:", df["title"].isna().sum())
print("Unknown titles:", (df["title"] == "Unknown").sum())
print("Blank titles:", (df["title"].str.strip() == "").sum())