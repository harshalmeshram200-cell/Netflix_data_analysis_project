import pandas as pd 
# Step-1 : Load the cleaned dataset 
df = pd.read_csv("netflix_cleaned.csv")
# Step-2: Count Movies and TV Shows
content_counts = df["type"].value_counts()
print("\n MOVIES vs TV SHOWS")
print(content_counts)

# Step-3: Calculate percentage
content_percentage = df["type"].value_counts(normalize=True)*100
print("\n CONTENT TYPE PERCENTAGE :")
print(content_percentage.round(2))

# TOP 10 COUNTRIES:
# EDA 2: Top 10 Countries

# Split countries
country_data = df["country"].dropna().str.split(",")

# Convert into individual rows
country_list = country_data.explode()

# Remove extra spaces
country_list = country_list.str.strip()

# Remove Unknown and empty values
country_list = country_list[
    (country_list != "Unknown") &
    (country_list != "")
]

# Count countries
top_countries = country_list.value_counts().head(10)

print("\nTOP 10 COUNTRIES:")
print(top_countries)




# EDA 3: Top 10 Genres

# Split multiple genres
genre_data = df["listed_in"].dropna().str.split(",")

# Convert genres into individual rows
genre_list = genre_data.explode()

# Remove extra spaces
genre_list = genre_list.str.strip()

# Count each genre
top_genres = genre_list.value_counts().head(10)

print("\nTOP 10 GENRES:")
print(top_genres)



# EDA 4: Content Release Year Analysis

# Count titles by release year
release_year_counts = (
    df["release_year"].value_counts().sort_index()
)

# Find top 10 release years
top_release_years = (
    df["release_year"].value_counts().head(10)
)

print("\nTOP 10 RELEASE YEARS:")
print(top_release_years)

# Find year with maximum content
most_common_year = df["release_year"].mode()[0]

print("\nYEAR WITH MOST CONTENT:")
print(most_common_year)

print(
    "Number of titles:",
    df["release_year"].value_counts().max()
)





# EDA 5: Content Rating Analysis

# Remove Unknown ratings
rating_data = df[df["rating"] != "Unknown"]

# Count ratings
rating_counts = rating_data["rating"].value_counts()

# Find top 10 ratings
top_ratings = rating_counts.head(10)

print("\nTOP 10 CONTENT RATINGS:")
print(top_ratings)

# Most common rating
most_common_rating = rating_counts.idxmax()

print("\nMOST COMMON RATING:")
print(most_common_rating)

print(
    "Number of titles:",
    rating_counts.max()
)




# EDA 6: Netflix Content Addition Trend

# Convert date_added into datetime
df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

# Remove records with missing dates
date_data = df.dropna(subset=["date_added"]).copy()

# Extract year
date_data["added_year"] = date_data["date_added"].dt.year

# Extract month
date_data["added_month"] = date_data["date_added"].dt.month_name()

# Count content added by year
yearly_additions = date_data["added_year"].value_counts().sort_index()

print("\nCONTENT ADDED BY YEAR:")
print(yearly_additions)

# Find year with maximum additions
print("\nYEAR WITH MAXIMUM CONTENT ADDITIONS:")
print(yearly_additions.idxmax())
print("Total titles:", yearly_additions.max())

# Count content added by month
monthly_additions = (
    date_data["date_added"].dt.month.value_counts().sort_index()
)

print("\nCONTENT ADDED BY MONTH:")
print(monthly_additions)
