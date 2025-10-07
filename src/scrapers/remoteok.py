# ============================================================================
# FICHIER: src/scrapers/remoteok.py
# ============================================================================
"""Scraper pour RemoteOK."""

import requests
from typing import List, Dict
from datetime import datetime
import logging
from .base import BaseScraper
from config.settings import MAX_JOBS_PER_SOURCE

logger = logging.getLogger(__name__)


class RemoteOKScraper(BaseScraper):
    """Scraper RemoteOK - API publique."""

    API_URL = "https://remoteok.com/api"

    def scrape(self, skills: List[str] = None, **kwargs) -> List[Dict]:
        """Récupère les jobs depuis RemoteOK."""

        try:
            headers = {**self.headers, 'Accept': 'application/json'}
            response = requests.get(self.API_URL, headers=headers, timeout=15)
            response.raise_for_status()

            jobs = response.json()

            # Premier élément = metadata
            if jobs and isinstance(jobs[0], dict) and jobs[0].get('_id') == 0:
                jobs = jobs[1:]

            # Filtrage par skills
            filtered = []
            skills_lower = [s.lower() for s in (skills or [])]

            for job in jobs:
                job_text = str(job).lower()
                if not skills or any(skill in job_text for skill in skills_lower):
                    filtered.append(self._normalize_remoteok(job))

                if len(filtered) >= MAX_JOBS_PER_SOURCE:
                    break

            self._rate_limit()
            return filtered

        except Exception as e:
            logger.error(f"RemoteOK error: {e}")
            return []

    def _normalize_remoteok(self, job: Dict) -> Dict:
        """Normalise le format RemoteOK."""

        # Salaire
        salary_min = None
        salary_max = None
        if job.get('salary_min'):
            try:
                salary_min = int(str(job['salary_min']).replace('$', '').replace(',', ''))
            except (ValueError, TypeError):
                pass
        if job.get('salary_max'):
            try:
                salary_max = int(str(job['salary_max']).replace('$', '').replace(',', ''))
            except (ValueError, TypeError):
                pass

        # Date
        posted_date = datetime.now().isoformat()
        if job.get('date'):
            try:
                posted_date = datetime.fromtimestamp(int(job['date'])).isoformat()
            except (ValueError, TypeError, OSError):
                pass

        location = job.get('location', 'Remote')
        if not location or location == 'Anywhere':
            location = 'Remote'

        return {
            'id': f"remoteok_{job.get('id', '')}",
            'title': job.get('position', ''),
            'company': job.get('company', 'N/A'),
            'description': job.get('description', ''),
            'requirements': ', '.join(job.get('tags', [])) if job.get('tags') else '',
            'location': location,
            'remote': True,
            'salary_min': salary_min,
            'salary_max': salary_max,
            'posted_date': posted_date,
            'url': job.get('url', f"https://remoteok.com/remote-jobs/{job.get('slug', '')}"),
            'source': 'RemoteOK'
        }
