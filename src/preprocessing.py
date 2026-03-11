"""
preprocessing.py
----------------
Data cleaning and preprocessing for Netflix Content Analytics.
Handles missing values, date standardization, and feature engineering.
"""

import pandas as pd
import numpy as np
import re
import os


# ─────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────
RAW_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix_titles.csv')
CLEAN_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix_titles_clean.csv')


# ─────────────────────────────────────────────
# LOADER
# ─────────────────────────────────────────────
def load_raw_data(path: str = RAW_DATA_PATH) -> pd.DataFrame:
    """Load raw Netflix CSV dataset."""
    df = pd.read_csv(path)
    print(f"[INFO] Raw data loaded: {df.shape[0]:,} rows × {df.shape[1]} columns")
    return df


# ─────────────────────────────────────────────
# MISSING VALUES
# ─────────────────────────────────────────────
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Strategy:
      - director / cast  → fill with 'Unknown'
      - country           → fill with 'Unknown'
      - date_added        → fill with NaT after parsing
      - rating            → fill with mode
      - duration          → fill forward then with 'Unknown'
    """
    df = df.copy()

    fill_unknown = ['director', 'cast', 'country']
    for col in fill_unknown:
        before = df[col].isna().sum()
        df[col] = df[col].fillna('Unknown')
        print(f"[CLEAN] '{col}': filled {before} missing values with 'Unknown'")

    if 'rating' in df.columns:
        mode_rating = df['rating'].mode()[0]
        before = df['rating'].isna().sum()
        df['rating'] = df['rating'].fillna(mode_rating)
        print(f"[CLEAN] 'rating': filled {before} missing values with mode '{mode_rating}'")

    if 'duration' in df.columns:
        before = df['duration'].isna().sum()
        df['duration'] = df['duration'].fillna('Unknown')
        print(f"[CLEAN] 'duration': filled {before} missing values")

    return df


# ─────────────────────────────────────────────
# DATE STANDARDIZATION
# ─────────────────────────────────────────────
def standardize_dates(df: pd.DataFrame) -> pd.DataFrame:
    """Parse date_added to datetime and extract year/month features."""
    df = df.copy()

    if 'date_added' in df.columns:
        df['date_added'] = df['date_added'].str.strip()
        df['date_added'] = pd.to_datetime(df['date_added'], format='%B %d, %Y', errors='coerce')
        df['year_added'] = df['date_added'].dt.year
        df['month_added'] = df['date_added'].dt.month
        df['month_name_added'] = df['date_added'].dt.strftime('%b')
        print("[CLEAN] 'date_added': parsed to datetime and extracted year/month features")

    # Ensure release_year is integer
    if 'release_year' in df.columns:
        df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce').astype('Int64')

    return df


# ─────────────────────────────────────────────
# GENRE / CATEGORIES
# ─────────────────────────────────────────────
def separate_genres(df: pd.DataFrame) -> pd.DataFrame:
    """
    'listed_in' contains comma-separated genres.
    We keep the raw column and also add:
      - genre_list  : Python list of genres per title
      - primary_genre: first genre listed
      - genre_count  : number of genres per title
    """
    df = df.copy()

    if 'listed_in' in df.columns:
        df['genre_list'] = df['listed_in'].apply(
            lambda x: [g.strip() for g in x.split(',')] if pd.notna(x) else []
        )
        df['primary_genre'] = df['genre_list'].apply(lambda x: x[0] if x else 'Unknown')
        df['genre_count'] = df['genre_list'].apply(len)
        print("[CLEAN] Genres separated: 'genre_list', 'primary_genre', 'genre_count' added")

    return df


# ─────────────────────────────────────────────
# DURATION PARSING
# ─────────────────────────────────────────────
def parse_duration(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract numeric duration:
      - Movies  → duration_minutes (int)
      - TV Shows → duration_seasons (int)
    """
    df = df.copy()

    def extract_movie_duration(row):
        if row.get('type') == 'Movie':
            match = re.search(r'(\d+)', str(row.get('duration', '')))
            return int(match.group(1)) if match else np.nan
        return np.nan

    def extract_tv_seasons(row):
        if row.get('type') == 'TV Show':
            match = re.search(r'(\d+)', str(row.get('duration', '')))
            return int(match.group(1)) if match else np.nan
        return np.nan

    df['duration_minutes'] = df.apply(extract_movie_duration, axis=1)
    df['duration_seasons'] = df.apply(extract_tv_seasons, axis=1)
    print("[CLEAN] Duration parsed into 'duration_minutes' and 'duration_seasons'")

    return df


# ─────────────────────────────────────────────
# COUNTRY STANDARDIZATION
# ─────────────────────────────────────────────
def standardize_country(df: pd.DataFrame) -> pd.DataFrame:
    """Extract primary country for multi-country productions."""
    df = df.copy()

    if 'country' in df.columns:
        df['primary_country'] = df['country'].apply(
            lambda x: x.split(',')[0].strip() if x != 'Unknown' else 'Unknown'
        )
        print("[CLEAN] 'primary_country' extracted from 'country'")

    return df


# ─────────────────────────────────────────────
# PIPELINE
# ─────────────────────────────────────────────
def preprocess_pipeline(path: str = RAW_DATA_PATH) -> pd.DataFrame:
    """Run the full preprocessing pipeline and return cleaned DataFrame."""
    df = load_raw_data(path)

    print("\n=== Starting Preprocessing Pipeline ===\n")
    df = handle_missing_values(df)
    df = standardize_dates(df)
    df = separate_genres(df)
    df = parse_duration(df)
    df = standardize_country(df)

    # Drop any full duplicate rows
    before = len(df)
    df = df.drop_duplicates(subset='show_id', keep='first')
    print(f"\n[CLEAN] Removed {before - len(df)} duplicate rows")

    print(f"\n=== Preprocessing Complete: {df.shape[0]:,} clean rows ===\n")

    # Save clean data
    clean_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix_titles_clean.csv')
    df.to_csv(clean_path, index=False)
    print(f"[SAVE] Clean data saved to: {clean_path}")

    return df


if __name__ == '__main__':
    preprocess_pipeline()
