"""Industry classification utilities"""
import re
from typing import Optional

# Industry keywords for classification
INDUSTRY_KEYWORDS = {
    'Healthcare': [
        'health', 'hospital', 'medical', 'clinic', 'pharmacy', 'healthcare',
        'medicine', 'physician', 'dental', 'dentist', 'nursing', 'care home',
        'diagnostics', 'laboratory', 'radiology', 'therapeutics'
    ],
    'Financial Services': [
        'bank', 'finance', 'credit', 'insurance', 'investment', 'wealth',
        'capital', 'securities', 'mortgage', 'loan', 'financial', 'asset',
        'fund', 'treasury', 'payment', 'fintech', 'accounting', 'audit'
    ],
    'Manufacturing': [
        'manufacturing', 'factory', 'industrial', 'production', 'automotive',
        'machinery', 'assembly', 'fabrication', 'steel', 'metal', 'plastics',
        'chemicals', 'pharmaceutical', 'electronics', 'aerospace', 'textiles'
    ],
    'Technology': [
        'technology', 'software', 'tech', 'it services', 'cloud', 'saas',
        'digital', 'cybersecurity', 'data center', 'hosting', 'computing',
        'ai', 'artificial intelligence', 'iot', 'blockchain', 'platform'
    ],
    'Retail': [
        'retail', 'store', 'shop', 'supermarket', 'grocery', 'fashion',
        'clothing', 'apparel', 'boutique', 'ecommerce', 'marketplace',
        'consumer goods', 'department store', 'mall'
    ],
    'Education': [
        'education', 'school', 'university', 'college', 'academy',
        'institute', 'learning', 'training', 'tuition', 'student',
        'campus', 'educational', 'k-12', 'higher education'
    ],
    'Government': [
        'government', 'municipal', 'county', 'city', 'state', 'federal',
        'public sector', 'ministry', 'department', 'agency', 'council',
        'authority', 'administration', 'public service'
    ],
    'Energy & Utilities': [
        'energy', 'utility', 'power', 'electric', 'gas', 'water', 'oil',
        'petroleum', 'renewable', 'solar', 'wind', 'nuclear', 'coal',
        'utilities', 'pipeline', 'grid'
    ],
    'Transportation & Logistics': [
        'transport', 'logistics', 'shipping', 'freight', 'trucking',
        'delivery', 'courier', 'aviation', 'airline', 'maritime', 'port',
        'warehouse', 'supply chain', 'distribution', 'cargo'
    ],
    'Construction & Real Estate': [
        'construction', 'builder', 'contractor', 'real estate', 'property',
        'development', 'architecture', 'engineering', 'infrastructure',
        'building', 'housing', 'realty', 'estate'
    ],
    'Legal Services': [
        'law', 'legal', 'attorney', 'lawyer', 'solicitor', 'litigation',
        'counsel', 'law firm', 'barristers', 'legal services'
    ],
    'Media & Entertainment': [
        'media', 'entertainment', 'broadcast', 'publishing', 'news',
        'television', 'radio', 'film', 'music', 'gaming', 'streaming',
        'production', 'content', 'advertising', 'marketing'
    ],
    'Telecommunications': [
        'telecom', 'telecommunications', 'mobile', 'wireless', 'network',
        'broadband', 'isp', 'internet service', 'communications', 'carrier'
    ],
    'Hospitality & Food Services': [
        'hotel', 'restaurant', 'hospitality', 'food service', 'catering',
        'resort', 'inn', 'lodging', 'dining', 'cafe', 'bar', 'tourism'
    ],
    'Professional Services': [
        'consulting', 'consultant', 'advisory', 'services', 'professional',
        'staffing', 'recruitment', 'human resources', 'hr', 'management'
    ],
    'Agriculture': [
        'agriculture', 'farming', 'farm', 'agricultural', 'agribusiness',
        'crop', 'livestock', 'dairy', 'food production', 'agro'
    ],
}


def classify_industry(victim_name: str, description: str = '') -> Optional[str]:
    """
    Classify the industry of a victim based on name and description.

    Args:
        victim_name: Name of the victim organization
        description: Optional description of the victim

    Returns:
        Industry classification or None if unable to classify
    """
    if not victim_name:
        return None

    # Combine name and description for classification
    text = f"{victim_name} {description}".lower()

    # Score each industry based on keyword matches
    industry_scores = {}
    for industry, keywords in INDUSTRY_KEYWORDS.items():
        score = sum(1 for keyword in keywords if re.search(r'\b' + re.escape(keyword) + r'\b', text))
        if score > 0:
            industry_scores[industry] = score

    # Return the industry with the highest score
    if industry_scores:
        return max(industry_scores.items(), key=lambda x: x[1])[0]

    return None


def get_all_industries() -> list:
    """
    Get a list of all available industry classifications.

    Returns:
        List of industry names
    """
    return list(INDUSTRY_KEYWORDS.keys())
