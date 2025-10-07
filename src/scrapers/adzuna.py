# ============================================================================
# FICHIER: src/scrapers/adzuna.py
# ============================================================================
"""Scraper pour Adzuna API."""

import requests
from typing import List, Dict
from datetime import datetime, timedelta
import logging
from .base import BaseScraper
from config.settings import ADZUNA_APP_ID, ADZUNA_API_KEY, MAX_JOBS_PER_SOURCE

logger = logging.getLogger(__name__)


class AdzunaScraper(BaseScraper):
    """Scraper Adzuna avec API gratuite."""

    BASE_URL = "https://api.adzuna.com/v1/api/jobs"

    def __init__(self):
        super().__init__()
        self.app_id = ADZUNA_APP_ID
        self.app_key = ADZUNA_API_KEY

    def scrape(self, skills: List[str] = None, locations: List[str] = None, **kwargs) -> List[Dict]:
        """Recherche sur Adzuna."""

        if not self.app_id or not self.app_key:
            return self._mock_data()

        query = " OR ".join(skills[:3]) if skills else "developer"
        location = locations[0] if locations else "france"

        try:
            url = f"{self.BASE_URL}/fr/search/1"

            params = {
                'app_id': self.app_id,
                'app_key': self.app_key,
                'what': query,
                'where': location,
                'results_per_page': min(MAX_JOBS_PER_SOURCE, 50),
                'max_days_old': 7,
                'sort_by': 'date',
            }

            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            jobs = data.get('results', [])

            return [self._normalize_adzuna(job) for job in jobs][:MAX_JOBS_PER_SOURCE]

        except Exception as e:
            logger.error(f"Adzuna error: {e}, using mock")
            return self._mock_data()

    def _normalize_adzuna(self, job: Dict) -> Dict:
        """Convertit le format Adzuna."""
        salary_min = int(job['salary_min']) if job.get('salary_min') else None
        salary_max = int(job['salary_max']) if job.get('salary_max') else None

        description = job.get('description', '').lower()
        title = job.get('title', '').lower()
        remote = any(w in description or w in title for w in ['remote', 'télétravail', 'full remote'])

        return {
            'id': f"adzuna_{job.get('id', '')}",
            'title': job.get('title', ''),
            'company': job.get('company', {}).get('display_name', 'N/A'),
            'description': job.get('description', ''),
            'requirements': '',
            'location': job.get('location', {}).get('display_name', 'N/A'),
            'remote': remote,
            'salary_min': salary_min,
            'salary_max': salary_max,
            'posted_date': job.get('created', datetime.now().isoformat()),
            'url': job.get('redirect_url', ''),
            'source': 'Adzuna'
        }

    def _mock_data(self) -> List[Dict]:
        """Données de test."""
        base_date = datetime.now()
        jobs = []
        titles = [
            "Développeur Python Senior",
            "Ingénieur Backend Django",
            "Full-Stack Engineer Python/React",
            "DevOps Engineer AWS",
            "Lead Developer Python"
        ]
        companies = ["TechStartup", "DataCorp", "CloudSolutions", "AILabs", "WebScale"]

        for i, title in enumerate(titles):
            jobs.append({
                'id': f"adzuna_mock_{i}",
                'title': title,
                'company': companies[i],
                'description': f"Nous recherchons un {title} pour notre équipe. "
                              f"Stack: Python, Django, FastAPI, PostgreSQL, Docker, AWS.",
                'requirements': "Python, Django, FastAPI, PostgreSQL, Docker",
                'location': ["Paris", "Lyon", "Remote", "Nantes", "Bordeaux"][i],
                'remote': i % 2 == 0,
                'salary_min': 45000 + (i * 3000),
                'salary_max': 65000 + (i * 3000),
                'posted_date': (base_date - timedelta(days=i)).isoformat(),
                'url': f"https://www.adzuna.fr/jobs/{i}",
                'source': 'Adzuna'
            })

        return jobs
