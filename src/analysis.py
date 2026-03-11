"""
analysis.py
-----------
Exploratory Data Analysis (EDA) functions for Netflix Content Analytics.
Returns structured results (DataFrames / dicts) consumed by visualization.py.
"""

import pandas as pd
import numpy as np
from collections import Counter
from itertools import chain


# ─────────────────────────────────────────────
# 1. CONTENT TYPE DISTRIBUTION
# ─────────────────────────────────────────────
def content_type_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Movies vs TV Shows — count and percentage."""
    counts = df['type'].value_counts().reset_index()
    counts.columns = ['type', 'count']
    counts['percentage'] = (counts['count'] / counts['count'].sum() * 100).round(2)
    print("[EDA] Content type distribution:\n", counts.to_string(index=False))
    return counts


# ─────────────────────────────────────────────
# 2. CONTENT BY COUNTRY
# ─────────────────────────────────────────────
def content_by_country(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """Top N countries by number of titles."""
    country_counts = (
        df[df['primary_country'] != 'Unknown']['primary_country']
        .value_counts()
        .head(top_n)
        .reset_index()
    )
    country_counts.columns = ['country', 'count']
    print(f"[EDA] Top {top_n} countries by content count computed")
    return country_counts


# ─────────────────────────────────────────────
# 3. GENRE ANALYSIS
# ─────────────────────────────────────────────
def genre_distribution(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """Most frequent genres (exploded from genre_list)."""
    all_genres = list(chain.from_iterable(df['genre_list'].dropna()))
    genre_counts = Counter(all_genres)
    genre_df = pd.DataFrame(genre_counts.most_common(top_n), columns=['genre', 'count'])
    print(f"[EDA] Top {top_n} genres identified")
    return genre_df


def genre_by_type(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Genre breakdown for Movies vs TV Shows side-by-side."""
    rows = []
    for content_type in df['type'].unique():
        sub = df[df['type'] == content_type]
        all_genres = list(chain.from_iterable(sub['genre_list'].dropna()))
        for genre, cnt in Counter(all_genres).most_common(top_n):
            rows.append({'type': content_type, 'genre': genre, 'count': cnt})
    result = pd.DataFrame(rows)
    print("[EDA] Genre-by-type analysis complete")
    return result


# ─────────────────────────────────────────────
# 4. YEARLY RELEASE TRENDS
# ─────────────────────────────────────────────
def yearly_release_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Number of titles released per year, split by type."""
    trend = (
        df.groupby(['release_year', 'type'])
        .size()
        .reset_index(name='count')
        .sort_values('release_year')
    )
    trend = trend[trend['release_year'] >= 2000]   # focus on 2000-present
    print("[EDA] Yearly release trend computed")
    return trend


def yearly_added_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Number of titles added to Netflix per year."""
    trend = (
        df.dropna(subset=['year_added'])
        .groupby(['year_added', 'type'])
        .size()
        .reset_index(name='count')
        .sort_values('year_added')
    )
    print("[EDA] Yearly added-to-Netflix trend computed")
    return trend


