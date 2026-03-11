"""
visualization.py
----------------
All chart generation for Netflix Content Analytics.
Saves each figure to outputs/charts/ and returns the file path.
"""

import os
import sys
import io
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')   # non-interactive backend for script usage
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

# Fix Windows console Unicode issues
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# ─────────────────────────────────────────────
# GLOBAL STYLE
# ─────────────────────────────────────────────
NETFLIX_RED   = '#E50914'
NETFLIX_BLACK = '#141414'
NETFLIX_WHITE = '#FFFFFF'
NETFLIX_GRAY  = '#B3B3B3'
ACCENT_RED    = '#FF4D4D'
ACCENT_GOLD   = '#F5C518'
DARK_BG       = '#1A1A2E'
CARD_BG       = '#16213E'
GRADIENT_COLORS = ['#E50914', '#FF6B35', '#F7C59F', '#EFEFD0', '#4ECDC4', '#45B7D1', '#96CEB4']

CHART_DIR = os.path.join(os.path.dirname(__file__), '..', 'outputs', 'charts')
os.makedirs(CHART_DIR, exist_ok=True)

def _save(fig: plt.Figure, name: str) -> str:
    path = os.path.join(CHART_DIR, name)
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"[VIZ] Saved → {path}")
    return path

def _style_axis(ax, title: str = '', xlabel: str = '', ylabel: str = '',
                spine_color: str = '#333355'):
    """Apply dark-theme styling to an axis."""
    ax.set_facecolor(CARD_BG)
    ax.set_title(title, color=NETFLIX_WHITE, fontsize=14, fontweight='bold', pad=12)
    ax.set_xlabel(xlabel, color=NETFLIX_GRAY, fontsize=11)
    ax.set_ylabel(ylabel, color=NETFLIX_GRAY, fontsize=11)
    ax.tick_params(colors=NETFLIX_GRAY, labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor(spine_color)
    ax.grid(axis='y', color='#ffffff18', linestyle='--', linewidth=0.7)


# ─────────────────────────────────────────────
# 1. CONTENT TYPE PIE CHART
# ─────────────────────────────────────────────
def plot_content_type_pie(content_type_df: pd.DataFrame) -> str:
    """Netflix Movies vs TV Shows donut chart."""
    fig, ax = plt.subplots(figsize=(8, 8), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)

    colors   = [NETFLIX_RED, '#0F3460']
    explode  = [0.04, 0.04]
    wedges, texts, autotexts = ax.pie(
        content_type_df['count'],
        labels=None,
        autopct='%1.1f%%',
        colors=colors,
        explode=explode,
        startangle=140,
        wedgeprops=dict(width=0.55, edgecolor=DARK_BG, linewidth=2),
        pctdistance=0.75,
        shadow=True,
    )
    for at in autotexts:
        at.set_color(NETFLIX_WHITE); at.set_fontsize(15); at.set_fontweight('bold')

    ax.legend(content_type_df['type'], loc='lower center', facecolor=CARD_BG,
              edgecolor='none', labelcolor=NETFLIX_WHITE, fontsize=12,
              ncol=2, bbox_to_anchor=(0.5, -0.06))

    ax.set_title('🎬  Netflix Content Type Distribution',
                 color=NETFLIX_WHITE, fontsize=16, fontweight='bold', pad=20)

    # Centre annotation
    ax.text(0, 0, f"{content_type_df['count'].sum():,}\nTitles",
            ha='center', va='center', color=NETFLIX_WHITE,
            fontsize=14, fontweight='bold')

    return _save(fig, '01_content_type_pie.png')


# ─────────────────────────────────────────────
# 2. TOP COUNTRIES BAR CHART
# ─────────────────────────────────────────────
def plot_top_countries(country_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(14, 7), facecolor=DARK_BG)

    palette = sns.color_palette('Blues_r', n_colors=len(country_df))
    bars = ax.barh(country_df['country'][::-1], country_df['count'][::-1],
                   color=palette, edgecolor='none', height=0.7)

    # Highlight the top country
    bars[-1].set_color(NETFLIX_RED)
    bars[-1].set_edgecolor(ACCENT_GOLD)
    bars[-1].set_linewidth(1.5)

    # Value labels
    for bar in bars:
        w = bar.get_width()
        ax.text(w + 8, bar.get_y() + bar.get_height() / 2,
                f'{int(w):,}', va='center', color=NETFLIX_WHITE, fontsize=8.5)

    _style_axis(ax, title='🌍  Top 15 Countries by Netflix Content',
                xlabel='Number of Titles', ylabel='')
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)
    ax.invert_yaxis()

    return _save(fig, '02_top_countries_bar.png')


