"""Country to region mapping and utilities"""

# Regional mapping based on ISO-2 country codes
REGION_MAPPING = {
    # APAC (Asia-Pacific)
    'AU': 'APAC',  # Australia
    'NZ': 'APAC',  # New Zealand
    'CN': 'APAC',  # China
    'JP': 'APAC',  # Japan
    'KR': 'APAC',  # South Korea
    'IN': 'APAC',  # India
    'ID': 'APAC',  # Indonesia
    'MY': 'APAC',  # Malaysia
    'SG': 'APAC',  # Singapore
    'TH': 'APAC',  # Thailand
    'VN': 'APAC',  # Vietnam
    'PH': 'APAC',  # Philippines
    'BD': 'APAC',  # Bangladesh
    'PK': 'APAC',  # Pakistan
    'LK': 'APAC',  # Sri Lanka
    'NP': 'APAC',  # Nepal
    'MM': 'APAC',  # Myanmar
    'KH': 'APAC',  # Cambodia
    'LA': 'APAC',  # Laos
    'BN': 'APAC',  # Brunei
    'MN': 'APAC',  # Mongolia
    'HK': 'APAC',  # Hong Kong
    'MO': 'APAC',  # Macau
    'TW': 'APAC',  # Taiwan
    'FJ': 'APAC',  # Fiji
    'PG': 'APAC',  # Papua New Guinea

    # EMEA (Europe, Middle East, Africa)
    'GB': 'EMEA',  # United Kingdom
    'FR': 'EMEA',  # France
    'DE': 'EMEA',  # Germany
    'IT': 'EMEA',  # Italy
    'ES': 'EMEA',  # Spain
    'NL': 'EMEA',  # Netherlands
    'BE': 'EMEA',  # Belgium
    'CH': 'EMEA',  # Switzerland
    'AT': 'EMEA',  # Austria
    'SE': 'EMEA',  # Sweden
    'NO': 'EMEA',  # Norway
    'DK': 'EMEA',  # Denmark
    'FI': 'EMEA',  # Finland
    'IE': 'EMEA',  # Ireland
    'PT': 'EMEA',  # Portugal
    'GR': 'EMEA',  # Greece
    'PL': 'EMEA',  # Poland
    'CZ': 'EMEA',  # Czech Republic
    'HU': 'EMEA',  # Hungary
    'RO': 'EMEA',  # Romania
    'BG': 'EMEA',  # Bulgaria
    'SK': 'EMEA',  # Slovakia
    'SI': 'EMEA',  # Slovenia
    'HR': 'EMEA',  # Croatia
    'RS': 'EMEA',  # Serbia
    'UA': 'EMEA',  # Ukraine
    'BY': 'EMEA',  # Belarus
    'RU': 'EMEA',  # Russia
    'TR': 'EMEA',  # Turkey
    'IL': 'EMEA',  # Israel
    'SA': 'EMEA',  # Saudi Arabia
    'AE': 'EMEA',  # United Arab Emirates
    'QA': 'EMEA',  # Qatar
    'KW': 'EMEA',  # Kuwait
    'BH': 'EMEA',  # Bahrain
    'OM': 'EMEA',  # Oman
    'JO': 'EMEA',  # Jordan
    'LB': 'EMEA',  # Lebanon
    'EG': 'EMEA',  # Egypt
    'ZA': 'EMEA',  # South Africa
    'NG': 'EMEA',  # Nigeria
    'KE': 'EMEA',  # Kenya
    'GH': 'EMEA',  # Ghana
    'MA': 'EMEA',  # Morocco
    'TN': 'EMEA',  # Tunisia
    'DZ': 'EMEA',  # Algeria
    'ET': 'EMEA',  # Ethiopia
    'UG': 'EMEA',  # Uganda
    'TZ': 'EMEA',  # Tanzania
    'ZW': 'EMEA',  # Zimbabwe
    'BW': 'EMEA',  # Botswana
    'MU': 'EMEA',  # Mauritius
    'LT': 'EMEA',  # Lithuania
    'LV': 'EMEA',  # Latvia
    'EE': 'EMEA',  # Estonia
    'IS': 'EMEA',  # Iceland
    'LU': 'EMEA',  # Luxembourg
    'MT': 'EMEA',  # Malta
    'CY': 'EMEA',  # Cyprus
    'AL': 'EMEA',  # Albania
    'BA': 'EMEA',  # Bosnia and Herzegovina
    'MK': 'EMEA',  # North Macedonia
    'ME': 'EMEA',  # Montenegro
    'MD': 'EMEA',  # Moldova
    'GE': 'EMEA',  # Georgia
    'AM': 'EMEA',  # Armenia
    'AZ': 'EMEA',  # Azerbaijan
    'KZ': 'EMEA',  # Kazakhstan
    'UZ': 'EMEA',  # Uzbekistan

    # AMER (Americas)
    'US': 'AMER',  # United States
    'CA': 'AMER',  # Canada
    'MX': 'AMER',  # Mexico
    'BR': 'AMER',  # Brazil
    'AR': 'AMER',  # Argentina
    'CL': 'AMER',  # Chile
    'CO': 'AMER',  # Colombia
    'PE': 'AMER',  # Peru
    'VE': 'AMER',  # Venezuela
    'EC': 'AMER',  # Ecuador
    'BO': 'AMER',  # Bolivia
    'PY': 'AMER',  # Paraguay
    'UY': 'AMER',  # Uruguay
    'CR': 'AMER',  # Costa Rica
    'PA': 'AMER',  # Panama
    'GT': 'AMER',  # Guatemala
    'HN': 'AMER',  # Honduras
    'SV': 'AMER',  # El Salvador
    'NI': 'AMER',  # Nicaragua
    'CU': 'AMER',  # Cuba
    'DO': 'AMER',  # Dominican Republic
    'JM': 'AMER',  # Jamaica
    'TT': 'AMER',  # Trinidad and Tobago
    'BB': 'AMER',  # Barbados
    'BS': 'AMER',  # Bahamas
    'BZ': 'AMER',  # Belize
    'GY': 'AMER',  # Guyana
    'SR': 'AMER',  # Suriname
}

