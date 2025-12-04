#!/usr/bin/env python3
"""
Ransomware Data Scraper and Reporter
Main CLI interface
"""
import argparse
import sys
from datetime import datetime
from pathlib import Path

from src.database.db_manager import DatabaseManager
from src.scrapers.ransomware_live import RansomwareLiveScraper
from src.scrapers.ransomwatch import RansomwatchScraper
from src.scrapers.ransomlook import RansomlookScraper
from src.reports.ppt_generator import PowerPointReportGenerator
from src.utils.logger import setup_logger
from src.utils.industries import get_all_industries

logger = setup_logger('main')


def scrape_all(db: DatabaseManager):
    """Scrape data from all sources"""
    sources = [
        ('ransomware.live', RansomwareLiveScraper()),
        ('ransomwatch', RansomwatchScraper()),
        ('ransomlook', RansomlookScraper()),
    ]

    total_inserted = 0

    for source_name, scraper in sources:
        try:
            logger.info(f"\n{'='*60}")
            logger.info(f"Scraping from {source_name}")
            logger.info(f"{'='*60}")

            victims = scraper.scrape()
            inserted = db.insert_victims_bulk(victims)

            logger.info(f"Inserted {inserted} new victims from {source_name}")
            total_inserted += inserted

            db.log_scrape(source_name, 'success', len(victims))

        except Exception as e:
            logger.error(f"Error scraping {source_name}: {e}")
            db.log_scrape(source_name, 'error', 0, str(e))

        finally:
            scraper.close()

    logger.info(f"\n{'='*60}")
    logger.info(f"Total new victims inserted: {total_inserted}")
    logger.info(f"{'='*60}\n")


def scrape_source(db: DatabaseManager, source: str):
    """Scrape data from a specific source"""
    scrapers = {
        'ransomware.live': RansomwareLiveScraper,
        'ransomwatch': RansomwatchScraper,
        'ransomlook': RansomlookScraper,
    }

    if source not in scrapers:
        logger.error(f"Unknown source: {source}")
        logger.info(f"Available sources: {', '.join(scrapers.keys())}")
        return

    scraper = scrapers[source]()

    try:
        logger.info(f"Scraping from {source}")
        victims = scraper.scrape()
        inserted = db.insert_victims_bulk(victims)

        logger.info(f"Inserted {inserted} new victims from {source}")
        db.log_scrape(source, 'success', len(victims))

    except Exception as e:
        logger.error(f"Error scraping {source}: {e}")
        db.log_scrape(source, 'error', 0, str(e))

    finally:
        scraper.close()


