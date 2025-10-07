# ============================================================================
# src/scrapers/linkedin.py
# ============================================================================
"""
Scraper LinkedIn - Version ultra-légère.
LinkedIn est TRÈS strict sur le scraping.
À utiliser avec extrême précaution.

Recommandation: Préférez l'API officielle LinkedIn Talent Solutions
(payante mais légale).
"""

import requests
from typing import List, Dict
from datetime import datetime
import logging

from .base import BaseScraper

logger = logging.getLogger(__name__)


class LinkedInScraper(BaseScraper):
    """
    LinkedIn scraper - DÉSACTIVÉ PAR DÉFAUT.

    LinkedIn détecte et bloque le scraping.
    Ce code est fourni à titre éducatif uniquement.

    Pour un usage réel:
    1. Utilisez l'API officielle LinkedIn
    2. Ou utilisez RapidAPI/ScraperAPI comme proxy
    3. Ou désactivez complètement ce scraper
    """

    def __init__(self):
        super().__init__()
        self.enabled = False  # Désactivé par défaut
        self.delay = 3.0

    def scrape(self, **kwargs) -> List[Dict]:
        """
        Scraping LinkedIn.
        ATTENTION: Risque de ban IP.
        """

        if not self.enabled:
            logger.info("LinkedIn scraper désactivé (recommandé)")
            return []

        # Si vraiment activé, retourne juste des mocks
        # pour ne pas risquer de problèmes
        return self._mock_linkedin_data()

    def _mock_linkedin_data(self) -> List[Dict]:
        """Données fictives type LinkedIn"""

        jobs = [
            {
                'id': 'linkedin_1',
                'title': 'Senior Software Engineer',
                'company': 'Microsoft',
                'description': 'Join our cloud team working on Azure services...',
                'requirements': 'Python, C#, Azure, 5+ years experience',
                'location': 'Paris, Île-de-France',
                'remote': True,
                'salary_min': 60000,
                'salary_max': 90000,
                'posted_date': datetime.now().isoformat(),
                'url': 'https://www.linkedin.com/jobs/view/123456',
                'source': 'LinkedIn'
            },
            {
                'id': 'linkedin_2',
                'title': 'Lead Backend Developer',
                'company': 'Stripe',
                'description': 'Build scalable payment infrastructure...',
                'requirements': 'Python, Go, Kubernetes, microservices',
                'location': 'Remote Europe',
                'remote': True,
                'salary_min': 70000,
                'salary_max': 110000,
                'posted_date': datetime.now().isoformat(),
                'url': 'https://www.linkedin.com/jobs/view/123457',
                'source': 'LinkedIn'
            }
        ]

        return jobs


# ============================================================================
# NOTES IMPORTANTES SUR LE SCRAPING
# ============================================================================
"""
⚠️  LÉGALITÉ ET ÉTHIQUE DU SCRAPING

1. TOUJOURS respecter robots.txt
2. Utiliser des délais raisonnables entre requêtes
3. S'identifier avec un User-Agent clair
4. Ne pas surcharger les serveurs
5. Préférer les APIs officielles quand disponibles

SITES ET LEUR POLITIQUE:
- Adzuna: API gratuite ✅
- RemoteOK: API publique ✅
- Indeed: Scraping toléré si léger ⚠️
- LinkedIn: Scraping interdit, API payante ❌

ALTERNATIVES LÉGALES:
- Google Jobs API
- Jooble API (gratuit avec attribution)
- The Muse API
- GitHub Jobs (deprecated mais alternatives existent)
- Utiliser des services comme:
  * ScraperAPI
  * Bright Data
  * Apify

POUR UN PROJET COMMERCIAL:
Investissez dans les APIs officielles.
Le scraping = zone grise légale.
"""
