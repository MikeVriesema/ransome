-- Database schema for ransomware victim tracking
-- SQLite database

CREATE TABLE IF NOT EXISTS ransomware_groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    meta TEXT,
    captcha BOOLEAN DEFAULT 0,
    parser BOOLEAN DEFAULT 0,
    javascript_render BOOLEAN DEFAULT 0,
    first_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS victims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    victim_name TEXT NOT NULL,
    group_id INTEGER NOT NULL,
    discovered TIMESTAMP,
    attack_date TIMESTAMP,
    published_date TIMESTAMP,
    country_code TEXT,
    country_name TEXT,
    region TEXT, -- APAC, EMEA, AMER
    industry TEXT,
    description TEXT,
    leak_size TEXT,
    website TEXT,
    post_url TEXT,
    post_title TEXT,
    source TEXT NOT NULL, -- ransomwatch, ransomware.live, ransomlook
    source_id TEXT,
    data_hash TEXT UNIQUE, -- To avoid duplicates
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (group_id) REFERENCES ransomware_groups(id)
);

CREATE TABLE IF NOT EXISTS scrape_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    status TEXT NOT NULL, -- success, error
    records_fetched INTEGER DEFAULT 0,
    error_message TEXT,
    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for faster queries
CREATE INDEX IF NOT EXISTS idx_victims_group ON victims(group_id);
CREATE INDEX IF NOT EXISTS idx_victims_country ON victims(country_code);
CREATE INDEX IF NOT EXISTS idx_victims_region ON victims(region);
CREATE INDEX IF NOT EXISTS idx_victims_industry ON victims(industry);
CREATE INDEX IF NOT EXISTS idx_victims_discovered ON victims(discovered);
CREATE INDEX IF NOT EXISTS idx_victims_attack_date ON victims(attack_date);
CREATE INDEX IF NOT EXISTS idx_victims_source ON victims(source);
CREATE INDEX IF NOT EXISTS idx_victims_hash ON victims(data_hash);

-- View for reporting
CREATE VIEW IF NOT EXISTS victim_summary AS
SELECT
    v.id,
    v.victim_name,
    g.name as group_name,
    v.attack_date,
    v.discovered,
    v.country_code,
    v.country_name,
    v.region,
    v.industry,
    v.leak_size,
    v.source
FROM victims v
JOIN ransomware_groups g ON v.group_id = g.id
ORDER BY v.discovered DESC;
