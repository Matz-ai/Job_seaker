# ============================================================================
# FICHIER: src/analysis/llm.py
# ============================================================================
"""Analyse avec Claude."""

import json
import logging
import time
from typing import List, Dict
import anthropic
from src.models.profile import UserProfile
from config.settings import ANTHROPIC_API_KEY

logger = logging.getLogger(__name__)


class ClaudeAnalyzer:
    """Analyse qualitative avec Claude."""

    def __init__(self):
        if not ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY manquante")

        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = "claude-sonnet-4-20250514"
        self.requests_count = 0

    def analyze_batch(self, jobs: List[Dict], profile: UserProfile) -> List[Dict]:
        """Analyse un lot d'offres."""

        total = len(jobs)
        logger.info(f"Analyse de {total} offres avec Claude...")

        for i, job in enumerate(jobs, 1):
            logger.info(f"  [{i}/{total}] {job['title']} @ {job['company']}")

            try:
                analysis = self._analyze_single(job, profile)

                job['llm_score'] = analysis['score'] / 100.0
                job['llm_analysis'] = json.dumps(analysis, ensure_ascii=False)

                self.requests_count += 1
                time.sleep(0.5)

            except Exception as e:
                logger.warning(f"    Erreur: {e}")
                job['llm_score'] = job.get('semantic_score', 0.5)
                job['llm_analysis'] = json.dumps({'error': str(e)})

        logger.info(f"✅ {self.requests_count} analyses effectuées")
        return jobs

    def _analyze_single(self, job: Dict, profile: UserProfile) -> Dict:
        """Analyse une offre."""

        prompt = self._build_prompt(job, profile)

        response = self.client.messages.create(
            model=self.model,
            max_tokens=600,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.content[0].text

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
            raise

    def _build_prompt(self, job: Dict, profile: UserProfile) -> str:
        """Construit le prompt."""

        salary_info = ""
        if job.get('salary_min') and job.get('salary_max'):
            salary_info = f"Salaire: {job['salary_min']}-{job['salary_max']}€"

        return f"""Tu es un expert en recrutement tech. Analyse cette offre par rapport au profil.

PROFIL CANDIDAT:
- Compétences: {', '.join(profile.skills)}
- Expérience: {profile.experience_years} ans
- Postes recherchés: {', '.join(profile.job_titles)}
- Préférence remote: {profile.remote_preference}
- À propos: {profile.bio}

OFFRE D'EMPLOI:
Titre: {job['title']}
Entreprise: {job['company']}
Lieu: {job['location']} {'(Remote)' if job.get('remote') else ''}
{salary_info}

Description:
{job['description'][:800]}

Requis:
{job.get('requirements', '')[:400]}

Réponds UNIQUEMENT avec ce JSON:

{{
    "score": <0-100>,
    "match_reasons": ["raison 1", "raison 2", "raison 3"],
    "concerns": ["préoccupation 1", "préoccupation 2"],
    "summary": "Résumé en 2 phrases max"
}}

Critères: 40% skills, 25% expérience, 15% culture, 10% localisation, 10% évolution."""

        return prompt.strip()
