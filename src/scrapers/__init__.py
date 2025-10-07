# ============================================================================
# FICHIER: src/scrapers/__init__.py
# ============================================================================
"""
Scrapers module - Point d'entrée pour tous les scrapers.
"""

import logging

logger = logging.getLogger(__name__)

try:
    from .adzuna import AdzunaScraper
    ADZUNA_AVAILABLE = True
except ImportError as e:
    logger.warning(f"Adzuna non disponible: {e}")
    ADZUNA_AVAILABLE = False

try:
    from .remoteok import RemoteOKScraper
    REMOTEOK_AVAILABLE = True
except ImportError as e:
    logger.warning(f"RemoteOK non disponible: {e}")
    REMOTEOK_AVAILABLE = False


def get_all_scrapers():
    """Retourne tous les scrapers activés."""
    scrapers = []

    if ADZUNA_AVAILABLE:
        scrapers.append(AdzunaScraper())

    if REMOTEOK_AVAILABLE:
        scrapers.append(RemoteOKScraper())

    if not scrapers:
        logger.warning("⚠️  Aucun scraper disponible!")

    return scrapers
