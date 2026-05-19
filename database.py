import sqlite3

conn = sqlite3.connect(":memory:", check_same_thread=False)
cursor = conn.cursor()


def create_database():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS films (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        genre TEXT,
        title TEXT UNIQUE,
        year INTEGER,
        rating REAL,
        description TEXT,
        image TEXT
    )
    """)

    films = [
        ("action", "John Wick", 2014, 7.4, "Stylish action movie about revenge.", "https://image.tmdb.org/t/p/w500/fZPSd91yGE9fCcCe6OoQr6E9Bev.jpg"),
        ("action", "The Dark Knight", 2008, 9.0, "Batman faces the Joker.", "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg"),
        ("action", "Mad Max: Fury Road", 2015, 8.1, "Fast desert action movie.", "https://image.tmdb.org/t/p/w500/8tZYtuWezp8JbcsvHYO0O46tFbo.jpg"),
        ("action", "Gladiator", 2000, 8.5, "A Roman general seeks revenge.", "https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg"),

        ("comedy", "Home Alone", 1990, 7.7, "Funny family Christmas movie.", "https://image.tmdb.org/t/p/w500/9wSbe4CwObACCQvaUVhWQyLR5Vz.jpg"),
        ("comedy", "The Hangover", 2009, 7.7, "Comedy about crazy friends in Las Vegas.", "https://image.tmdb.org/t/p/w500/uluhlXubGu1VxU63X9VHCLWDAYP.jpg"),
        ("comedy", "The Mask", 1994, 6.9, "A man finds a magical mask.", "https://image.tmdb.org/t/p/w500/8v2n2g2vM2Q1Z7c7zH3t1g0kL0C.jpg"),
        ("comedy", "Superbad", 2007, 7.6, "Teen comedy about friendship.", "https://image.tmdb.org/t/p/w500/ek8e8txUyUwd2BNqj6lFEerJfbq.jpg"),

        ("horror", "The Conjuring", 2013, 7.5, "Paranormal horror based on true events.", "https://image.tmdb.org/t/p/w500/wVYREutTvI2tmxr6ujrHT704wGF.jpg"),
        ("horror", "It", 2017, 7.3, "A scary clown terrorizes children.", "https://image.tmdb.org/t/p/w500/9E2y5Q7WlCVNEhP5GiVTjhEhx1o.jpg"),
        ("horror", "Insidious", 2010, 6.8, "A family faces supernatural events.", "https://image.tmdb.org/t/p/w500/nY4vWZgkV8fP9X6t1H1u0Yz2J0p.jpg"),
        ("horror", "A Quiet Place", 2018, 7.5, "People survive in silence from monsters.", "https://image.tmdb.org/t/p/w500/nAU74GmpUk7t5iklEp3bufwDq4n.jpg"),

        ("drama", "Joker", 2019, 8.4, "Psychological drama about Arthur Fleck.", "https://image.tmdb.org/t/p/w500/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg"),
        ("drama", "Forrest Gump", 1994, 8.8, "Life story of a kind and simple man.", "https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg"),
        ("drama", "The Green Mile", 1999, 8.6, "Emotional prison drama.", "https://image.tmdb.org/t/p/w500/velWPhVMQeQKcxggNEU8YmIo52R.jpg"),
        ("drama", "Fight Club", 1999, 8.8, "Dark drama about identity and society.", "https://image.tmdb.org/t/p/w500/bptfVGEQuv6vDTIMVCHjJ9Dz8PX.jpg"),

        ("sci-fi", "Interstellar", 2014, 8.7, "Space journey to save humanity.", "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"),
        ("sci-fi", "Inception", 2010, 8.8, "Dreams inside dreams.", "https://image.tmdb.org/t/p/w500/edv5CZvWj09upOsy2Y6IwDhK8bt.jpg"),
        ("sci-fi", "The Matrix", 1999, 8.7, "Reality is not what it seems.", "https://image.tmdb.org/t/p/w500/aoiJPo5X2nR1s3nH1u0t0R4G5XK.jpg"),
        ("sci-fi", "Avatar", 2009, 7.9, "Adventure on planet Pandora.", "https://image.tmdb.org/t/p/w500/6EiRUJpuoeQPghrs3YNktfnqOVh.jpg"),

        ("romance", "Titanic", 1997, 7.9, "Romantic tragedy on the Titanic.", "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"),
        ("romance", "La La Land", 2016, 8.0, "Love story with music and dreams.", "https://image.tmdb.org/t/p/w500/uDO8zWDhfWwoFdKS4fzkUJt0Rf0.jpg"),
        ("romance", "The Notebook", 2004, 7.8, "Classic romantic drama.", "https://image.tmdb.org/t/p/w500/qom1SZSENdmHFNZBXbtJAU0WTlC.jpg"),
        ("romance", "Me Before You", 2016, 7.4, "Touching romantic story.", "https://image.tmdb.org/t/p/w500/Ia3dzj5LnCj1ZBdlVeJrbKJQxG.jpg")
    ]

    cursor.executemany("""
    INSERT OR IGNORE INTO films (genre, title, year, rating, description, image)
    VALUES (?, ?, ?, ?, ?, ?)
    """, films)

    conn.commit()


def get_all_genres():
    cursor.execute("SELECT DISTINCT genre FROM films")
    data = cursor.fetchall()

    genres = []

    for item in data:
        genres.append(item[0])

    return genres


def get_random_film():
    cursor.execute("""
    SELECT genre, title, year, rating, description, image
    FROM films
    ORDER BY RANDOM()
    LIMIT 1
    """)

    return cursor.fetchone()


def get_random_film_by_genre(genre):
    cursor.execute("""
    SELECT genre, title, year, rating, description, image
    FROM films
    WHERE genre = ?
    ORDER BY RANDOM()
    LIMIT 1
    """, (genre,))

    return cursor.fetchone()