# ─────────────────────────────────────────────
# 3. GENRE DISTRIBUTION HORIZONTAL BAR
# ─────────────────────────────────────────────
def plot_genre_distribution(genre_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(14, 7), facecolor=DARK_BG)

    cmap   = plt.cm.get_cmap('YlOrRd', len(genre_df))
    colors = [cmap(i) for i in np.linspace(0.3, 0.9, len(genre_df))]

    ax.bar(genre_df['genre'], genre_df['count'], color=colors[::-1], edgecolor='none')
    ax.bar(genre_df['genre'].iloc[0], genre_df['count'].iloc[0],
           color=NETFLIX_RED, label='Top Genre')

    for i, (_, row) in enumerate(genre_df.iterrows()):
        ax.text(i, row['count'] + 10, f"{row['count']:,}",
                ha='center', va='bottom', color=NETFLIX_WHITE, fontsize=7.5)

    _style_axis(ax, title='🎭  Top 15 Most Popular Genres on Netflix',
                xlabel='', ylabel='Number of Titles')
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)
    plt.xticks(rotation=35, ha='right', color=NETFLIX_GRAY, fontsize=9)

    return _save(fig, '03_genre_distribution_bar.png')


# ─────────────────────────────────────────────
# 4. YEARLY RELEASE TREND  (TIME SERIES)
# ─────────────────────────────────────────────
def plot_yearly_release_trend(trend_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(14, 6), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)

    colors_map = {'Movie': NETFLIX_RED, 'TV Show': '#0F3460'}

    for content_type, group in trend_df.groupby('type'):
        color = colors_map.get(content_type, NETFLIX_GRAY)
        ax.plot(group['release_year'], group['count'],
                color=color, linewidth=2.5, label=content_type, marker='o',
                markersize=4, markerfacecolor=ACCENT_GOLD)
        ax.fill_between(group['release_year'], group['count'],
                        alpha=0.12, color=color)

    _style_axis(ax, title='📅  Netflix Content Release Trends (2000–Present)',
                xlabel='Year', ylabel='Number of Titles')
    ax.legend(facecolor=CARD_BG, edgecolor='none', labelcolor=NETFLIX_WHITE, fontsize=11)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '04_yearly_release_trend.png')


# ─────────────────────────────────────────────
# 5. YEARLY ADDED TO NETFLIX (TIME SERIES)
# ─────────────────────────────────────────────
def plot_yearly_added_trend(added_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(14, 6), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)

    pivot = added_df.pivot(index='year_added', columns='type', values='count').fillna(0)
    colors_map = {'Movie': NETFLIX_RED, 'TV Show': '#4ECDC4'}

    for col in pivot.columns:
        color = colors_map.get(col, NETFLIX_GRAY)
        ax.fill_between(pivot.index, pivot[col], alpha=0.55, color=color, label=col)
        ax.plot(pivot.index, pivot[col], color=color, linewidth=2)

    _style_axis(ax, title='📈  Titles Added to Netflix Per Year',
                xlabel='Year', ylabel='Number of Titles Added')
    ax.legend(facecolor=CARD_BG, edgecolor='none', labelcolor=NETFLIX_WHITE, fontsize=11)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '05_yearly_added_trend.png')


# ─────────────────────────────────────────────
# 6. TOP DIRECTORS BAR CHART
# ─────────────────────────────────────────────
def plot_top_directors(directors_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(12, 7), facecolor=DARK_BG)

    palette = sns.color_palette('flare', n_colors=len(directors_df))
    ax.barh(directors_df['director'][::-1], directors_df['count'][::-1],
            color=palette, edgecolor='none', height=0.72)

    for _, row in directors_df.iterrows():
        ax.text(row['count'] + 0.2, directors_df.index.get_loc(_) * -1 + len(directors_df) - 1,
                f"{row['count']}", va='center', color=NETFLIX_WHITE, fontsize=9)

    _style_axis(ax, title='🎬  Top 15 Directors by Number of Titles',
                xlabel='Number of Titles', ylabel='')
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '06_top_directors_bar.png')


# ─────────────────────────────────────────────
# 7. TOP ACTORS BAR CHART
# ─────────────────────────────────────────────
def plot_top_actors(actors_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(12, 7), facecolor=DARK_BG)

    palette = sns.color_palette('cool', n_colors=len(actors_df))
    ax.barh(actors_df['actor'][::-1], actors_df['count'][::-1],
            color=palette, edgecolor='none', height=0.72)

    _style_axis(ax, title='🌟  Top 15 Most Frequent Cast Members',
                xlabel='Number of Appearances', ylabel='')
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '07_top_actors_bar.png')


