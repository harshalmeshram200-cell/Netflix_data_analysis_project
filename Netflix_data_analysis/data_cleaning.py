import numpy as np 
import pandas as pd 

# Step-1 : Load the Netflix dataset
df = pd.read_csv("netflix_titles.csv")

#Step-2 : Display first 5 rows
print("First 5 rows :")
print(df.head(5))

# Step-3 : Dataset diamensions
print("\nDataset Diamensions :")
print(df.shape)

#Step-4 :Column information
print("\n Column Shape :")
print(df.info())

# Step-5 : Missing values
print("\n Missing Values:")
print(df.isnull().sum())

# Step-6: Duplicate values 
print("\n Duplicate Values :")
print(df.duplicated().sum())

# Step-7 : Statistical summary
print("\n Statistatical Summary :")
print(df.describe(include="all"))


# STEP 8: Content Type Distribution
print("\nCONTENT TYPE DISTRIBUTION:")
print(df["type"].value_counts())

# STEP 9: Rating Distribution
print("\nRATING DISTRIBUTION:")
print(df["rating"].value_counts())

# STEP 10: Release Year Range
print("\nRELEASE YEAR RANGE:")
print("Oldest year:", df["release_year"].min())
print("Latest year:", df["release_year"].max())

# STEP 11: Missing Value Percentage
print("\nMISSING VALUE PERCENTAGE:")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage.round(2))

# STEP 12: Unique Values
print("\nUNIQUE VALUES IN EACH COLUMN:")
print(df.nunique())


# STEP 13: Identify Incorrect Rating Entries

print("\nINCORRECT RATING ENTRIES:")

incorrect_ratings = df[
    df["rating"].str.contains(r"^\d+\s+min$", na=False)
]

print(
    incorrect_ratings[
        ["title", "type", "rating", "duration"]
    ]
)

print("\nTOTAL INCORRECT RATING ENTRIES:")
print(len(incorrect_ratings))




# STEP 14: Fix Incorrect Rating and Duration Values

incorrect_ratings = df[
    df["rating"].str.contains(r"^\d+\s+min$", na=False)
].copy()

# Move incorrect rating values into duration
df.loc[incorrect_ratings.index, "duration"] = (
    incorrect_ratings["rating"]
)

# Set incorrect ratings to missing
df.loc[incorrect_ratings.index, "rating"] = np.nan

print("\nAFTER CORRECTION:")

print(
    df.loc[
        incorrect_ratings.index,
        ["title", "rating", "duration"]
    ]
)




# STEP 15: Handle Missing Values

# Fill missing text values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Unknown")
df["duration"] = df["duration"].fillna("Unknown")

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# Display remaining missing values
print("\nTOTAL REMAINING MISSING VALUES:")
print(df.isnull().sum().sum())





# STEP 16: Convert date_added into datetime format


# STEP 16: Correct Date Conversion

# Remove extra spaces from date values
df["date_added"] = df["date_added"].str.strip()

# Convert dates using mixed date formats
df["date_added"] = pd.to_datetime(
    df["date_added"],
    format="mixed",
    errors="coerce"
)

# Verify conversion
print("\nDATE COLUMN DATA TYPE:")
print(df["date_added"].dtype)

print("\nMISSING DATES AFTER CONVERSION:")
print(df["date_added"].isnull().sum())

print("\nSAMPLE DATE VALUES:")
print(df["date_added"].head(10))



# STEP 17: Save Cleaned Dataset

df.to_csv("netflix_cleaned.csv", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")

# Final dataset information
print("\nFINAL DATASET SHAPE:")
print(df.shape)

print("\nFINAL DATASET COLUMNS:")
print(df.columns.tolist())
