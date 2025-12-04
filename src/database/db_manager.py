"""Database manager for ransomware victim data"""
import sqlite3
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List, Any
from contextlib import contextmanager

from ..utils.config import DATABASE_PATH, SCHEMA_PATH
from ..utils.logger import setup_logger
from ..utils.regions import get_region, get_country_name
from ..utils.industries import classify_industry

logger = setup_logger(__name__)


class DatabaseManager:
    """Manages SQLite database operations for ransomware data"""

    def __init__(self, db_path: str = DATABASE_PATH):
        """Initialize database manager"""
        self.db_path = db_path
        self.initialize_database()

    @contextmanager
    def get_connection(self):
        """Context manager for database connections"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            logger.error(f"Database error: {e}")
            raise
        finally:
            conn.close()

    def initialize_database(self):
        """Initialize database with schema"""
        if Path(self.db_path).exists():
            logger.info(f"Database already exists at {self.db_path}")
            return

        logger.info(f"Creating new database at {self.db_path}")

        if not SCHEMA_PATH.exists():
            raise FileNotFoundError(f"Schema file not found: {SCHEMA_PATH}")

        with open(SCHEMA_PATH, 'r') as f:
            schema_sql = f.read()

        with self.get_connection() as conn:
            conn.executescript(schema_sql)

        logger.info("Database initialized successfully")

    def _generate_hash(self, victim_data: Dict[str, Any]) -> str:
        """Generate a unique hash for victim data to avoid duplicates"""
        # Create hash from key fields
        hash_string = f"{victim_data.get('victim_name', '')}|" \
                     f"{victim_data.get('group_name', '')}|" \
                     f"{victim_data.get('discovered', '')}|" \
                     f"{victim_data.get('source', '')}"
        return hashlib.sha256(hash_string.encode()).hexdigest()

    def get_or_create_group(self, group_name: str, meta: str = None) -> int:
        """
        Get existing group ID or create new group.

        Args:
            group_name: Name of the ransomware group
            meta: Optional metadata about the group

        Returns:
            Group ID
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()

            # Try to get existing group
            cursor.execute("SELECT id FROM ransomware_groups WHERE name = ?", (group_name,))
            row = cursor.fetchone()

            if row:
                return row[0]

            # Create new group
            cursor.execute(
                "INSERT INTO ransomware_groups (name, meta) VALUES (?, ?)",
                (group_name, meta)
            )
            return cursor.lastrowid

    def insert_victim(self, victim_data: Dict[str, Any]) -> bool:
        """
        Insert victim data into database.

        Args:
            victim_data: Dictionary containing victim information

        Returns:
            True if inserted, False if duplicate
        """
        # Generate hash to check for duplicates
        data_hash = self._generate_hash(victim_data)

        with self.get_connection() as conn:
            cursor = conn.cursor()

            # Check if already exists
            cursor.execute("SELECT id FROM victims WHERE data_hash = ?", (data_hash,))
            if cursor.fetchone():
                logger.debug(f"Duplicate victim skipped: {victim_data.get('victim_name')}")
                return False

            # Get or create group
            group_id = self.get_or_create_group(
                victim_data.get('group_name', 'Unknown'),
                victim_data.get('group_meta')
            )

            # Determine region from country code
            country_code = victim_data.get('country_code', '').upper() if victim_data.get('country_code') else None
            region = get_region(country_code) if country_code else 'UNKNOWN'
            country_name = get_country_name(country_code) if country_code else None

            # Classify industry
            industry = classify_industry(
                victim_data.get('victim_name', ''),
                victim_data.get('description', '')
            )

            # Insert victim
            cursor.execute("""
                INSERT INTO victims (
                    victim_name, group_id, discovered, attack_date, published_date,
                    country_code, country_name, region, industry, description,
                    leak_size, website, post_url, post_title, source, source_id, data_hash
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                victim_data.get('victim_name'),
                group_id,
                victim_data.get('discovered'),
                victim_data.get('attack_date'),
                victim_data.get('published_date'),
                country_code,
                country_name,
                region,
                industry,
                victim_data.get('description'),
                victim_data.get('leak_size'),
                victim_data.get('website'),
                victim_data.get('post_url'),
                victim_data.get('post_title'),
                victim_data.get('source'),
                victim_data.get('source_id'),
                data_hash
            ))

            logger.info(f"Inserted victim: {victim_data.get('victim_name')} ({victim_data.get('source')})")
            return True

    def insert_victims_bulk(self, victims: List[Dict[str, Any]]) -> int:
        """
        Insert multiple victims in bulk.

        Args:
            victims: List of victim dictionaries

        Returns:
            Number of victims inserted
        """
        inserted = 0
        for victim in victims:
            if self.insert_victim(victim):
                inserted += 1
        return inserted

    def log_scrape(self, source: str, status: str, records_fetched: int = 0, error_message: str = None):
        """
        Log a scraping operation.

        Args:
            source: Data source name
            status: success or error
            records_fetched: Number of records fetched
            error_message: Optional error message
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO scrape_logs (source, status, records_fetched, error_message)
                VALUES (?, ?, ?, ?)
            """, (source, status, records_fetched, error_message))
            logger.debug(f"Logged scrape: {source} - {status}")

    def get_victims(self, region: str = None, industry: str = None,
                   start_date: str = None, end_date: str = None,
                   group_name: str = None, limit: int = None) -> List[Dict[str, Any]]:
        """
        Query victims with filters.

        Args:
            region: Filter by region (APAC, EMEA, AMER)
            industry: Filter by industry
            start_date: Filter by start date (ISO format)
            end_date: Filter by end date (ISO format)
            group_name: Filter by ransomware group
            limit: Limit number of results

        Returns:
            List of victim dictionaries
        """
        query = "SELECT * FROM victim_summary WHERE 1=1"
        params = []

        if region:
            query += " AND region = ?"
            params.append(region)

        if industry:
            query += " AND industry = ?"
            params.append(industry)

        if start_date:
            query += " AND discovered >= ?"
            params.append(start_date)

        if end_date:
            query += " AND discovered <= ?"
            params.append(end_date)

        if group_name:
            query += " AND group_name = ?"
            params.append(group_name)

        query += " ORDER BY discovered DESC"

        if limit:
            query += " LIMIT ?"
            params.append(limit)

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return [dict(row) for row in cursor.fetchall()]

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get database statistics.

        Returns:
            Dictionary with statistics
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()

            stats = {}

            # Total victims
            cursor.execute("SELECT COUNT(*) FROM victims")
            stats['total_victims'] = cursor.fetchone()[0]

            # Total groups
            cursor.execute("SELECT COUNT(*) FROM ransomware_groups")
            stats['total_groups'] = cursor.fetchone()[0]

            # Victims by region
            cursor.execute("""
                SELECT region, COUNT(*) as count
                FROM victims
                GROUP BY region
                ORDER BY count DESC
            """)
            stats['by_region'] = dict(cursor.fetchall())

            # Victims by industry
            cursor.execute("""
                SELECT industry, COUNT(*) as count
                FROM victims
                WHERE industry IS NOT NULL
                GROUP BY industry
                ORDER BY count DESC
            """)
            stats['by_industry'] = dict(cursor.fetchall())

            # Top groups
            cursor.execute("""
                SELECT g.name, COUNT(v.id) as count
                FROM ransomware_groups g
                JOIN victims v ON g.id = v.group_id
                GROUP BY g.id
                ORDER BY count DESC
                LIMIT 10
            """)
            stats['top_groups'] = dict(cursor.fetchall())

            return stats