# Country code to country name mapping
COUNTRY_NAMES = {
    'US': 'United States', 'CA': 'Canada', 'GB': 'United Kingdom',
    'AU': 'Australia', 'DE': 'Germany', 'FR': 'France', 'IT': 'Italy',
    'ES': 'Spain', 'NL': 'Netherlands', 'BE': 'Belgium', 'CH': 'Switzerland',
    'AT': 'Austria', 'SE': 'Sweden', 'NO': 'Norway', 'DK': 'Denmark',
    'FI': 'Finland', 'IE': 'Ireland', 'PT': 'Portugal', 'GR': 'Greece',
    'PL': 'Poland', 'CZ': 'Czech Republic', 'HU': 'Hungary', 'RO': 'Romania',
    'BG': 'Bulgaria', 'SK': 'Slovakia', 'SI': 'Slovenia', 'HR': 'Croatia',
    'RS': 'Serbia', 'UA': 'Ukraine', 'BY': 'Belarus', 'RU': 'Russia',
    'TR': 'Turkey', 'IL': 'Israel', 'SA': 'Saudi Arabia', 'AE': 'United Arab Emirates',
    'QA': 'Qatar', 'KW': 'Kuwait', 'BH': 'Bahrain', 'OM': 'Oman',
    'JO': 'Jordan', 'LB': 'Lebanon', 'EG': 'Egypt', 'ZA': 'South Africa',
    'NG': 'Nigeria', 'KE': 'Kenya', 'GH': 'Ghana', 'MA': 'Morocco',
    'TN': 'Tunisia', 'DZ': 'Algeria', 'ET': 'Ethiopia', 'UG': 'Uganda',
    'TZ': 'Tanzania', 'ZW': 'Zimbabwe', 'BW': 'Botswana', 'MU': 'Mauritius',
    'NZ': 'New Zealand', 'CN': 'China', 'JP': 'Japan', 'KR': 'South Korea',
    'IN': 'India', 'ID': 'Indonesia', 'MY': 'Malaysia', 'SG': 'Singapore',
    'TH': 'Thailand', 'VN': 'Vietnam', 'PH': 'Philippines', 'BD': 'Bangladesh',
    'PK': 'Pakistan', 'LK': 'Sri Lanka', 'NP': 'Nepal', 'MM': 'Myanmar',
    'KH': 'Cambodia', 'LA': 'Laos', 'BN': 'Brunei', 'MN': 'Mongolia',
    'HK': 'Hong Kong', 'MO': 'Macau', 'TW': 'Taiwan', 'FJ': 'Fiji',
    'PG': 'Papua New Guinea', 'MX': 'Mexico', 'BR': 'Brazil', 'AR': 'Argentina',
    'CL': 'Chile', 'CO': 'Colombia', 'PE': 'Peru', 'VE': 'Venezuela',
    'EC': 'Ecuador', 'BO': 'Bolivia', 'PY': 'Paraguay', 'UY': 'Uruguay',
    'CR': 'Costa Rica', 'PA': 'Panama', 'GT': 'Guatemala', 'HN': 'Honduras',
    'SV': 'El Salvador', 'NI': 'Nicaragua', 'CU': 'Cuba', 'DO': 'Dominican Republic',
    'JM': 'Jamaica', 'TT': 'Trinidad and Tobago', 'BB': 'Barbados',
    'BS': 'Bahamas', 'BZ': 'Belize', 'GY': 'Guyana', 'SR': 'Suriname',
    'LT': 'Lithuania', 'LV': 'Latvia', 'EE': 'Estonia', 'IS': 'Iceland',
    'LU': 'Luxembourg', 'MT': 'Malta', 'CY': 'Cyprus', 'AL': 'Albania',
    'BA': 'Bosnia and Herzegovina', 'MK': 'North Macedonia', 'ME': 'Montenegro',
    'MD': 'Moldova', 'GE': 'Georgia', 'AM': 'Armenia', 'AZ': 'Azerbaijan',
    'KZ': 'Kazakhstan', 'UZ': 'Uzbekistan',
}


def get_region(country_code: str) -> str:
    """
    Get the region (APAC, EMEA, AMER) for a given country code.

    Args:
        country_code: ISO-2 country code

    Returns:
        Region name or 'UNKNOWN' if not mapped
    """
    if not country_code:
        return 'UNKNOWN'
    return REGION_MAPPING.get(country_code.upper(), 'UNKNOWN')


def get_country_name(country_code: str) -> str:
    """
    Get the country name for a given country code.

    Args:
        country_code: ISO-2 country code

    Returns:
        Country name or the code itself if not found
    """
    if not country_code:
        return 'Unknown'
    return COUNTRY_NAMES.get(country_code.upper(), country_code)
