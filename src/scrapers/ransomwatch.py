"""Scraper for ransomwatch data"""
from typing import List, Dict, Any
from datetime import datetime

from .base_scraper import BaseScraper
from ..utils.config import RANSOMWATCH_POSTS, RANSOMWATCH_GROUPS
from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class RansomwatchScraper(BaseScraper):
    """Scraper for ransomwatch JSON endpoints"""

    def __init__(self):
        super().__init__('ransomwatch')

    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape victim data from ransomwatch.

        Returns:
            List of victim dictionaries
        """
        logger.info(f"Starting scrape from {self.source_name}")
        victims = []

        try:
            # Get posts (victims)
            response = self._make_request(RANSOMWATCH_POSTS)
            posts = response.json()

            logger.info(f"Retrieved {len(posts)} posts from {self.source_name}")

            # Get groups for additional metadata
            groups_data = self._get_groups()

            for post in posts:
                victim = self._parse_victim(post, groups_data)
                if victim:
                    victims.append(victim)

        except Exception as e:
            logger.error(f"Error scraping {self.source_name}: {e}")
            raise

        logger.info(f"Successfully scraped {len(victims)} victims from {self.source_name}")
        return victims

    def _get_groups(self) -> Dict[str, Dict[str, Any]]:
        """
        Get groups data for additional metadata.

        Returns:
            Dictionary mapping group names to group data
        """
        try:
            response = self._make_request(RANSOMWATCH_GROUPS)
            groups = response.json()
            return {group.get('name'): group for group in groups if group.get('name')}
        except Exception as e:
            logger.warning(f"Error fetching groups: {e}")
            return {}

    def _parse_victim(self, post: Dict[str, Any], groups_data: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """
        Parse victim data from post.

        Args:
            post: Raw post data
            groups_data: Dictionary of group metadata

        Returns:
            Standardized victim dictionary
        """
        try:
            group_name = post.get('group_name')
            group_meta = groups_data.get(group_name, {})

            victim = {
                'victim_name': post.get('post_title', 'Unknown'),
                'group_name': group_name,
                'discovered': self._parse_date(post.get('discovered')),
                'post_title': post.get('post_title'),
                'post_url': post.get('post_url'),
                'source': self.source_name,
                'group_meta': group_meta.get('meta'),
            }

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
            # Ransomwatch typically uses ISO format already
            # Try to parse and reformat for consistency
            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        except Exception as e:
            logger.warning(f"Error parsing date '{date_str}': {e}")
            return date_str