def show_stats(db: DatabaseManager):
    """Display database statistics"""
    stats = db.get_statistics()

    print("\n" + "="*60)
    print("RANSOMWARE DATABASE STATISTICS")
    print("="*60)

    print(f"\nTotal Victims: {stats['total_victims']}")
    print(f"Total Ransomware Groups: {stats['total_groups']}")

    print("\n--- Victims by Region ---")
    for region, count in sorted(stats['by_region'].items(), key=lambda x: x[1], reverse=True):
        print(f"  {region}: {count}")

    print("\n--- Top 10 Ransomware Groups ---")
    for i, (group, count) in enumerate(stats['top_groups'].items(), 1):
        print(f"  {i}. {group}: {count} victims")

    print("\n--- Victims by Industry ---")
    for industry, count in sorted(stats['by_industry'].items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  {industry}: {count}")

    print("\n" + "="*60 + "\n")


def generate_report(db: DatabaseManager, args):
    """Generate PowerPoint report"""
    generator = PowerPointReportGenerator(db)

    if args.region:
        logger.info(f"Generating regional report for {args.region}")
        output = generator.generate_regional_report(
            region=args.region,
            start_date=args.start_date,
            end_date=args.end_date,
            output_path=args.output
        )
        logger.info(f"Report generated: {output}")

    elif args.industry:
        logger.info(f"Generating industry report for {args.industry}")
        output = generator.generate_industry_report(
            industry=args.industry,
            start_date=args.start_date,
            end_date=args.end_date,
            output_path=args.output
        )
        logger.info(f"Report generated: {output}")

    else:
        logger.error("Please specify either --region or --industry")
        sys.exit(1)


def list_victims(db: DatabaseManager, args):
    """List victims with filters"""
    victims = db.get_victims(
        region=args.region,
        industry=args.industry,
        start_date=args.start_date,
        end_date=args.end_date,
        group_name=args.group,
        limit=args.limit
    )

    if not victims:
        print("No victims found with the specified filters.")
        return

    print(f"\nFound {len(victims)} victims:\n")
    print(f"{'Victim':<40} {'Group':<25} {'Country':<15} {'Date':<12}")
    print("-" * 95)

    for v in victims:
        victim_name = v['victim_name'][:39] if v['victim_name'] else 'Unknown'
        group_name = v['group_name'][:24] if v['group_name'] else 'Unknown'
        country = v['country_code'] or 'N/A'
        date = v['discovered'][:10] if v['discovered'] else 'N/A'

        print(f"{victim_name:<40} {group_name:<25} {country:<15} {date:<12}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Ransomware Data Scraper and Reporter',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Scrape all sources
  python main.py scrape

  # Scrape specific source
  python main.py scrape --source ransomware.live

  # Show statistics
  python main.py stats

  # List recent victims
  python main.py list --limit 20

  # Generate APAC regional report
  python main.py report --region APAC

  # Generate Healthcare industry report
  python main.py report --industry Healthcare

  # Generate report with date range
  python main.py report --region EMEA --start-date 2024-01-01 --end-date 2024-12-31
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # Scrape command
    scrape_parser = subparsers.add_parser('scrape', help='Scrape data from sources')
    scrape_parser.add_argument('--source', choices=['ransomware.live', 'ransomwatch', 'ransomlook'],
                              help='Specific source to scrape (default: all)')

    # Stats command
    subparsers.add_parser('stats', help='Show database statistics')

    # List command
    list_parser = subparsers.add_parser('list', help='List victims')
    list_parser.add_argument('--region', choices=['APAC', 'EMEA', 'AMER'],
                            help='Filter by region')
    list_parser.add_argument('--industry', help='Filter by industry')
    list_parser.add_argument('--group', help='Filter by ransomware group')
    list_parser.add_argument('--start-date', help='Start date (YYYY-MM-DD)')
    list_parser.add_argument('--end-date', help='End date (YYYY-MM-DD)')
    list_parser.add_argument('--limit', type=int, default=50, help='Limit results (default: 50)')

    # Report command
    report_parser = subparsers.add_parser('report', help='Generate PowerPoint report')
    report_group = report_parser.add_mutually_exclusive_group(required=True)
    report_group.add_argument('--region', choices=['APAC', 'EMEA', 'AMER'],
                             help='Generate regional report')
    report_group.add_argument('--industry', help='Generate industry report')
    report_parser.add_argument('--start-date', help='Start date (YYYY-MM-DD)')
    report_parser.add_argument('--end-date', help='End date (YYYY-MM-DD)')
    report_parser.add_argument('--output', help='Output file path')

    # Industries command
    industries_parser = subparsers.add_parser('industries', help='List available industries')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Initialize database
    db = DatabaseManager()

    # Execute command
    if args.command == 'scrape':
        if args.source:
            scrape_source(db, args.source)
        else:
            scrape_all(db)

    elif args.command == 'stats':
        show_stats(db)

    elif args.command == 'list':
        list_victims(db, args)

    elif args.command == 'report':
        generate_report(db, args)

    elif args.command == 'industries':
        industries = get_all_industries()
        print("\nAvailable Industries:")
        for industry in sorted(industries):
            print(f"  - {industry}")
        print()


if __name__ == '__main__':
    main()
