"""Base scraper class for all data sources"""
import time
import requests
from abc import ABC, abstractmethod
from typing import List, Dict, Any

from ..utils.config import REQUEST_TIMEOUT, REQUEST_RETRIES, REQUEST_DELAY
from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class BaseScraper(ABC):
    """Abstract base class for scrapers"""

    def __init__(self, source_name: str):
        """
        Initialize base scraper.

        Args:
            source_name: Name of the data source
        """
        self.source_name = source_name
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'RansomwareResearchBot/1.0 (Security Research)'
        })

    def _make_request(self, url: str, method: str = 'GET', **kwargs) -> requests.Response:
        """
        Make HTTP request with retry logic.

        Args:
            url: URL to request
            method: HTTP method
            **kwargs: Additional arguments for requests

        Returns:
            Response object

        Raises:
            requests.RequestException: If request fails after retries
        """
        kwargs.setdefault('timeout', REQUEST_TIMEOUT)

        for attempt in range(REQUEST_RETRIES):
            try:
                logger.debug(f"Requesting {url} (attempt {attempt + 1}/{REQUEST_RETRIES})")
                response = self.session.request(method, url, **kwargs)
                response.raise_for_status()
                time.sleep(REQUEST_DELAY)  # Rate limiting
                return response
            except requests.RequestException as e:
                logger.warning(f"Request failed (attempt {attempt + 1}/{REQUEST_RETRIES}): {e}")
                if attempt == REQUEST_RETRIES - 1:
                    raise
                time.sleep(REQUEST_DELAY * (attempt + 1))  # Exponential backoff

    @abstractmethod
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape data from the source.

        Returns:
            List of victim dictionaries

        This method must be implemented by subclasses.
        """
        pass

    def close(self):
        """Close the session"""
        self.session.close()
