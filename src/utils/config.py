"""Configuration settings for the ransomware scraper"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent.parent

# Database configuration
DATABASE_PATH = os.getenv('RANSOME_DB_PATH', str(BASE_DIR / 'ransomware_data.db'))
SCHEMA_PATH = BASE_DIR / 'schema.sql'

# API endpoints
RANSOMWARE_LIVE_API = "https://api.ransomware.live/v2"
RANSOMWARE_LIVE_DATA = "https://data.ransomware.live"
RANSOMWATCH_POSTS = "https://ransomwhat.telemetry.ltd/posts"
RANSOMWATCH_GROUPS = "https://ransomwhat.telemetry.ltd/groups"
RANSOMLOOK_API = "https://www.ransomlook.io/api"

# Scraping configuration
REQUEST_TIMEOUT = 30  # seconds
REQUEST_RETRIES = 3
REQUEST_DELAY = 1  # seconds between requests

# Logging configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = BASE_DIR / 'scraper.log'

# Report configuration
REPORTS_DIR = BASE_DIR / 'reports'
REPORTS_DIR.mkdir(exist_ok=True)
