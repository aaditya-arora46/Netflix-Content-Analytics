"""
generate_dataset.py
-------------------
Generates a realistic Netflix-like dataset (8,800+ rows) for the portfolio project.
Run this script once to create data/netflix_titles.csv
"""

import pandas as pd
import numpy as np
import random
import os

random.seed(42)
np.random.seed(42)

# ── Reference data ────────────────────────────────────────────────

GENRES = [
    'International Movies', 'Dramas', 'Comedies', 'Action & Adventure',
    'Documentaries', 'Thrillers', 'Independent Movies', 'Children & Family Movies',
    'Romantic Movies', 'Horror Movies', 'International TV Shows', 'TV Dramas',
    'TV Comedies', 'Crime TV Shows', 'Kids\' TV', 'Anime Series',
    'Reality TV', 'Sci-Fi & Fantasy', 'Stand-Up Comedy', 'Sports Movies',
    'Docuseries', 'Faith & Spirituality', 'Classic Movies', 'LGBTQ Movies',
    'Music & Musicals', 'Stand-Up Comedy & Talk Shows',
]

RATINGS = ['TV-MA', 'TV-14', 'TV-PG', 'TV-G', 'R', 'PG-13', 'PG', 'G',
           'TV-Y', 'TV-Y7', 'NR', 'UR', 'NC-17']
RATING_WEIGHTS = [0.30, 0.22, 0.10, 0.04, 0.12, 0.10, 0.05, 0.02,
                  0.01, 0.01, 0.01, 0.01, 0.01]

COUNTRIES = [
    'United States', 'India', 'United Kingdom', 'Japan', 'South Korea',
    'France', 'Canada', 'Spain', 'Germany', 'Australia', 'Mexico',
    'Brazil', 'Turkey', 'China', 'Italy', 'Thailand', 'Nigeria',
    'Argentina', 'Egypt', 'Colombia', 'Philippines', 'Indonesia',
]
COUNTRY_WEIGHTS = [0.32, 0.14, 0.08, 0.07, 0.06, 0.04, 0.04, 0.03,
                   0.03, 0.03, 0.03, 0.02, 0.02, 0.02, 0.02, 0.01,
                   0.01, 0.01, 0.01, 0.01, 0.01, 0.01]

DIRECTORS = [
    'Rajiv Chilaka', 'Jan Suter', 'Raúl Campos', 'Marcus Raboy',
    'Jay Karas', 'Cathy Garcia-Molina', 'Jay Chapman', 'Martin Scorsese',
    'Quentin Tarantino', 'Alfonso Cuarón', 'Bong Joon-ho', 'Guillermo del Toro',
    'Steven Spielberg', 'Christopher Nolan', 'David Fincher',
    'Aamir Khan', 'Karan Johar', 'Sanjay Leela Bhansali',
    'Park Chan-wook', 'Makoto Shinkai',
] + [f'Director {i}' for i in range(1, 180)]

ACTORS = [
    'Anupam Kher', 'Shah Rukh Khan', 'Deepika Padukone', 'Tom Hanks',
    'Meryl Streep', 'Leonardo DiCaprio', 'Brad Pitt', 'Scarlett Johansson',
    'Dwayne Johnson', 'Robert Downey Jr.', 'Jennifer Aniston', 'Morgan Freeman',
    'Ryu Seung-ryong', 'Song Joong-ki', 'Park Seo-joon', 'Bae Suzy',
    'Takeru Satoh', 'Yuki Furukawa', 'Amitabh Bachchan', 'Aamir Khan',
] + [f'Actor {i}' for i in range(1, 260)]

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']
MONTH_WEIGHTS = [0.06, 0.07, 0.08, 0.08, 0.08, 0.08,
                 0.09, 0.09, 0.10, 0.10, 0.10, 0.07]

TITLE_TEMPLATES = [
    '{adj} {noun}', 'The {noun}', '{noun} of {place}', '{noun}: {subtitle}',
    '{adj} {noun}s', 'The {adj} {noun}', 'My {noun}', '{verb}ing {noun}',
]
ADJS   = ['Dark', 'Lost', 'Hidden', 'Broken', 'Sacred', 'Wild', 'Ancient',
          'Beautiful', 'Deadly', 'Perfect', 'Last', 'First', 'New', 'Bold']
NOUNS  = ['Kingdom', 'Legacy', 'Secret', 'Storm', 'Love', 'War', 'Dream',
          'Journey', 'Shadow', 'Light', 'Fire', 'Ocean', 'Night', 'Day',
          'Soul', 'Heart', 'Mind', 'World', 'Time', 'End', 'Beginning']
