# 🎬 Netflix Data Analysis Dashboard

## 📌 Project Overview

This project performs Exploratory Data Analysis (EDA) and visualization on Netflix Movies and TV Shows data.

It includes an interactive Streamlit dashboard that allows users to explore Netflix content through filters, visualizations, key statistics, and dataset downloads.

## 🎯 Project Objectives

- Analyze Movies and TV Shows distribution.
- Identify top countries producing Netflix content.
- Explore popular genres and content ratings.
- Analyze content release trends.
- Study Netflix content addition trends.
- Build an interactive dashboard for data exploration.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## 📂 Project Structure

```text
Netflix_data_analysis/
│
├── netflix_titles.csv
├── netflix_cleaned.csv
├── data_cleaning.py
├── eda.py
├── visualization.py
├── app.py
├── README.md
│
├── content_type.png
├── top_countries.png
├── top_genres.png
├── release_year_trend.png
├── content_added_by_year.png
├── content_ratings.png
└── content_added_by_month.png
```

## 📊 Key Findings

- Total records analyzed: 8,807
- Movies: 6,131 (69.62%)
- TV Shows: 2,676 (30.38%)
- Top content-producing country: United States
- Most common genre: International Movies
- Most frequent release year: 2018
- Most common content rating: TV-MA
- Maximum content added in a year: 2019

## ✨ Dashboard Features

- Interactive content type filter
- Country filter
- Content rating filter
- Dynamic KPI statistics
- Interactive charts
- Netflix dataset exploration
- Download filtered dataset as CSV

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Netflix_data_analysis
```

### 3. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

## 👨‍💻 Author

Harshal P. Meshram

B.Tech – Artificial Intelligence & Data Science

## 📌 Project Status

Completed – Data Cleaning, Exploratory Data Analysis, Data Visualization, and Interactive Streamlit Dashboard.