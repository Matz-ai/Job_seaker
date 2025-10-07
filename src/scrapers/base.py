# ============================================================================
# src/scrapers/base.py
# ============================================================================
"""Classe de base pour tous les scrapers."""

from abc import ABC, abstractmethod
from typing import List, Dict
import time
import logging
from config.settings import SCRAPER_DELAY, USER_AGENT

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """Classe de base pour tous les scrapers"""

    def __init__(self):
        self.headers = {'User-Agent': USER_AGENT}
        self.delay = SCRAPER_DELAY
        self.name = self.__class__.__name__

    @abstractmethod
    def scrape(self, **kwargs) -> List[Dict]:
        """Méthode à implémenter par chaque scraper"""
        pass

    def _rate_limit(self):
        """Respecte le rate limiting"""
        time.sleep(self.delay)

    def _normalize_job(self, raw_job: Dict) -> Dict:
        """Normalise les données d'une offre"""
        return {
            'id': raw_job.get('id', ''),
            'title': raw_job.get('title', '').strip(),
            'company': raw_job.get('company', '').strip(),
            'description': raw_job.get('description', '').strip(),
            'requirements': raw_job.get('requirements', '').strip(),
            'location': raw_job.get('location', '').strip(),
            'remote': raw_job.get('remote', False),
            'salary_min': raw_job.get('salary_min'),
            'salary_max': raw_job.get('salary_max'),
            'posted_date': raw_job.get('posted_date', ''),
            'url': raw_job.get('url', ''),
            'source': self.name
        }

    def safe_scrape(self, **kwargs) -> List[Dict]:
        """Scrape avec gestion d'erreurs"""
        try:
            logger.info(f"🔍 Scraping {self.name}...")
            jobs = self.scrape(**kwargs)
            logger.info(f"✅ {len(jobs)} offres depuis {self.name}")
            return [self._normalize_job(job) for job in jobs]
        except Exception as e:
            logger.error(f"❌ Erreur {self.name}: {e}")
            return []
