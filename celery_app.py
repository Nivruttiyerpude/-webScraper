from celery import Celery

app = Celery(
    "webscraper",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

app.conf.beat_schedule = {
    "scrape-every-30-minutes": {
        "task": "tasks.run_scrape_job",
        "schedule": 1800.0,  # 30 minutes in seconds
    },
}

app.conf.timezone = "UTC"
app.conf.imports = ("tasks",)