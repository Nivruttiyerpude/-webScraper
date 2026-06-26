import csv
from datetime import datetime
from db import get_all_articles

def export_to_csv():
    articles = get_all_articles()

    if not articles:
        print("  No data found in database to export.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = f"articles_{timestamp}.csv"

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Title", "URL", "Score", "Comments", "Rank", "Domain", "Source", "Scraped At"])
        writer.writerows(articles)

    print(f"  Exported {len(articles)} articles to {filename}")
    return filename

if __name__ == "__main__":
    export_to_csv()