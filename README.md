# Ransomware Data Scraper and Reporter

A comprehensive Python application for scraping ransomware victim data from public sources and generating detailed PowerPoint reports by region and industry.

## Features

- **Multi-Source Data Collection**: Scrapes data from three public ransomware tracking sources:
  - [ransomware.live](https://ransomware.live) - Comprehensive ransomware victim tracker
  - [ransomwatch](https://ransomwatch.telemetry.ltd) - Transparent ransomware claim tracker
  - [ransomlook.io](https://ransomlook.io) - Open ransomware intelligence platform

- **Local SQLite Database**: Stores all victim data locally with:
  - Automatic deduplication
  - Regional classification (APAC, EMEA, AMER)
  - Industry classification using keyword matching
  - Comprehensive metadata tracking

- **PowerPoint Report Generation**: Creates professional reports with:
  - Regional breakdowns (APAC, EMEA, AMER)
  - Industry-specific analysis
  - Charts and visualizations
  - Timeline analysis
  - Top ransomware groups

- **CLI Interface**: Easy-to-use command-line interface for:
  - Scraping data from sources
  - Viewing statistics
  - Listing victims with filters
  - Generating reports

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
cd ransome
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. The database will be automatically created on first run.

## Usage

### Scraping Data

Scrape from all sources:
```bash
python main.py scrape
```

Scrape from a specific source:
```bash
python main.py scrape --source ransomware.live
python main.py scrape --source ransomwatch
python main.py scrape --source ransomlook
```

### Viewing Statistics

Display database statistics:
```bash
python main.py stats
```

This shows:
- Total victims and groups
- Breakdown by region
- Top 10 ransomware groups
- Breakdown by industry

### Listing Victims

List recent victims (default 50):
```bash
python main.py list
```

Filter by region:
```bash
python main.py list --region APAC
python main.py list --region EMEA
python main.py list --region AMER
```

Filter by industry:
```bash
python main.py list --industry Healthcare
python main.py list --industry "Financial Services"
python main.py list --industry Technology
```

Filter by date range:
```bash
python main.py list --start-date 2024-01-01 --end-date 2024-12-31
```

Filter by ransomware group:
```bash
python main.py list --group lockbit
```

Combine filters and limit results:
```bash
python main.py list --region APAC --industry Healthcare --limit 20
```

### Generating Reports

Generate a regional report:
```bash
python main.py report --region APAC
python main.py report --region EMEA
python main.py report --region AMER
```

Generate an industry report:
```bash
python main.py report --industry Healthcare
python main.py report --industry "Financial Services"
python main.py report --industry Manufacturing
```

Generate report with date range:
```bash
python main.py report --region EMEA --start-date 2024-01-01 --end-date 2024-12-31
```

Specify output file:
```bash
python main.py report --region APAC --output my_report.pptx
```

### List Available Industries

View all available industry classifications:
```bash
python main.py industries
```

## Project Structure

```
ransome/
├── main.py                 # Main CLI interface
├── schema.sql             # Database schema
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── src/
│   ├── __init__.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── db_manager.py          # Database operations
│   ├── scrapers/
│   │   ├── __init__.py
│   │   ├── base_scraper.py        # Base scraper class
│   │   ├── ransomware_live.py     # ransomware.live scraper
│   │   ├── ransomwatch.py         # ransomwatch scraper
│   │   └── ransomlook.py          # ransomlook scraper
│   ├── reports/
│   │   ├── __init__.py
│   │   └── ppt_generator.py       # PowerPoint generator
│   └── utils/
│       ├── __init__.py
│       ├── config.py              # Configuration settings
│       ├── logger.py              # Logging setup
│       ├── regions.py             # Region mapping
│       └── industries.py          # Industry classification
├── reports/                # Generated reports (created automatically)
├── ransomware_data.db     # SQLite database (created on first run)
└── scraper.log           # Application logs
```

## Database Schema

The SQLite database includes three main tables:

### ransomware_groups
- Stores information about ransomware groups
- Tracks metadata and capabilities

### victims
- Stores victim information
- Includes region, industry, and source data
- Auto-deduplicates based on hash

### scrape_logs
- Tracks scraping operations
- Records success/failure status

## Regional Classification

Victims are automatically classified into three regions:

- **APAC** (Asia-Pacific): Australia, Japan, China, India, Singapore, etc.
- **EMEA** (Europe, Middle East, Africa): UK, Germany, France, UAE, South Africa, etc.
- **AMER** (Americas): USA, Canada, Brazil, Mexico, Argentina, etc.

## Industry Classification

The system automatically classifies victims into industries based on keywords:

- Healthcare
- Financial Services
- Manufacturing
- Technology
- Retail
- Education
- Government
- Energy & Utilities
- Transportation & Logistics
- Construction & Real Estate
- Legal Services
- Media & Entertainment
- Telecommunications
- Hospitality & Food Services
- Professional Services
- Agriculture

## Configuration

Environment variables (optional):

- `RANSOME_DB_PATH`: Path to SQLite database (default: `./ransomware_data.db`)
- `LOG_LEVEL`: Logging level (default: `INFO`)

## Data Sources

This tool uses only **public, non-dark web sources** for security research purposes:

1. **ransomware.live** ([https://ransomware.live](https://ransomware.live))
   - Public API at `https://api.ransomware.live/v2`
   - No authentication required
   - Provides victim data, group information, and attack metadata

2. **ransomwatch** ([https://ransomwatch.telemetry.ltd](https://ransomwatch.telemetry.ltd))
   - JSON endpoints for posts and groups
   - Transparent ransomware claim tracker
   - Open-source project on GitHub

3. **ransomlook.io** ([https://ransomlook.io](https://ransomlook.io))
   - Public API with CC BY 4.0 license
   - Open ransomware intelligence
   - No API key required

## Report Outputs

PowerPoint reports include:

- **Title Slide**: Report context and date range
- **Executive Summary**: High-level statistics
- **Victims by Country**: Top affected countries (chart)
- **Victims by Industry**: Industry breakdown (chart)
- **Regional Distribution**: Geographic spread (pie chart for industry reports)
- **Top Ransomware Groups**: Most active groups (chart)
- **Attack Timeline**: Monthly trend analysis (line chart)
- **Detailed Victims Table**: Recent victims with details

Reports are saved to the `reports/` directory with timestamps.

## Logging

The application logs to both console and file:

- Console: INFO level and above
- File (`scraper.log`): DEBUG level and above

## Error Handling

- Automatic retry with exponential backoff for network requests
- Duplicate detection prevents re-inserting the same victim
- Graceful error handling with detailed logging
- Transaction-based database operations

## Best Practices

1. **Regular Scraping**: Run scraping daily or weekly to stay updated
2. **Backup Database**: Regularly backup `ransomware_data.db`
3. **Review Logs**: Check `scraper.log` for any issues
4. **Update Reports**: Generate fresh reports before presentations

## Limitations

- Industry classification is keyword-based and may not be 100% accurate
- Country/region data depends on source data quality
- Some victims may not have complete metadata
- API availability depends on external sources

## Security & Ethics

This tool is designed for:
- Security research
- Threat intelligence
- Defensive security purposes
- Educational use

**Important**:
- Only uses public, non-dark web sources
- Does not access or scrape actual leak sites
- Respects rate limits and robots.txt
- Uses responsible user agent identification

## Contributing

Contributions are welcome! Areas for improvement:

- Additional data sources
- Enhanced industry classification
- More report templates
- Data enrichment from threat intelligence feeds
- Export to other formats (CSV, JSON, Excel)

## License

This project is for educational and security research purposes.

## Support

For issues or questions:
1. Check the logs in `scraper.log`
2. Review the source code documentation
3. Ensure all dependencies are installed
4. Verify internet connectivity to data sources

## Acknowledgments

Data sources:
- [ransomware.live](https://ransomware.live) by Julien Mousqueton
- [ransomwatch](https://github.com/joshhighet/ransomwatch) by Josh Highet
- [ransomlook.io](https://ransomlook.io) by CIRCL
