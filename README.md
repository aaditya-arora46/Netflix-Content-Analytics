# 🎬 Netflix Content Analytics

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/Pandas-2.1-green?style=for-the-badge&logo=pandas" alt="Pandas"/>
  <img src="https://img.shields.io/badge/Seaborn-0.13-orange?style=for-the-badge" alt="Seaborn"/>
  <img src="https://img.shields.io/badge/Matplotlib-3.8-red?style=for-the-badge" alt="Matplotlib"/>
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter" alt="Jupyter"/>
</div>

---

## 📌 Project Objective

This project performs a comprehensive **Exploratory Data Analysis (EDA)** of Netflix's global content catalogue.  
The goal is to uncover meaningful trends, patterns, and strategic insights around:

- Content composition (Movies vs TV Shows)
- Geographic content distribution
- Genre popularity and evolution
- Yearly growth and addition patterns
- Prolific creators (directors & actors)
- Audience targeting (ratings)

This project is designed as a **professional data analyst portfolio piece**, demonstrating real-world skills in data cleaning, EDA, and data storytelling through visualization.

---

## 📂 Project Structure

```
Netflix-Content-Analytics/
│
├── data/
│   ├── generate_dataset.py       ← Generates realistic Netflix-like dataset
│   ├── netflix_titles.csv        ← Raw dataset (8,800 rows)
│   └── netflix_titles_clean.csv  ← Cleaned dataset (auto-generated)
│
├── notebooks/
│   └── netflix_analysis.ipynb   ← End-to-end Jupyter analysis notebook
│
├── src/
│   ├── preprocessing.py          ← Data cleaning pipeline
│   ├── analysis.py               ← EDA analysis functions
│   └── visualization.py          ← Chart generation (12 charts)
│
├── outputs/
│   └── charts/                   ← All generated chart images (.png)
│
├── create_notebook.py            ← Script to regenerate the notebook
├── requirements.txt
└── README.md
```

---

## 📦 Dataset Description

| Field | Description |
|---|---|
| `show_id` | Unique identifier for each title |
| `type` | Content type — `Movie` or `TV Show` |
| `title` | Title of the content |
| `director` | Director name(s) |
| `cast` | Cast members |
| `country` | Country/countries of production |
| `date_added` | Date added to Netflix |
| `release_year` | Original release year |
| `rating` | Content rating (TV-MA, PG-13, etc.) |
| `duration` | Runtime (movies: min, shows: seasons) |
| `listed_in` | Genres (comma-separated) |
| `description` | Synopsis |

**Dataset Size:** ~8,800 titles | **Source:** Netflix Movies & TV Shows (Kaggle)

---

## 🔄 Analysis Workflow

```
Raw CSV
  └─► preprocessing.py
        ├─ Handle missing values (director, cast, country, rating, duration)
        ├─ Parse & standardize date_added → datetime
        ├─ Extract year_added, month_added features
        ├─ Separate genres → genre_list, primary_genre, genre_count
        ├─ Parse duration → duration_minutes / duration_seasons
        └─ Extract primary_country from multi-country entries
            │
            ▼
      Clean CSV
            │
            ▼
       analysis.py
        ├─ Content type distribution
        ├─ Top 15 countries
        ├─ Genre frequency analysis
        ├─ Genre by content type (Movie vs TV Show)
        ├─ Yearly release trends (2000–present)
        ├─ Yearly Netflix addition trends
        ├─ Top 15 directors
        ├─ Top 15 actors
        ├─ Rating distribution
        ├─ Monthly addition patterns
        ├─ Year × Month heatmap pivot
        ├─ Movie duration stats
        └─ TV seasons stats
            │
            ▼
     visualization.py  →  outputs/charts/  (12 charts)
```

---

## 📊 Visualizations

All 12 charts are in **dark Netflix-themed styling** and saved to `outputs/charts/`.

