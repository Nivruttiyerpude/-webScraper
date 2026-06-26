import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from db import init_db, save_articles

SOURCES = {
    "Hacker News": "https://news.ycombinator.com",
    "BBC News":    "https://www.bbc.com/news",
}

def get_domain(url):
    try:
        return urlparse(url).netloc.replace("www.", "")
    except:
        return "unknown"

def scrape_hackernews():
    print("  Scraping Hacker News...")
    try:
        response = requests.get(SOURCES["Hacker News"], timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"  Failed to reach Hacker News: {e}")
        return []

    soup     = BeautifulSoup(response.text, "html.parser")
    articles = []
    rows     = soup.select("tr.athing")

    for rank, row in enumerate(rows, start=1):
        try:
            title_tag = row.select_one("span.titleline > a")
            title     = title_tag.text.strip()
            url       = title_tag["href"]

            sibling      = row.find_next_sibling("tr")
            score_tag    = sibling.select_one("span.score")
            comments_tag = sibling.select_one("a[href*='item']:last-child")

            score    = int(score_tag.text.replace(" points", "")) if score_tag else 0
            comments = 0
            if comments_tag and "comment" in comments_tag.text:
                comments = int(comments_tag.text.split()[0])

            articles.append({
                "title":    title,
                "url":      url,
                "score":    score,
                "comments": comments,
                "rank":     rank,
                "domain":   get_domain(url),
                "source":   "Hacker News"
            })
        except Exception as e:
            print(f"  Skipping HN article: {e}")
            continue

    print(f"  Found {len(articles)} articles from Hacker News.")
    return articles

def scrape_bbc():
    print("  Scraping BBC News...")
    try:
        response = requests.get(SOURCES["BBC News"], timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"  Failed to reach BBC News: {e}")
        return []

    soup     = BeautifulSoup(response.text, "html.parser")
    articles = []
    seen     = set()

    headlines = soup.select("h3")

    for rank, tag in enumerate(headlines, start=1):
        try:
            title = tag.text.strip()
            if not title or title in seen:
                continue

            parent = tag.find_parent("a")
            if not parent:
                parent = tag.find_parent().find("a")

            url = parent["href"] if parent else "https://www.bbc.com/news"
            if url.startswith("/"):
                url = "https://www.bbc.com" + url

            seen.add(title)
            articles.append({
                "title":    title,
                "url":      url,
                "score":    0,
                "comments": 0,
                "rank":     rank,
                "domain":   "bbc.com",
                "source":   "BBC News"
            })
        except Exception as e:
            print(f"  Skipping BBC article: {e}")
            continue

    print(f"  Found {len(articles)} articles from BBC News.")
    return articles

def scrape():
    print("\nStarting scrape...")
    init_db()

    all_articles = []
    all_articles.extend(scrape_hackernews())
    all_articles.extend(scrape_bbc())

    if all_articles:
        new_count = save_articles(all_articles)
        print(f"  Total scraped: {len(all_articles)} — {new_count} new saved to database.\n")
    else:
        print("  No articles found.\n")

if __name__ == "__main__":
    scrape()