# ─────────────────────────────────────────────
# 5. TOP DIRECTORS
# ─────────────────────────────────────────────
def top_directors(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """Top N directors by number of titles (excluding 'Unknown')."""
    all_directors = []
    for entry in df['director']:
        if entry and entry != 'Unknown':
            all_directors.extend([d.strip() for d in entry.split(',')])
    director_df = pd.DataFrame(
        Counter(all_directors).most_common(top_n), columns=['director', 'count']
    )
    print(f"[EDA] Top {top_n} directors identified")
    return director_df


# ─────────────────────────────────────────────
# 6. TOP ACTORS
# ─────────────────────────────────────────────
def top_actors(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """Top N actors/cast members by title appearances (excluding 'Unknown')."""
    all_actors = []
    for entry in df['cast']:
        if entry and entry != 'Unknown':
            all_actors.extend([a.strip() for a in entry.split(',')])
    actor_df = pd.DataFrame(
        Counter(all_actors).most_common(top_n), columns=['actor', 'count']
    )
    print(f"[EDA] Top {top_n} actors identified")
    return actor_df


# ─────────────────────────────────────────────
# 7. RATING DISTRIBUTION
# ─────────────────────────────────────────────
def rating_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Titles per content rating (TV-MA, PG-13, etc.)."""
    rating_order = ['G', 'TV-Y', 'TV-Y7', 'TV-Y7-FV', 'TV-G', 'PG', 'TV-PG',
                    'PG-13', 'TV-14', 'R', 'TV-MA', 'NC-17', 'NR', 'UR']
    rating_df = df['rating'].value_counts().reset_index()
    rating_df.columns = ['rating', 'count']
    # Sort by predefined order where possible
    rating_df['order'] = rating_df['rating'].apply(
        lambda r: rating_order.index(r) if r in rating_order else 999
    )
    rating_df = rating_df.sort_values('order').drop(columns='order')
    print("[EDA] Rating distribution computed")
    return rating_df


# ─────────────────────────────────────────────
# 8. MONTHLY ADDITION PATTERN
# ─────────────────────────────────────────────
def monthly_addition_pattern(df: pd.DataFrame) -> pd.DataFrame:
    """How many titles are added each month (across all years)."""
    month_df = (
        df.dropna(subset=['month_added'])
        .groupby(['month_added', 'month_name_added'])
        .size()
        .reset_index(name='count')
        .sort_values('month_added')
    )
    print("[EDA] Monthly addition pattern computed")
    return month_df


# ─────────────────────────────────────────────
# 9. CONTENT HEATMAP DATA
# ─────────────────────────────────────────────
def content_heatmap_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pivot: year_added × month_added → count of titles.
    Used for the calendar-style heatmap.
    """
    heat = (
        df.dropna(subset=['year_added', 'month_added'])
        .groupby(['year_added', 'month_added'])
        .size()
        .reset_index(name='count')
    )
    pivot = heat.pivot(index='year_added', columns='month_added', values='count').fillna(0)
    pivot.columns = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    print("[EDA] Content heatmap pivot table created")
    return pivot


# ─────────────────────────────────────────────
# 10. DURATION ANALYSIS
# ─────────────────────────────────────────────
def movie_duration_stats(df: pd.DataFrame) -> dict:
    """Descriptive statistics for movie runtimes."""
    movie_dur = df[df['type'] == 'Movie']['duration_minutes'].dropna()
    stats = {
        'mean': round(movie_dur.mean(), 1),
        'median': round(movie_dur.median(), 1),
        'std': round(movie_dur.std(), 1),
        'min': int(movie_dur.min()),
        'max': int(movie_dur.max()),
    }
    print(f"[EDA] Movie duration stats: {stats}")
    return stats


def tv_seasons_stats(df: pd.DataFrame) -> dict:
    """Descriptive statistics for TV show season counts."""
    tv_seasons = df[df['type'] == 'TV Show']['duration_seasons'].dropna()
    stats = {
        'mean': round(tv_seasons.mean(), 2),
        'median': int(tv_seasons.median()),
        'mode': int(tv_seasons.mode()[0]),
        'max': int(tv_seasons.max()),
    }
    print(f"[EDA] TV seasons stats: {stats}")
    return stats


# ─────────────────────────────────────────────
# FULL EDA REPORT
# ─────────────────────────────────────────────
def run_full_eda(df: pd.DataFrame) -> dict:
    """Run all EDA functions and return results as a dictionary."""
    print("\n=== Running Full EDA ===\n")
    results = {
        'content_type': content_type_distribution(df),
        'country_counts': content_by_country(df),
        'genre_counts': genre_distribution(df),
        'genre_by_type': genre_by_type(df),
        'yearly_release': yearly_release_trend(df),
        'yearly_added': yearly_added_trend(df),
        'top_directors': top_directors(df),
        'top_actors': top_actors(df),
        'rating_dist': rating_distribution(df),
        'monthly_pattern': monthly_addition_pattern(df),
        'heatmap_data': content_heatmap_data(df),
        'movie_duration': movie_duration_stats(df),
        'tv_seasons': tv_seasons_stats(df),
    }
    print("\n=== EDA Complete ===\n")
    return results


if __name__ == '__main__':
    from preprocessing import preprocess_pipeline
    df = preprocess_pipeline()
    run_full_eda(df)