# ─────────────────────────────────────────────
# 8. RATING DISTRIBUTION BAR
# ─────────────────────────────────────────────
def plot_rating_distribution(rating_df: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(13, 6), facecolor=DARK_BG)

    top_ratings = rating_df.head(12)
    norm_vals   = top_ratings['count'] / top_ratings['count'].max()
    cmap        = plt.cm.get_cmap('RdYlGn_r')
    colors      = [cmap(v) for v in norm_vals]

    bars = ax.bar(top_ratings['rating'], top_ratings['count'],
                  color=colors, edgecolor='none', width=0.7)

    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 10,
                f'{int(h):,}', ha='center', va='bottom', color=NETFLIX_WHITE, fontsize=9)

    _style_axis(ax, title='🔞  Content Rating Distribution',
                xlabel='Rating', ylabel='Number of Titles')
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '08_rating_distribution_bar.png')


# ─────────────────────────────────────────────
# 9. MONTHLY ADDITION HEATMAP
# ─────────────────────────────────────────────
def plot_content_heatmap(heatmap_pivot: pd.DataFrame) -> str:
    fig, ax = plt.subplots(figsize=(16, 6), facecolor=DARK_BG)

    cmap = sns.color_palette('flare', as_cmap=True)
    sns.heatmap(
        heatmap_pivot,
        ax=ax,
        cmap=cmap,
        linewidths=0.4,
        linecolor='#0d0d0d',
        annot=True,
        fmt='.0f',
        annot_kws={'size': 8, 'color': 'white'},
        cbar_kws={'label': 'Titles Added', 'shrink': 0.7},
    )

    ax.set_title('🗓️  Netflix Content Added — Year × Month Heatmap',
                 color=NETFLIX_WHITE, fontsize=14, fontweight='bold', pad=12)
    ax.set_xlabel('Month', color=NETFLIX_GRAY, fontsize=11)
    ax.set_ylabel('Year', color=NETFLIX_GRAY, fontsize=11)
    ax.tick_params(colors=NETFLIX_GRAY, labelsize=9)
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)

    # Style colorbar
    cbar = ax.collections[0].colorbar
    cbar.ax.yaxis.label.set_color(NETFLIX_GRAY)
    cbar.ax.tick_params(colors=NETFLIX_GRAY)

    return _save(fig, '09_content_heatmap.png')


# ─────────────────────────────────────────────
# 10. GENRE SPLIT BY TYPE  (GROUPED BAR)
# ─────────────────────────────────────────────
def plot_genre_by_type(genre_type_df: pd.DataFrame) -> str:
    top_genres = (
        genre_type_df.groupby('genre')['count'].sum()
        .nlargest(10).index
    )
    subset = genre_type_df[genre_type_df['genre'].isin(top_genres)]
    pivot  = subset.pivot(index='genre', columns='type', values='count').fillna(0)

    fig, ax = plt.subplots(figsize=(14, 7), facecolor=DARK_BG)

    x     = np.arange(len(pivot))
    width = 0.38
    colors_map = {'Movie': NETFLIX_RED, 'TV Show': '#4ECDC4'}

    for i, col in enumerate(pivot.columns):
        offset = (i - 0.5) * width
        bars   = ax.bar(x + offset, pivot[col], width,
                        label=col, color=colors_map.get(col, NETFLIX_GRAY), edgecolor='none')

    ax.set_xticks(x)
    ax.set_xticklabels(pivot.index, rotation=30, ha='right', color=NETFLIX_GRAY, fontsize=9)

    _style_axis(ax, title='🎞️  Top 10 Genres: Movies vs TV Shows',
                xlabel='', ylabel='Number of Titles')
    ax.legend(facecolor=CARD_BG, edgecolor='none', labelcolor=NETFLIX_WHITE, fontsize=11)
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '10_genre_by_type_bar.png')


