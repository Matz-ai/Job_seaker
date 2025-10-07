# ============================================================================
# src/models/database.py
# ============================================================================
"""Gestion de la base de données SQLite."""

import sqlite3
from pathlib import Path
from contextlib import contextmanager
from config.settings import DATA_DIR

DB_PATH = DATA_DIR / "jobs.db"


@contextmanager
def get_db():
    """Context manager pour connexion DB."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    """Initialise la base de données"""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                description TEXT,
                requirements TEXT,
                location TEXT,
                remote BOOLEAN,
                salary_min INTEGER,
                salary_max INTEGER,
                posted_date TEXT,
                scraped_at TEXT,
                url TEXT,
                source TEXT,
                keyword_score REAL DEFAULT 0,
                semantic_score REAL DEFAULT 0,
                llm_score REAL DEFAULT 0,
                final_score REAL DEFAULT 0,
                llm_analysis TEXT,
                status TEXT DEFAULT 'new'
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS search_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_name TEXT,
                started_at TEXT,
                completed_at TEXT,
                total_scraped INTEGER,
                total_filtered INTEGER,
                total_analyzed INTEGER,
                status TEXT
            )
        """)

        # Index pour performance
        conn.execute("CREATE INDEX IF NOT EXISTS idx_final_score ON jobs(final_score DESC)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_posted_date ON jobs(posted_date DESC)")


def save_job(job_dict):
    """Sauvegarde une offre dans la DB"""
    with get_db() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO jobs (
                id, title, company, description, requirements,
                location, remote, salary_min, salary_max, posted_date,
                scraped_at, url, source, keyword_score, semantic_score,
                llm_score, final_score, llm_analysis, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'), ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            job_dict['id'], job_dict['title'], job_dict['company'],
            job_dict['description'], job_dict['requirements'],
            job_dict['location'], job_dict['remote'],
            job_dict.get('salary_min'), job_dict.get('salary_max'),
            job_dict['posted_date'], job_dict['url'], job_dict['source'],
            job_dict.get('keyword_score', 0), job_dict.get('semantic_score', 0),
            job_dict.get('llm_score', 0), job_dict.get('final_score', 0),
            job_dict.get('llm_analysis'), job_dict.get('status', 'new')
        ))