PLACES = ['the North', 'Seoul', 'Tokyo', 'Paris', 'Mumbai', 'the East',
          'New York', 'London', 'the Past', 'Tomorrow']
VERBS  = ['Hunt', 'Seek', 'Find', 'Conquer', 'Escape', 'Redeem', 'Love']
SUBS   = ['Season 2', 'Origins', 'Part II', 'The Return', 'Awakening', 'Reborn']

DESCRIPTIONS = [
    'A gripping tale of survival and betrayal set against a breathtaking backdrop.',
    'An emotional journey that explores family, love, and sacrifice.',
    'A pulse-pounding thriller with unexpected twists at every turn.',
    'A heartwarming story about finding yourself in the most unexpected places.',
    'A dark comedy that blurs the line between ambition and obsession.',
    'An action-packed adventure with stunning visuals and relentless pacing.',
    'A thought-provoking documentary revealing hidden truths about our world.',
    'A tender romance that unfolds across continents and cultures.',
    'A horror masterpiece that redefines the genre for a new generation.',
    'An animated gem beloved by children and adults alike.',
    'A crime saga spanning decades with an unforgettable ensemble cast.',
    'A sci-fi epic that asks profound questions about humanity and technology.',
    'A musical celebration of culture, art, and resilience.',
    'A sports drama about defying the odds and chasing a lifelong dream.',
    'A binge-worthy reality show that\'s equal parts drama and entertainment.',
]


def random_title():
    tpl = random.choice(TITLE_TEMPLATES)
    return tpl.format(
        adj=random.choice(ADJS), noun=random.choice(NOUNS),
        place=random.choice(PLACES), verb=random.choice(VERBS),
        subtitle=random.choice(SUBS),
    )


def random_cast():
    n = random.randint(2, 6)
    return ', '.join(random.sample(ACTORS, n))


def random_genre():
    n = random.randint(1, 3)
    return ', '.join(random.sample(GENRES, n))


def random_country():
    n = 1 if random.random() < 0.85 else random.randint(2, 3)
    return ', '.join(random.choices(COUNTRIES, weights=COUNTRY_WEIGHTS, k=n))


def random_date_added(year):
    month = random.choices(MONTHS, weights=MONTH_WEIGHTS)[0]
    day   = random.randint(1, 28)
    return f'{month} {day:02d}, {year}'


def build_dataset(n: int = 8800) -> pd.DataFrame:
    records = []
    for i in range(1, n + 1):
        content_type = 'Movie' if random.random() < 0.695 else 'TV Show'

        # Release year — heavier towards recent
        release_year = int(np.clip(
            np.random.normal(2015, 6), 1942, 2021
        ))

        # Date added — Netflix library mostly 2015-2021
        add_year = release_year + random.randint(0, 3)
        add_year = min(add_year, 2021)
        if add_year < 2008:
            add_year = random.randint(2015, 2021)
        date_added = random_date_added(add_year) if add_year >= 2008 else None

        # Duration
        if content_type == 'Movie':
            mins     = max(30, int(np.random.normal(100, 20)))
            duration = f'{mins} min'
        else:
            seasons  = int(np.clip(np.random.exponential(1.5), 1, 17))
            duration = f'{seasons} Season{"s" if seasons > 1 else ""}'

        # Possibly missing values (realistic %)
        director = random.choice(DIRECTORS) if random.random() > 0.30 else np.nan
        cast     = random_cast()            if random.random() > 0.04 else np.nan
        country  = random_country()         if random.random() > 0.05 else np.nan

        records.append({
            'show_id':      f's{i}',
            'type':         content_type,
            'title':        random_title(),
            'director':     director,
            'cast':         cast,
            'country':      country,
            'date_added':   date_added,
            'release_year': release_year,
            'rating':       random.choices(RATINGS, weights=RATING_WEIGHTS)[0],
            'duration':     duration,
            'listed_in':    random_genre(),
            'description':  random.choice(DESCRIPTIONS),
        })

    df = pd.DataFrame(records)
    return df


if __name__ == '__main__':
    out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'netflix_titles.csv')
    print(f"[DATA] Generating Netflix dataset …")
    df = build_dataset(8800)
    df.to_csv(out_path, index=False)
    print(f"[DATA] Dataset saved: {out_path}  ({len(df):,} rows)")
    print(df.head(3).to_string())
