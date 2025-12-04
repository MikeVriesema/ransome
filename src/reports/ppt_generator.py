"""PowerPoint report generator for ransomware data"""
from typing import List, Dict, Any, Optional
from datetime import datetime
from pathlib import Path
from collections import Counter

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

from ..database.db_manager import DatabaseManager
from ..utils.config import REPORTS_DIR
from ..utils.logger import setup_logger
from ..utils.regions import REGION_MAPPING
from ..utils.industries import get_all_industries

logger = setup_logger(__name__)


class PowerPointReportGenerator:
    """Generate PowerPoint reports for ransomware victim data"""

    def __init__(self, db_manager: DatabaseManager):
        """
        Initialize PowerPoint report generator.

        Args:
            db_manager: Database manager instance
        """
        self.db = db_manager

    def generate_regional_report(self, region: str, start_date: str = None,
                                end_date: str = None, output_path: str = None) -> str:
        """
        Generate a regional report for APAC, EMEA, or AMER.

        Args:
            region: Region name (APAC, EMEA, AMER)
            start_date: Optional start date filter
            end_date: Optional end date filter
            output_path: Optional output file path

        Returns:
            Path to generated report
        """
        logger.info(f"Generating {region} regional report")

        # Get data
        victims = self.db.get_victims(region=region, start_date=start_date, end_date=end_date)

        if not victims:
            logger.warning(f"No victims found for region {region}")

        # Create presentation
        prs = Presentation()
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)

        # Title slide
        self._add_title_slide(prs, f"{region} Ransomware Threat Report",
                            f"Period: {start_date or 'All'} to {end_date or 'Present'}")

        # Executive Summary
        self._add_executive_summary_slide(prs, victims, region)

        # Victims by Country
        self._add_victims_by_country_slide(prs, victims, region)

        # Victims by Industry
        self._add_victims_by_industry_slide(prs, victims, region)

        # Top Ransomware Groups
        self._add_top_groups_slide(prs, victims, region)

        # Timeline slide
        self._add_timeline_slide(prs, victims, region)

        # Detailed victims table
        self._add_victims_table_slide(prs, victims[:20], region)  # Top 20

        # Save presentation
        if not output_path:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = REPORTS_DIR / f"{region}_Report_{timestamp}.pptx"
        else:
            output_path = Path(output_path)

        prs.save(str(output_path))
        logger.info(f"Report saved to {output_path}")
        return str(output_path)

    def generate_industry_report(self, industry: str, start_date: str = None,
                                end_date: str = None, output_path: str = None) -> str:
        """
        Generate an industry-specific report.

        Args:
            industry: Industry name
            start_date: Optional start date filter
            end_date: Optional end date filter
            output_path: Optional output file path

        Returns:
            Path to generated report
        """
        logger.info(f"Generating {industry} industry report")

        # Get data
        victims = self.db.get_victims(industry=industry, start_date=start_date, end_date=end_date)

        if not victims:
            logger.warning(f"No victims found for industry {industry}")

        # Create presentation
        prs = Presentation()
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)

        # Title slide
        self._add_title_slide(prs, f"{industry} Ransomware Threat Report",
                            f"Period: {start_date or 'All'} to {end_date or 'Present'}")

        # Executive Summary
        self._add_executive_summary_slide(prs, victims, industry)

        # Regional Distribution
        self._add_regional_distribution_slide(prs, victims, industry)

        # Top Ransomware Groups
        self._add_top_groups_slide(prs, victims, industry)

        # Timeline slide
        self._add_timeline_slide(prs, victims, industry)

        # Detailed victims table
        self._add_victims_table_slide(prs, victims[:20], industry)  # Top 20

        # Save presentation
        if not output_path:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            safe_industry = industry.replace(' ', '_').replace('&', 'and')
            output_path = REPORTS_DIR / f"{safe_industry}_Report_{timestamp}.pptx"
        else:
            output_path = Path(output_path)

        prs.save(str(output_path))
        logger.info(f"Report saved to {output_path}")
        return str(output_path)

    def _add_title_slide(self, prs: Presentation, title: str, subtitle: str):
        """Add title slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

        # Title
        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(44)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Subtitle
        subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(0.5))
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.text = subtitle
        subtitle_frame.paragraphs[0].font.size = Pt(24)
        subtitle_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Footer
        footer_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(0.5))
        footer_frame = footer_box.text_frame
        footer_frame.text = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        footer_frame.paragraphs[0].font.size = Pt(12)
        footer_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    def _add_executive_summary_slide(self, prs: Presentation, victims: List[Dict], context: str):
        """Add executive summary slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and content

        title = slide.shapes.title
        title.text = "Executive Summary"

        # Calculate statistics
        total_victims = len(victims)
        unique_groups = len(set(v['group_name'] for v in victims if v.get('group_name')))

        countries = [v['country_code'] for v in victims if v.get('country_code')]
        unique_countries = len(set(countries))

        industries = [v['industry'] for v in victims if v.get('industry')]
        unique_industries = len(set(industries))

        # Add content
        content_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
        tf = content_box.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = f"Total Ransomware Victims: {total_victims}"
        p.font.size = Pt(24)
        p.space_after = Pt(12)

        p = tf.add_paragraph()
        p.text = f"Unique Ransomware Groups: {unique_groups}"
        p.font.size = Pt(20)
        p.space_after = Pt(12)

        p = tf.add_paragraph()
        p.text = f"Countries Affected: {unique_countries}"
        p.font.size = Pt(20)
        p.space_after = Pt(12)

        p = tf.add_paragraph()
        p.text = f"Industries Affected: {unique_industries}"
        p.font.size = Pt(20)
        p.space_after = Pt(12)

        # Top group
        if victims:
            group_counts = Counter(v['group_name'] for v in victims if v.get('group_name'))
            if group_counts:
                top_group, top_count = group_counts.most_common(1)[0]
                p = tf.add_paragraph()
                p.text = f"Most Active Group: {top_group} ({top_count} victims)"
                p.font.size = Pt(18)

    def _add_victims_by_country_slide(self, prs: Presentation, victims: List[Dict], region: str):
        """Add victims by country chart slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title only

        title = slide.shapes.title
        title.text = f"Victims by Country - {region}"

        # Count by country
        country_counts = Counter(v['country_name'] or v['country_code'] or 'Unknown'
                                for v in victims)

        if country_counts:
            # Get top 10 countries
            top_countries = country_counts.most_common(10)

            # Create chart data
            chart_data = CategoryChartData()
            chart_data.categories = [country for country, _ in top_countries]
            chart_data.add_series('Victims', [count for _, count in top_countries])

            # Add chart
            x, y, cx, cy = Inches(1), Inches(2), Inches(8), Inches(4.5)
            chart = slide.shapes.add_chart(
                XL_CHART_TYPE.COLUMN_CLUSTERED, x, y, cx, cy, chart_data
            ).chart

            chart.has_legend = False

    def _add_victims_by_industry_slide(self, prs: Presentation, victims: List[Dict], context: str):
        """Add victims by industry chart slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title only

        title = slide.shapes.title
        title.text = "Victims by Industry"

        # Count by industry
        industry_counts = Counter(v['industry'] or 'Unknown' for v in victims)

        if industry_counts:
            # Get top 10 industries
            top_industries = industry_counts.most_common(10)

            # Create chart data
            chart_data = CategoryChartData()
            chart_data.categories = [industry for industry, _ in top_industries]
            chart_data.add_series('Victims', [count for _, count in top_industries])

            # Add chart
            x, y, cx, cy = Inches(1), Inches(2), Inches(8), Inches(4.5)
            chart = slide.shapes.add_chart(
                XL_CHART_TYPE.BAR_CLUSTERED, x, y, cx, cy, chart_data
            ).chart

            chart.has_legend = False

    def _add_regional_distribution_slide(self, prs: Presentation, victims: List[Dict], industry: str):
        """Add regional distribution chart slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title only

        title = slide.shapes.title
        title.text = f"Regional Distribution - {industry}"

        # Count by region
        region_counts = Counter(v['region'] or 'Unknown' for v in victims)

        if region_counts:
            # Create chart data
            chart_data = CategoryChartData()
            chart_data.categories = list(region_counts.keys())
            chart_data.add_series('Victims', list(region_counts.values()))

            # Add chart
            x, y, cx, cy = Inches(2.5), Inches(2), Inches(5), Inches(4.5)
            chart = slide.shapes.add_chart(
                XL_CHART_TYPE.PIE, x, y, cx, cy, chart_data
            ).chart

            chart.has_legend = True

    def _add_top_groups_slide(self, prs: Presentation, victims: List[Dict], context: str):
        """Add top ransomware groups chart slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title only

        title = slide.shapes.title
        title.text = "Top Ransomware Groups"

        # Count by group
        group_counts = Counter(v['group_name'] or 'Unknown' for v in victims)

        if group_counts:
            # Get top 10 groups
            top_groups = group_counts.most_common(10)

            # Create chart data
            chart_data = CategoryChartData()
            chart_data.categories = [group for group, _ in top_groups]
            chart_data.add_series('Victims', [count for _, count in top_groups])

            # Add chart
            x, y, cx, cy = Inches(1), Inches(2), Inches(8), Inches(4.5)
            chart = slide.shapes.add_chart(
                XL_CHART_TYPE.BAR_CLUSTERED, x, y, cx, cy, chart_data
            ).chart

            chart.has_legend = False

    def _add_timeline_slide(self, prs: Presentation, victims: List[Dict], context: str):
        """Add timeline chart slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title only

        title = slide.shapes.title
        title.text = "Attack Timeline"

        # Group by month
        from collections import defaultdict
        monthly_counts = defaultdict(int)

        for v in victims:
            date = v.get('discovered') or v.get('attack_date')
            if date:
                try:
                    dt = datetime.strptime(date, '%Y-%m-%d %H:%M:%S')
                    month_key = dt.strftime('%Y-%m')
                    monthly_counts[month_key] += 1
                except:
                    continue

        if monthly_counts:
            # Sort by date
            sorted_months = sorted(monthly_counts.items())

            # Get last 12 months or all if less
            recent_months = sorted_months[-12:]

            # Create chart data
            chart_data = CategoryChartData()
            chart_data.categories = [month for month, _ in recent_months]
            chart_data.add_series('Victims', [count for _, count in recent_months])

            # Add chart
            x, y, cx, cy = Inches(1), Inches(2), Inches(8), Inches(4.5)
            chart = slide.shapes.add_chart(
                XL_CHART_TYPE.LINE, x, y, cx, cy, chart_data
            ).chart

            chart.has_legend = False

    def _add_victims_table_slide(self, prs: Presentation, victims: List[Dict], context: str):
        """Add victims table slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title only

        title = slide.shapes.title
        title.text = f"Recent Victims - {context}"

        if not victims:
            return

        # Add table
        rows = min(len(victims) + 1, 11)  # Max 10 victims + header
        cols = 4

        left = Inches(0.5)
        top = Inches(1.5)
        width = Inches(9)
        height = Inches(5)

        table = slide.shapes.add_table(rows, cols, left, top, width, height).table

        # Set column widths
        table.columns[0].width = Inches(2.5)  # Victim
        table.columns[1].width = Inches(2)    # Group
        table.columns[2].width = Inches(2.5)  # Country
        table.columns[3].width = Inches(2)    # Date

        # Header row
        headers = ['Victim', 'Ransomware Group', 'Country', 'Date']
        for col, header in enumerate(headers):
            cell = table.cell(0, col)
            cell.text = header
            cell.text_frame.paragraphs[0].font.bold = True
            cell.text_frame.paragraphs[0].font.size = Pt(12)

        # Data rows
        for row, victim in enumerate(victims[:10], start=1):
            # Victim name
            table.cell(row, 0).text = victim.get('victim_name', 'Unknown')[:40]
            table.cell(row, 0).text_frame.paragraphs[0].font.size = Pt(10)

            # Group name
            table.cell(row, 1).text = victim.get('group_name', 'Unknown')[:30]
            table.cell(row, 1).text_frame.paragraphs[0].font.size = Pt(10)

            # Country
            country = victim.get('country_name') or victim.get('country_code') or 'Unknown'
            table.cell(row, 2).text = country[:30]
            table.cell(row, 2).text_frame.paragraphs[0].font.size = Pt(10)

            # Date
            date = victim.get('discovered') or victim.get('attack_date') or 'Unknown'
            if date and date != 'Unknown':
                try:
                    dt = datetime.strptime(date, '%Y-%m-%d %H:%M:%S')
                    date = dt.strftime('%Y-%m-%d')
                except:
                    pass
            table.cell(row, 3).text = date
            table.cell(row, 3).text_frame.paragraphs[0].font.size = Pt(10)
