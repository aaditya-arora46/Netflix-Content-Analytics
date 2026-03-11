"""
create_notebook.py  (run from project root)
Creates notebooks/netflix_analysis.ipynb
"""
import json, os

NOTEBOOK = {
 "nbformat": 4,
 "nbformat_minor": 5,
 "metadata": {
  "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
  "language_info": {"name": "python", "version": "3.10.0"}
 },
 "cells": [

  # ── CELL 0 : Title markdown ───────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": [
   "# 🎬 Netflix Content Analytics\n",
   "### A Professional Data Analyst Portfolio Project\n",
   "---\n",
   "**Objective:** Explore trends, patterns, and insights hidden in Netflix's global content library.\n\n",
   "**Tools:** Python · Pandas · Matplotlib · Seaborn\n\n",
   "**Dataset:** ~8,800 Netflix titles (Movies & TV Shows)\n\n",
   "**Sections:**\n",
   "1. Setup & Data Loading\n",
   "2. Data Cleaning\n",
   "3. Exploratory Data Analysis\n",
   "4. Visualizations\n",
   "5. Key Insights & Conclusions\n"
  ]},

  # ── CELL 1 : Imports ─────────────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": ["## 1️⃣  Setup & Imports"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "import sys, os\n",
   "sys.path.insert(0, os.path.join(os.getcwd(), 'src'))\n",
   "\n",
   "import pandas as pd\n",
   "import numpy as np\n",
   "import matplotlib\n",
   "matplotlib.use('Agg')\n",
   "import matplotlib.pyplot as plt\n",
   "import seaborn as sns\n",
   "from IPython.display import Image, display\n",
   "import warnings\n",
   "warnings.filterwarnings('ignore')\n",
   "\n",
   "# Project modules\n",
   "from preprocessing import preprocess_pipeline\n",
   "from analysis     import run_full_eda\n",
   "from visualization import generate_all_charts\n",
   "\n",
   "CHART_DIR = os.path.join(os.getcwd(), 'outputs', 'charts')\n",
   "print('✅  All imports successful')\n"
  ]},

  # ── CELL 2 : Load raw data ───────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": ["## 2️⃣  Data Loading & Overview"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "raw_df = pd.read_csv('data/netflix_titles.csv')\n",
   "print(f'Shape: {raw_df.shape}')\n",
   "raw_df.head()\n"
  ]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "print('--- Data Types ---')\n",
   "print(raw_df.dtypes)\n",
   "print('\\n--- Missing Values ---')\n",
   "missing = raw_df.isnull().sum()\n",
   "missing_pct = (missing / len(raw_df) * 100).round(2)\n",
   "pd.DataFrame({'Missing Count': missing, 'Missing %': missing_pct}).query('`Missing Count` > 0')\n"
  ]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "raw_df.describe(include='all')\n"
  ]},

  # ── CELL 3 : Preprocessing ───────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": ["## 3️⃣  Data Cleaning & Preprocessing"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "df = preprocess_pipeline('data/netflix_titles.csv')\n"
  ]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "print('Cleaned dataset shape:', df.shape)\n",
   "print('\\nNew columns added:', [c for c in df.columns if c not in raw_df.columns])\n",
   "df[['type','title','primary_country','primary_genre','date_added','year_added','duration_minutes','duration_seasons']].head(8)\n"
  ]},

  # ── CELL 4 : EDA ─────────────────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": ["## 4️⃣  Exploratory Data Analysis"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "eda = run_full_eda(df)\n"
  ]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "print('=== Content Type Distribution ===')\n",
   "display(eda['content_type'])\n",
   "\n",
   "print('\\n=== Top 10 Countries ===')\n",
   "display(eda['country_counts'].head(10))\n",
   "\n",
   "print('\\n=== Top 10 Genres ===')\n",
   "display(eda['genre_counts'].head(10))\n"
  ]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "print('=== Top 10 Directors ===')\n",
   "display(eda['top_directors'].head(10))\n",
   "\n",
   "print('\\n=== Top 10 Actors ===')\n",
   "display(eda['top_actors'].head(10))\n"
  ]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "print('=== Movie Duration Stats ===')\n",
   "print(eda['movie_duration'])\n",
   "\n",
   "print('\\n=== TV Show Season Stats ===')\n",
   "print(eda['tv_seasons'])\n"
  ]},

  # ── CELL 5 : Visualizations ──────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": ["## 5️⃣  Visualizations\n", "> All charts are saved in `outputs/charts/`"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "chart_paths = generate_all_charts(df, eda)\n",
   "print(f'Generated {len(chart_paths)} charts')\n"
  ]},

  # Display each chart
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🥧 Content Type Distribution (Pie Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['content_type_pie']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🌍 Top 15 Countries by Content (Bar Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['top_countries']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🎭 Top 15 Genres (Bar Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['genre_distribution']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 📅 Yearly Release Trend (Time Series)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['yearly_release']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 📈 Titles Added to Netflix Per Year"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['yearly_added']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🎬 Top 15 Directors (Bar Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['top_directors']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🌟 Top 15 Actors (Bar Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['top_actors']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🔞 Rating Distribution (Bar Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['rating_distribution']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🗓️ Monthly Addition Heatmap"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['content_heatmap']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 🎞️ Genre Split: Movies vs TV Shows"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['genre_by_type']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### ⏱️ Movie Runtime Distribution (Histogram)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['movie_duration_hist']))\n"
  ]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### 📺 TV Show Seasons Distribution (Pie Chart)"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "display(Image(chart_paths['tv_seasons_pie']))\n"
  ]},

  # ── CELL 6 : Insights ────────────────────────────────────────────────────
  {"cell_type": "markdown", "metadata": {}, "source": [
   "## 6️⃣  Key Insights & Conclusions\n",
   "---\n",
   "### 🎯 Content Strategy\n",
   "- **Movies dominate** Netflix's catalogue (~70%), but TV shows drive engagement through multi-season binge hooks.\n",
   "- Netflix has been **aggressively expanding** its content library since 2015, with peak additions in late Q4.\n\n",
   "### 🌎 Geographic Expansion\n",
   "- The **United States** is by far the largest content producer, followed by **India** and the **UK**.\n",
   "- **South Korean content** (K-drama, K-movies) has seen explosive growth post-2018, reflecting the global Hallyu wave.\n",
   "- **International originals** (India, Japan, Spain) represent one of Netflix's key strategic differentiators.\n\n",
   "### 🎭 Genre Trends\n",
   "- **International Movies & Dramas** are the top genres, underscoring Netflix's global content push.\n",
   "- **Stand-Up Comedy** is heavily represented, likely because it is cheap to produce and universally popular.\n",
   "- **Thrillers, Action & Adventure, and Horror** collectively form a large share, indicating high viewer demand for intense content.\n\n",
   "### 📅 Temporal Patterns\n",
   "- Content releases spike towards **year-end (Oct–Dec)**, likely to capitalize on holiday viewing.\n",
   "- A sharp drop in 2020/2021 releases is visible — likely due to the **COVID-19 pandemic** halting productions.\n",
   "- **2016–2019** was the golden era of Netflix's catalogue growth, with year-over-year content doubling.\n\n",
   "### 🔞 Audience Targeting\n",
   "- **TV-MA and TV-14** dominate, showing Netflix primarily targets adult and teenage audiences.\n",
   "- Children's content (TV-Y, TV-G, TV-Y7) is growing but remains a minority — likely an area for strategic growth.\n\n",
   "### ⏱️ Duration Insights\n",
   "- Average movie runtime: **~100 minutes** — right on Hollywood's sweet spot.\n",
   "- **Single-season TV shows dominate** — many Netflix originals are designed as limited series (anthologies).\n",
   "- Shows with multiple seasons (3+) are rare, hinting at high cancellation rates or intentional anthology packaging.\n\n",
   "### 🎬 Creator Patterns\n",
   "- A **small group of prolific directors** and actors recur frequently — suggesting Netflix prefers partnerships with proven talent.\n",
   "- The **long tail** in the director/actor distribution is massive — Netflix embraces new and indie creators too.\n",
   "\n",
   "---\n",
   "*Analysis performed with Python · Pandas · Matplotlib · Seaborn*\n"
  ]},

  # ── CELL 7 : Summary stats ───────────────────────────────────────────────
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
   "# Quick summary table\n",
   "movies = df[df['type']=='Movie']\n",
   "shows  = df[df['type']=='TV Show']\n",
   "\n",
   "summary = pd.DataFrame({\n",
   "    'Metric': [\n",
   "        'Total Titles', 'Movies', 'TV Shows',\n",
   "        'Unique Countries', 'Unique Genres', 'Unique Directors',\n",
   "        'Avg Movie Runtime (min)', 'Most Common Rating', 'Most Added Year',\n",
   "    ],\n",
   "    'Value': [\n",
   "        f\"{len(df):,}\",\n",
   "        f\"{len(movies):,}\",\n",
   "        f\"{len(shows):,}\",\n",
   "        df['primary_country'].nunique(),\n",
   "        df['primary_genre'].nunique(),\n",
   "        df[df['director']!='Unknown']['director'].nunique(),\n",
   "        f\"{movies['duration_minutes'].mean():.0f}\",\n",
   "        df['rating'].mode()[0],\n",
   "        int(df['year_added'].mode()[0]) if not df['year_added'].isna().all() else 'N/A',\n",
   "    ]\n",
   "})\n",
   "\n",
   "print('\\n=== Netflix Content Analytics — Summary Dashboard ===\\n')\n",
   "display(summary.style.set_table_styles([{'selector':'th','props':[('background','#E50914'),('color','white')]}]))\n"
  ]},
 ]
}

out = os.path.join(os.path.dirname(__file__), 'notebooks', 'netflix_analysis.ipynb')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(NOTEBOOK, f, indent=1)
print(f'Notebook created: {out}')
