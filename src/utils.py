# ============================================================================
# src/utils.py
# ============================================================================
"""
Utilitaires divers.
"""

import json
from datetime import datetime
from typing import Any, Dict


def timestamp() -> str:
    """Timestamp formaté pour fichiers."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def sanitize_filename(name: str) -> str:
    """Nettoie un nom de fichier."""
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        name = name.replace(char, '_')
    return name


def pretty_json(data: Any) -> str:
    """JSON indenté et lisible."""
    return json.dumps(data, ensure_ascii=False, indent=2)


def truncate_text(text: str, max_length: int = 100) -> str:
    """Tronque un texte avec ellipse."""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def format_salary(min_sal: int = None, max_sal: int = None) -> str:
    """Formate un salaire joliment."""
    if not min_sal and not max_sal:
        return "Non spécifié"
    if min_sal and max_sal:
        return f"{min_sal//1000}k - {max_sal//1000}k €"
    if min_sal:
        return f"{min_sal//1000}k+ €"
    return f"jusqu'à {max_sal//1000}k €"


# ============================================================================
# src/scrapers/__init__.py
# ============================================================================
"""
Scrapers module.
Centralise tous les scrapers disponibles.
"""

import logging

logger = logging.getLogger(__name__)

# Import conditionnel pour éviter les erreurs si dépendances manquantes
try:
    from .adzuna import AdzunaScraper
    ADZUNA_AVAILABLE = True
except ImportError as e:
    logger.warning(f"Adzuna scraper non disponible: {e}")
    ADZUNA_AVAILABLE = False

try:
    from .remoteok import RemoteOKScraper
    REMOTEOK_AVAILABLE = True
except ImportError as e:
    logger.warning(f"RemoteOK scraper non disponible: {e}")
    REMOTEOK_AVAILABLE = False

try:
    from .indeed import IndeedScraper
    INDEED_AVAILABLE = True
except ImportError as e:
    logger.warning(f"Indeed scraper non disponible: {e}")
    INDEED_AVAILABLE = False

try:
    from .linkedin import LinkedInScraper
    LINKEDIN_AVAILABLE = True
except ImportError as e:
    logger.warning(f"LinkedIn scraper non disponible: {e}")
    LINKEDIN_AVAILABLE = False


def get_all_scrapers():
    """
    Retourne la liste de tous les scrapers activés.
    Active seulement ceux qui sont disponibles.
    """
    scrapers = []

    if ADZUNA_AVAILABLE:
        scrapers.append(AdzunaScraper())
        logger.info("✓ Adzuna scraper activé")

    if REMOTEOK_AVAILABLE:
        scrapers.append(RemoteOKScraper())
        logger.info("✓ RemoteOK scraper activé")

    # Indeed et LinkedIn désactivés par défaut (scraping délicat)
    # if INDEED_AVAILABLE:
    #     scrapers.append(IndeedScraper())
    #     logger.info("✓ Indeed scraper activé")

    # if LINKEDIN_AVAILABLE:
    #     scrapers.append(LinkedInScraper())
    #     logger.info("✓ LinkedIn scraper activé")

    if not scrapers:
        logger.warning("⚠️  Aucun scraper disponible!")

    return scrapers
