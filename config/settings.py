# ============================================================================
# config/settings.py
# ============================================================================
"""
Configuration centralisée pour toute l'application.
Charge les variables d'environnement et expose les constantes.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Charge .env
load_dotenv()

# === PATHS ===
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
PROFILES_DIR = DATA_DIR / "profiles"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
CHROMA_DIR = DATA_DIR / "chroma_db"
LOGS_DIR = BASE_DIR / "logs"

# Crée les dossiers s'ils n'existent pas
for directory in [DATA_DIR, PROFILES_DIR, RAW_DIR, PROCESSED_DIR, CHROMA_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# === API KEYS ===
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
VOYAGE_API_KEY = os.getenv("VOYAGE_API_KEY")
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_API_KEY = os.getenv("ADZUNA_API_KEY")

# === SCRAPING CONFIG ===
SCRAPER_DELAY = float(os.getenv("SCRAPER_DELAY", "1.0"))
MAX_JOBS_PER_SOURCE = int(os.getenv("MAX_JOBS_PER_SOURCE", "30"))
USER_AGENT = os.getenv("USER_AGENT", "Mozilla/5.0 (compatible; JobHuntBot/1.0)")

# === SEARCH CONFIG ===
MIN_KEYWORD_SCORE = float(os.getenv("MIN_KEYWORD_SCORE", "0.3"))
SEMANTIC_TOP_K = int(os.getenv("SEMANTIC_TOP_K", "50"))
LLM_ANALYSIS_TOP_K = int(os.getenv("LLM_ANALYSIS_TOP_K", "20"))

# === SCORING WEIGHTS ===
WEIGHT_KEYWORDS = float(os.getenv("WEIGHT_KEYWORDS", "0.2"))
WEIGHT_SEMANTIC = float(os.getenv("WEIGHT_SEMANTIC", "0.3"))
WEIGHT_LLM = float(os.getenv("WEIGHT_LLM", "0.5"))

# Validation
assert abs(WEIGHT_KEYWORDS + WEIGHT_SEMANTIC + WEIGHT_LLM - 1.0) < 0.01, \
    "Les poids doivent totaliser 1.0"

# === LOGGING ===
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# === DATABASE ===
DB_PATH = DATA_DIR / "jobs.db"


# ============================================================================
# src/__init__.py
# ============================================================================
"""Job Hunt Agent - Package principal."""

__version__ = "0.1.0"
