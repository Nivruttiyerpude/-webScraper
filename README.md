# WebScraper — Automated Web Scraper with Scheduler

An automated web scraper that collects news articles from multiple sources, stores them in a database and exports to CSV on a schedule using Celery.

## Features
- Scrapes multiple sources — Hacker News and BBC News
- Stores articles in SQLite database automatically
- Exports data to CSV with timestamp in filename
- Runs on a 30 minute schedule automatically via Celery Beat
- Duplicate detection — never saves the same article twice
- Terminal dashboard showing top articles by score and most recent

## Data Collected
- Article title
- URL
- Score / upvotes
- Comment count
- Rank on page
- Domain
- Source
- Timestamp

## Technologies
Python, BeautifulSoup, Requests, Selenium, Celery, Redis, SQLite

## Project Structure
- scraper.py — scraping logic for all sources
- tasks.py — Celery task definition
- celery_app.py — Celery app configuration and schedule
- db.py — database setup and operations
- exp.py — CSV export

## Requirements
This project uses Celery for task scheduling, which requires a Redis-compatible broker.

- Windows — Memurai (Redis-compatible server for Windows)
- Mac/Linux — Redis

## Setup
1. Install Memurai (Windows) or Redis (Mac/Linux) and ensure it's running on port 6379
2. Install dependencies: `pip install -r reqs.txt`
3. Start the Celery worker:
   `celery -A celery_app worker --loglevel=info --pool=solo`
4. Start Celery Beat (in a separate terminal):
   `celery -A celery_app beat --loglevel=info`

The scraper will run immediately on first trigger and then automatically every 30 minutes.