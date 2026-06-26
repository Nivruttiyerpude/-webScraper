import sqlite3

DB_NAME = "scraper.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            title      TEXT NOT NULL,
            url        TEXT UNIQUE,
            score      INTEGER,
            comments   INTEGER,
            rank       INTEGER,
            domain     TEXT,
            source     TEXT,
            scraped_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_articles(articles):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    new_count = 0
    for article in articles:
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO articles (title, url, score, comments, rank, domain, source)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                article["title"],
                article["url"],
                article["score"],
                article["comments"],
                article["rank"],
                article["domain"],
                article["source"]
            ))
            if cursor.rowcount == 1:
                new_count += 1
        except Exception as e:
            print(f"Error saving article: {e}")
    conn.commit()
    conn.close()
    return new_count

def get_all_articles():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, title, url, score, comments, rank, domain, source, scraped_at
        FROM articles
        ORDER BY scraped_at DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_summary():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM articles")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT title, score, source FROM articles ORDER BY score DESC LIMIT 5")
    top = cursor.fetchall()
    cursor.execute("SELECT title, scraped_at, source FROM articles ORDER BY scraped_at DESC LIMIT 5")
    recent = cursor.fetchall()
    conn.close()
    return total, top, recent