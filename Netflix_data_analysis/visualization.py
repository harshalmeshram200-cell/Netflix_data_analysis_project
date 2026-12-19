import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------
# 1. LOAD CLEANED DATASET
# -----------------------------------

df = pd.read_csv("netflix_cleaned.csv")

# Set visualization style
sns.set_style("whitegrid")

print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)


# -----------------------------------
# 2. MOVIES VS TV SHOWS
# -----------------------------------

plt.figure(figsize=(8, 6))

content_type = df["type"].value_counts()

plt.pie(
    content_type,
    labels=content_type.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.05, 0),
    shadow=True
)

plt.title("Movies vs TV Shows Distribution")
plt.savefig("content_type.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# 3. TOP 10 COUNTRIES
# -----------------------------------

country_data = df["country"].dropna().str.split(",")
country_list = country_data.explode().str.strip()

country_list = country_list[
    (country_list != "Unknown") & (country_list != "")
]

top_countries = country_list.value_counts().head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.savefig("top_countries.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# 4. TOP 10 GENRES
# -----------------------------------

genre_data = df["listed_in"].dropna().str.split(",")
genre_list = genre_data.explode().str.strip()

top_genres = genre_list.value_counts().head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.savefig("top_genres.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# 5. CONTENT RELEASE YEAR TREND
# -----------------------------------

release_year = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))

plt.plot(
    release_year.index,
    release_year.values,
    marker="o"
)

plt.title("Netflix Content Release Year Trend")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.savefig("release_year_trend.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# 6. CONTENT ADDED BY YEAR
# -----------------------------------

df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

date_data = df.dropna(subset=["date_added"]).copy()

date_data["added_year"] = date_data["date_added"].dt.year

yearly_additions = date_data["added_year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))

sns.barplot(
    x=yearly_additions.index,
    y=yearly_additions.values
)

plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")

plt.savefig("content_added_by_year.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# 7. CONTENT RATINGS
# -----------------------------------

rating_data = df[df["rating"] != "Unknown"]

rating_counts = rating_data["rating"].value_counts().head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=rating_counts.values,
    y=rating_counts.index
)

plt.title("Top 10 Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")

plt.savefig("content_ratings.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# 8. CONTENT ADDED BY MONTH
# -----------------------------------

monthly_additions = (
    date_data["date_added"]
    .dt.month
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=monthly_additions.index,
    y=monthly_additions.values
)

plt.title("Netflix Content Added by Month")
plt.xlabel("Month Number")
plt.ylabel("Number of Titles")

plt.savefig("content_added_by_month.png", bbox_inches="tight")
plt.show()


# -----------------------------------
# PROJECT COMPLETION MESSAGE
# -----------------------------------

print("\nAll visualizations generated successfully!")

print("\nGenerated Files:")
print("1. content_type.png")
print("2. top_countries.png")
print("3. top_genres.png")
print("4. release_year_trend.png")
print("5. content_added_by_year.png")
print("6. content_ratings.png")
print("7. content_added_by_month.png")