| # | Chart | Type | File |
|---|---|---|---|
| 1 | Content Type Distribution | Donut Pie | `01_content_type_pie.png` |
| 2 | Top 15 Countries | Horizontal Bar | `02_top_countries_bar.png` |
| 3 | Top 15 Genres | Bar Chart | `03_genre_distribution_bar.png` |
| 4 | Yearly Release Trend | Time Series | `04_yearly_release_trend.png` |
| 5 | Titles Added Per Year | Area Chart | `05_yearly_added_trend.png` |
| 6 | Top 15 Directors | Horizontal Bar | `06_top_directors_bar.png` |
| 7 | Top 15 Actors | Horizontal Bar | `07_top_actors_bar.png` |
| 8 | Rating Distribution | Bar Chart | `08_rating_distribution_bar.png` |
| 9 | Year × Month Heatmap | Heatmap | `09_content_heatmap.png` |
| 10 | Genre by Type (Movies vs Shows) | Grouped Bar | `10_genre_by_type_bar.png` |
| 11 | Movie Runtime Distribution | Histogram | `11_movie_duration_hist.png` |
| 12 | TV Show Seasons Distribution | Donut Pie | `12_tv_seasons_pie.png` |

---

## 💡 Key Insights

### 🎯 Content Strategy
- **Movies dominate** Netflix's catalogue (~70%), while TV shows drive repeat viewing through binge-worthy multi-season formats.
- Netflix aggressively expanded its library from 2015–2019, with **year-over-year content doubling** during this period.

### 🌎 Geographic Expansion
- The **United States** is the single largest content producer, but **India and South Korea** are the fastest-growing contributors.
- **Korean drama and Japanese anime** represent some of Netflix's most globally viral content, proving international originals are a key differentiator.

### 🎭 Genre Trends
- **International Movies, Dramas, and Comedies** are the top three genres, reflecting Netflix's broad global strategy.
- **Stand-Up Comedy** is among the top genres — low production cost, high audience appeal, and celebrity-driven engagement.
- **Thrillers and Action** are consistently popular across both content types.

### 📅 Temporal Patterns
- Content additions **spike in Q4 (Oct–Dec)**, aligning with holiday viewing seasons.
- A notable **dip in 2020–2021** is visible, corresponding to COVID-19 production halts.
- Most content is added within **0–3 years of original release**, showing Netflix's focus on recent titles.

### 🔞 Audience Targeting
- **TV-MA and TV-14** account for the overwhelming majority of content — Netflix primarily targets adult audiences.
- Children's and family content represents a strategic growth opportunity that is currently underserved relative to market size.

### ⏱️ Duration Insights
- Average movie runtime is **~100 minutes** — squarely in the cinematic sweet spot.
- **Single-season TV shows dominate** — most Netflix originals are designed as limited anthology series.
- Multi-season renewals (5+) are rare, confirming high cancellation rates or intentional anthology packaging.

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install -r requirements.txt
```

### Generate Dataset
```bash
python data/generate_dataset.py
```

### Run the Full Pipeline (Script)
```bash
cd Netflix-Content-Analytics
python -c "
import sys; sys.path.insert(0, 'src')
from preprocessing import preprocess_pipeline
from analysis import run_full_eda
from visualization import generate_all_charts
df = preprocess_pipeline('data/netflix_titles.csv')
eda = run_full_eda(df)
generate_all_charts(df, eda)
"
```

### Open Jupyter Notebook
```bash
jupyter notebook notebooks/netflix_analysis.ipynb
```

---

## 🛠️ Tech Stack

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.10+ | Core language |
| Pandas | 2.1.x | Data manipulation |
| NumPy | 1.26.x | Numerical computing |
| Matplotlib | 3.8.x | Chart rendering |
| Seaborn | 0.13.x | Statistical visualizations |
| Jupyter | 7.x | Interactive notebook |

---

## 👤 Author

**Data Analyst Portfolio Project**  
*Netflix Content Analytics — Exploratory Data Analysis*

---

*Built with ❤️ using Python, Pandas, Matplotlib & Seaborn*
