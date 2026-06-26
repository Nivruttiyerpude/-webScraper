from celery_app import app
from scraper import scrape
from exp import export_to_csv
from db import init_db, get_summary

@app.task
def run_scrape_job():
    print("\n" + "=" * 60)
    print(" CELERY TASK TRIGGERED")
    print("=" * 60)

    init_db()
    scrape()
    export_to_csv()
    show_dashboard()

    return "Scrape job completed."

def show_dashboard():
    total, top, recent = get_summary()

    print("\n" + "=" * 60)
    print(" SCRAPER DASHBOARD")
    print("=" * 60)
    print(f" Total Articles in Database : {total}")
    print("=" * 60)

    print("\n TOP 5 BY SCORE")
    print("-" * 60)
    for i, (title, score, source) in enumerate(top, start=1):
        short_title = title[:45] + "..." if len(title) > 45 else title
        print(f" {i}. [{score:>5} pts] [{source:<12}] {short_title}")

    print("\n 5 MOST RECENT")
    print("-" * 60)
    for i, (title, scraped_at, source) in enumerate(recent, start=1):
        short_title = title[:45] + "..." if len(title) > 45 else title
        print(f" {i}. [{scraped_at[:16]}] [{source:<12}] {short_title}")

    print("\n" + "=" * 60 + "\n")