# ─────────────────────────────────────────────
# 11. MOVIE DURATION HISTOGRAM
# ─────────────────────────────────────────────
def plot_movie_duration_histogram(df: pd.DataFrame) -> str:
    movie_dur = df[(df['type'] == 'Movie') & df['duration_minutes'].notna()]['duration_minutes']
    movie_dur = movie_dur[(movie_dur >= 30) & (movie_dur <= 300)]

    fig, ax = plt.subplots(figsize=(12, 6), facecolor=DARK_BG)
    ax.hist(movie_dur, bins=50, color=NETFLIX_RED, edgecolor='none', alpha=0.85)
    ax.axvline(movie_dur.mean(), color=ACCENT_GOLD, linestyle='--', linewidth=2,
               label=f'Mean: {movie_dur.mean():.0f} min')
    ax.axvline(movie_dur.median(), color='#4ECDC4', linestyle='--', linewidth=2,
               label=f'Median: {movie_dur.median():.0f} min')

    _style_axis(ax, title='⏱️  Distribution of Movie Runtimes',
                xlabel='Duration (minutes)', ylabel='Number of Movies')
    ax.legend(facecolor=CARD_BG, edgecolor='none', labelcolor=NETFLIX_WHITE, fontsize=11)
    ax.set_facecolor(DARK_BG)
    fig.patch.set_facecolor(DARK_BG)

    return _save(fig, '11_movie_duration_hist.png')


# ─────────────────────────────────────────────
# 12. TV SHOW SEASONS PIE
# ─────────────────────────────────────────────
def plot_tv_seasons_pie(df: pd.DataFrame) -> str:
    seasons = df[df['type'] == 'TV Show']['duration_seasons'].dropna().astype(int)
    # Bucket: 1, 2, 3, 4-6, 7+
    def bucket(s):
        if s == 1: return '1 Season'
        if s == 2: return '2 Seasons'
        if s == 3: return '3 Seasons'
        if s <= 6: return '4–6 Seasons'
        return '7+ Seasons'

    buckets = seasons.apply(bucket).value_counts()
    order   = ['1 Season', '2 Seasons', '3 Seasons', '4–6 Seasons', '7+ Seasons']
    buckets = buckets.reindex([o for o in order if o in buckets.index])

    fig, ax = plt.subplots(figsize=(8, 8), facecolor=DARK_BG)
    colors  = [NETFLIX_RED, '#FF6B35', '#4ECDC4', '#45B7D1', '#F5C518']

    wedges, texts, autotexts = ax.pie(
        buckets,
        labels=buckets.index,
        autopct='%1.1f%%',
        colors=colors[:len(buckets)],
        startangle=90,
        wedgeprops=dict(width=0.6, edgecolor=DARK_BG, linewidth=1.5),
        pctdistance=0.78,
    )
    for t in texts:
        t.set_color(NETFLIX_WHITE); t.set_fontsize(10)
    for at in autotexts:
        at.set_color(NETFLIX_WHITE); at.set_fontsize(9); at.set_fontweight('bold')

    ax.set_title('📺  TV Show Season Count Distribution',
                 color=NETFLIX_WHITE, fontsize=14, fontweight='bold', pad=20)
    ax.set_facecolor(DARK_BG)

    return _save(fig, '12_tv_seasons_pie.png')


# ─────────────────────────────────────────────
# MASTER FUNCTION
# ─────────────────────────────────────────────
def generate_all_charts(df: pd.DataFrame, eda_results: dict) -> dict:
    """Generate and save all charts. Returns a dict of chart_name → file path."""
    print('\n=== Generating All Visualizations ===\n')
    paths = {}

    paths['content_type_pie']     = plot_content_type_pie(eda_results['content_type'])
    paths['top_countries']        = plot_top_countries(eda_results['country_counts'])
    paths['genre_distribution']   = plot_genre_distribution(eda_results['genre_counts'])
    paths['yearly_release']       = plot_yearly_release_trend(eda_results['yearly_release'])
    paths['yearly_added']         = plot_yearly_added_trend(eda_results['yearly_added'])
    paths['top_directors']        = plot_top_directors(eda_results['top_directors'])
    paths['top_actors']           = plot_top_actors(eda_results['top_actors'])
    paths['rating_distribution']  = plot_rating_distribution(eda_results['rating_dist'])
    paths['content_heatmap']      = plot_content_heatmap(eda_results['heatmap_data'])
    paths['genre_by_type']        = plot_genre_by_type(eda_results['genre_by_type'])
    paths['movie_duration_hist']  = plot_movie_duration_histogram(df)
    paths['tv_seasons_pie']       = plot_tv_seasons_pie(df)

    print(f'\n=== All {len(paths)} Charts Saved ===\n')
    return paths


if __name__ == '__main__':
    from preprocessing import preprocess_pipeline
    from analysis import run_full_eda
    df  = preprocess_pipeline()
    res = run_full_eda(df)
    generate_all_charts(df, res)
