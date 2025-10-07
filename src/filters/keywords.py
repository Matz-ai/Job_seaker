# ============================================================================
# src/filters/keywords.py
# ============================================================================
"""
Filtrage dur basé sur keywords et critères exacts.
Pas de machine learning ici, juste de la logique simple.
"""

import logging
from typing import List, Dict
from datetime import datetime, timedelta

from src.models.profile import UserProfile
from config.settings import MIN_KEYWORD_SCORE

logger = logging.getLogger(__name__)


class KeywordFilter:
    """
    Filtre les jobs selon des critères hard.
    On élimine les offres qui ne matchent clairement pas.
    """

    def __init__(self, profile: UserProfile):
        self.profile = profile

    def filter(self, jobs: List[Dict]) -> List[Dict]:
        """Applique tous les filtres"""
        logger.info(f"Filtrage de {len(jobs)} offres...")

        filtered = []

        for job in jobs:
            # Filtre 1: Date (dernière semaine)
            if not self._check_date(job):
                continue

            # Filtre 2: Salaire
            if not self._check_salary(job):
                continue

            # Filtre 3: Remote/Location
            if not self._check_location(job):
                continue

            # Filtre 4: Keywords obligatoires
            if not self._check_must_have_keywords(job):
                continue

            # Score keywords (si passe les filtres)
            kw_score = self._compute_keyword_score(job)
            job['keyword_score'] = kw_score

            # Garde seulement si score suffisant
            if kw_score >= MIN_KEYWORD_SCORE:
                filtered.append(job)

        logger.info(f"✅ {len(filtered)} offres après filtrage")
        return filtered

    def _check_date(self, job: Dict) -> bool:
        """Vérifie que l'offre est récente (7 jours max)"""
        try:
            posted = datetime.fromisoformat(job['posted_date'].replace('Z', '+00:00'))
            now = datetime.now().astimezone()
            age = (now - posted).days
            return age <= 7
        except (ValueError, KeyError, AttributeError, TypeError):
            # Si pas de date, on garde quand même
            return True

    def _check_salary(self, job: Dict) -> bool:
        """Vérifie le salaire minimum"""
        if not self.profile.min_salary:
            return True

        # Si le job n'indique pas de salaire, on garde
        if not job.get('salary_max'):
            return True

        # Sinon, vérifie que salary_max >= notre min
        return job['salary_max'] >= self.profile.min_salary

    def _check_location(self, job: Dict) -> bool:
        """Vérifie location et remote"""
        pref = self.profile.remote_preference

        # Si remote_only et job pas remote -> reject
        if pref == "remote_only" and not job.get('remote'):
            return False

        # Si on_site et job remote -> reject (rare mais possible)
        if pref == "on_site" and job.get('remote'):
            return False

        # Si pas remote, vérifie la location
        if not job.get('remote'):
            job_loc = job.get('location', '').lower()
            profile_locs = [loc.lower() for loc in self.profile.locations]

            # Au moins une location doit matcher
            if not any(ploc in job_loc for ploc in profile_locs):
                return False

        return True

    def _check_must_have_keywords(self, job: Dict) -> bool:
        """Vérifie les mots-clés obligatoires"""
        if not self.profile.must_have_keywords:
            return True

        job_text = self._get_job_text(job).lower()

        # TOUS les must-have doivent être présents
        for keyword in self.profile.must_have_keywords:
            if keyword.lower() not in job_text:
                return False

        return True

    def _compute_keyword_score(self, job: Dict) -> float:
        """
        Score basé sur le nombre de skills qui matchent.
        Simple mais efficace.
        """
        job_text = self._get_job_text(job).lower()

        matched_skills = 0
        total_skills = len(self.profile.skills)

        for skill in self.profile.skills:
            if skill.lower() in job_text:
                matched_skills += 1

        # Score de base
        base_score = matched_skills / total_skills if total_skills > 0 else 0

        # Bonus pour nice-to-have
        bonus = 0
        if self.profile.nice_to_have:
            matched_bonus = sum(1 for kw in self.profile.nice_to_have
                              if kw.lower() in job_text)
            bonus = matched_bonus * 0.05  # 5% par bonus keyword

        return min(base_score + bonus, 1.0)  # Cap à 1.0

    def _get_job_text(self, job: Dict) -> str:
        """Concatène tout le texte d'une offre"""
        return ' '.join([
            job.get('title', ''),
            job.get('description', ''),
            job.get('requirements', ''),
            job.get('company', '')
        ])
