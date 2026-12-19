import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Netflix Data Analysis Dashboard",
    page_icon="🎬",
    layout="wide"
)

# ---------------------------------------
# 2. LOAD DATASET
# ---------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("netflix_cleaned.csv")

    data["date_added"] = pd.to_datetime(
        data["date_added"],
        errors="coerce"
    )

    return data


df = load_data()

# ---------------------------------------
# 3. DASHBOARD TITLE
# ---------------------------------------

st.title("🎬 Netflix Data Analysis Dashboard")

st.markdown(
    "### Explore Netflix Movies and TV Shows"
)

st.markdown(
    "An interactive dashboard to analyze Netflix content, "
    "countries, genres, ratings and release trends."
)

st.divider()

# ---------------------------------------
# 4. SIDEBAR FILTERS
# ---------------------------------------

st.sidebar.header("Dashboard Filters")

content_types = ["All"] + sorted(df["type"].dropna().unique().tolist())

selected_type = st.sidebar.selectbox(
    "Select Content Type",
    content_types
)

countries = (
    df["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

countries = sorted(
    countries[
        (countries != "Unknown") & (countries != "")
    ].unique().tolist()
)

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + countries
)

ratings = sorted(
    df.loc[df["rating"] != "Unknown", "rating"]
    .dropna()
    .unique()
    .tolist()
)

selected_rating = st.sidebar.selectbox(
    "Select Rating",
    ["All"] + ratings
)

# ---------------------------------------
# 5. APPLY FILTERS
# ---------------------------------------

filtered_df = df.copy()

if selected_type != "All":
    filtered_df = filtered_df[
        filtered_df["type"] == selected_type
    ]

if selected_country != "All":
    filtered_df = filtered_df[
        filtered_df["country"]
        .fillna("")
        .str.split(",")
        .apply(
            lambda country_list:
            selected_country in [
                country.strip() for country in country_list
            ]
        )
    ]

if selected_rating != "All":
    filtered_df = filtered_df[
        filtered_df["rating"] == selected_rating
    ]

# ---------------------------------------
# 6. KEY PERFORMANCE INDICATORS
# ---------------------------------------

st.subheader("📊 Key Statistics")

col1, col2, col3, col4 = st.columns(4)

total_titles = len(filtered_df)

total_movies = (
    filtered_df["type"] == "Movie"
).sum()

total_tv_shows = (
    filtered_df["type"] == "TV Show"
).sum()

total_countries = (
    filtered_df["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

total_countries = total_countries[
    (total_countries != "Unknown") &
    (total_countries != "")
].nunique()

col1.metric("Total Titles", f"{total_titles:,}")
col2.metric("Movies", f"{total_movies:,}")
col3.metric("TV Shows", f"{total_tv_shows:,}")
col4.metric("Countries", f"{total_countries:,}")

st.divider()

# ---------------------------------------
# 7. MOVIES VS TV SHOWS
# ---------------------------------------

st.subheader("🎥 Content Type Distribution")

if not filtered_df.empty:

    content_data = filtered_df["type"].value_counts().reset_index()

    content_data.columns = ["Content Type", "Count"]

    fig1 = px.pie(
        content_data,
        names="Content Type",
        values="Count",
        title="Movies vs TV Shows",
        hole=0.4
    )

    st.plotly_chart(fig1, use_container_width=True)

else:
    st.warning("No data available for the selected filters.")

st.divider()

# ---------------------------------------
# 8. TOP COUNTRIES
# ---------------------------------------

st.subheader("🌍 Top 10 Countries")

country_data = (
    filtered_df["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

country_data = country_data[
    (country_data != "Unknown") &
    (country_data != "")
]

top_countries = country_data.value_counts().head(10)

if not top_countries.empty:

    fig2 = px.bar(
        x=top_countries.values,
        y=top_countries.index,
        orientation="h",
        labels={
            "x": "Number of Titles",
            "y": "Country"
        },
        title="Top 10 Countries Producing Content"
    )

    st.plotly_chart(fig2, use_container_width=True)

else:
    st.info("No country data available.")

st.divider()

# ---------------------------------------
# 9. TOP GENRES
# ---------------------------------------

st.subheader("🎭 Top 10 Genres")

genre_data = (
    filtered_df["listed_in"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

top_genres = genre_data.value_counts().head(10)

if not top_genres.empty:

    fig3 = px.bar(
        x=top_genres.values,
        y=top_genres.index,
        orientation="h",
        labels={
            "x": "Number of Titles",
            "y": "Genre"
        },
        title="Most Popular Netflix Genres"
    )

    st.plotly_chart(fig3, use_container_width=True)

else:
    st.info("No genre data available.")

st.divider()

# ---------------------------------------
# 10. RELEASE YEAR TREND
# ---------------------------------------

st.subheader("📅 Content Release Year Trend")

release_data = (
    filtered_df["release_year"]
    .value_counts()
    .sort_index()
)

fig4 = px.line(
    x=release_data.index,
    y=release_data.values,
    markers=True,
    labels={
        "x": "Release Year",
        "y": "Number of Titles"
    },
    title="Netflix Content by Release Year"
)

st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ---------------------------------------
# 11. CONTENT ADDED BY YEAR
# ---------------------------------------

st.subheader("📈 Netflix Content Added by Year")

added_data = filtered_df.dropna(
    subset=["date_added"]
).copy()

added_data["Added Year"] = (
    added_data["date_added"].dt.year
)

yearly_data = (
    added_data["Added Year"]
    .value_counts()
    .sort_index()
)

fig5 = px.bar(
    x=yearly_data.index,
    y=yearly_data.values,
    labels={
        "x": "Year",
        "y": "Number of Titles"
    },
    title="Content Added to Netflix by Year"
)

st.plotly_chart(fig5, use_container_width=True)

st.divider()

# ---------------------------------------
# 12. CONTENT RATINGS
# ---------------------------------------

st.subheader("🔞 Content Ratings Distribution")

rating_data = filtered_df[
    filtered_df["rating"] != "Unknown"
]

rating_counts = (
    rating_data["rating"]
    .value_counts()
    .head(10)
)

if not rating_counts.empty:

    fig6 = px.bar(
        x=rating_counts.values,
        y=rating_counts.index,
        orientation="h",
        labels={
            "x": "Number of Titles",
            "y": "Rating"
        },
        title="Top 10 Content Ratings"
    )

    st.plotly_chart(fig6, use_container_width=True)

else:
    st.info("No rating data available.")

st.divider()

# ---------------------------------------
# 13. RAW DATA TABLE
# ---------------------------------------

st.subheader("📋 Netflix Dataset")

st.write(
    f"Showing {len(filtered_df):,} records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ---------------------------------------
# 14. DOWNLOAD FILTERED DATA
# ---------------------------------------

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv_data,
    file_name="netflix_filtered_data.csv",
    mime="text/csv"
)

# ---------------------------------------
# 15. FOOTER
# ---------------------------------------

st.divider()

st.markdown(
    "Developed using Python, Pandas, Plotly and Streamlit"
)

st.caption("Netflix Data Analysis Project")




# # Temporary code to verify Downloaded CSV 

# st.write("original dataset shape :",df.shape)
# st.write("Filtered Dataset shape :",filtered_df.shape)
# st.write("Downloaded Dataset shape :",
#          pd.read_csv("netflix_cleaned.csv"))



# Command to run the streamlit app
# python -m streamlit run app.py



