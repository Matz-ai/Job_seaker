# ============================================================================
# src/scrapers/indeed.py
# ============================================================================
"""
Scraper Indeed - Version respectueuse.
Indeed n'aime pas trop le scraping, donc on y va doucement.
Alternative: utiliser leur API partenaire (si accessible).
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from datetime import datetime
import time
import logging

from .base import BaseScraper
from config.settings import MAX_JOBS_PER_SOURCE

logger = logging.getLogger(__name__)


class IndeedScraper(BaseScraper):
    """
    Indeed est un gros site mais méfiant du scraping.
    On fait quelques requêtes seulement, pas plus.

    Note: Pour un usage sérieux, mieux vaut leur API officielle
    (nécessite partenariat).
    """

    BASE_URL = "https://fr.indeed.com"

    def __init__(self):
        super().__init__()
        self.delay = 2.0  # Plus lent que d'hab pour être respectueux

    def scrape(self, skills: List[str], locations: List[str], **kwargs) -> List[Dict]:
        """
        Scraping léger d'Indeed.
        On fait max 2-3 pages.
        """

        # Construction de la query
        query = " ".join(skills[:3])
        location = locations[0] if locations else "France"

        all_jobs = []

        try:
            # Page 1 seulement pour commencer
            url = f"{self.BASE_URL}/jobs"
            params = {
                'q': query,
                'l': location,
                'fromage': 7,  # Derniers 7 jours
                'sort': 'date'
            }

            response = requests.get(
                url,
                params=params,
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Indeed change souvent sa structure HTML
            # Cette version peut nécessiter des ajustements
            job_cards = soup.find_all('div', class_='job_seen_beacon')

            for card in job_cards[:MAX_JOBS_PER_SOURCE]:
                job = self._parse_job_card(card)
                if job:
                    all_jobs.append(job)

            self._rate_limit()

        except Exception as e:
            # En cas d'erreur, pas grave
            # On a d'autres sources
            logger.warning(f"Indeed scraping failed: {e}")
            return []

        return all_jobs

    def _parse_job_card(self, card) -> Dict:
        """Parse une carte d'offre Indeed"""

        try:
            # Titre
            title_elem = card.find('h2', class_='jobTitle')
            title = title_elem.get_text(strip=True) if title_elem else ''

            # Lien
            link_elem = title_elem.find('a') if title_elem else None
            job_key = link_elem.get('data-jk', '') if link_elem else ''
            url = f"{self.BASE_URL}/viewjob?jk={job_key}" if job_key else ''

            # Entreprise
            company_elem = card.find('span', class_='companyName')
            company = company_elem.get_text(strip=True) if company_elem else 'N/A'

            # Localisation
            location_elem = card.find('div', class_='companyLocation')
            location = location_elem.get_text(strip=True) if location_elem else 'N/A'

            # Description courte
            snippet_elem = card.find('div', class_='job-snippet')
            description = snippet_elem.get_text(strip=True) if snippet_elem else ''

            # Salaire (pas toujours présent)
            salary_elem = card.find('span', class_='salary-snippet')
            salary_text = salary_elem.get_text(strip=True) if salary_elem else ''

            # Remote detection
            remote = 'télétravail' in description.lower() or 'remote' in description.lower()

            return {
                'id': f"indeed_{job_key}",
                'title': title,
                'company': company,
                'description': description,
                'requirements': '',  # Faudrait fetch la page complète
                'location': location,
                'remote': remote,
                'salary_min': None,  # Parsing salaire complexe
                'salary_max': None,
                'posted_date': datetime.now().isoformat(),
                'url': url,
                'source': 'Indeed'
            }

        except Exception as e:
            return None
