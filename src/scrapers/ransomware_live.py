"""Scraper for ransomware.live API"""
from typing import List, Dict, Any
from datetime import datetime

from .base_scraper import BaseScraper
from ..utils.config import RANSOMWARE_LIVE_API
from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class RansomwareLiveScraper(BaseScraper):
    """Scraper for ransomware.live API"""

    def __init__(self):
        super().__init__('ransomware.live')
        self.api_base = RANSOMWARE_LIVE_API

    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape victim data from ransomware.live API.

        Returns:
            List of victim dictionaries
        """
        logger.info(f"Starting scrape from {self.source_name}")
        victims = []

        try:
            # Get all victims
            url = f"{self.api_base}/victims"
            response = self._make_request(url)
            data = response.json()

            logger.info(f"Retrieved {len(data)} victims from {self.source_name}")

            for item in data:
                victim = self._parse_victim(item)
                if victim:
                    victims.append(victim)

        except Exception as e:
            logger.error(f"Error scraping {self.source_name}: {e}")
            raise

        logger.info(f"Successfully scraped {len(victims)} victims from {self.source_name}")
        return victims

    def _parse_victim(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse victim data from API response.

        Args:
            data: Raw victim data from API

        Returns:
            Standardized victim dictionary
        """
        try:
            victim = {
                'victim_name': data.get('victim'),
                'group_name': data.get('group'),
                'discovered': self._parse_date(data.get('discovered')),
                'attack_date': self._parse_date(data.get('attackdate')),
                'published_date': self._parse_date(data.get('published')),
                'country_code': data.get('country'),
                'description': data.get('description'),
                'website': data.get('website'),
                'post_url': data.get('post_url'),
                'source': self.source_name,
                'source_id': str(data.get('id')) if data.get('id') else None,
            }

            # Add any additional metadata
            if data.get('activity'):
                victim['description'] = (victim.get('description') or '') + f" Activity: {data.get('activity')}"

            return victim

        except Exception as e:
            logger.warning(f"Error parsing victim: {e}")
            return None

    def _parse_date(self, date_str: str) -> str:
        """
        Parse date string to ISO format.

        Args:
            date_str: Date string from API

        Returns:
            ISO formatted date string or None
        """
        if not date_str:
            return None

        try:
            # Try parsing common date formats
            for fmt in ['%Y-%m-%d', '%Y-%m-%dT%H:%M:%S', '%Y-%m-%d %H:%M:%S']:
                try:
                    dt = datetime.strptime(date_str, fmt)
                    return dt.strftime('%Y-%m-%d %H:%M:%S')
                except ValueError:
                    continue

            # If all formats fail, return as-is
            return date_str

        except Exception as e:
            logger.warning(f"Error parsing date '{date_str}': {e}")
            return None

    def get_groups(self) -> List[Dict[str, Any]]:
        """
        Get list of ransomware groups from API.

        Returns:
            List of group dictionaries
        """
        try:
            url = f"{self.api_base}/groups"
            response = self._make_request(url)
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching groups: {e}")
            return []
