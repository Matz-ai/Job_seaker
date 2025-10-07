"""
Agent principal qui orchestre tout le pipeline de recherche d'emploi.
Ce n'est pas un script monolithique, juste le coordinateur.
"""

import logging
from typing import List, Optional
from datetime import datetime
from pathlib import Path

from src.models.profile import UserProfile
from src.models.database import save_job, get_db
from src.scrapers import get_all_scrapers
from src.filters.keywords import KeywordFilter
from src.search.vector_store import VectorSearch
from src.analysis.llm import ClaudeAnalyzer
from config.settings import (
    WEIGHT_KEYWORDS, WEIGHT_SEMANTIC, WEIGHT_LLM,
    LLM_ANALYSIS_TOP_K, PROCESSED_DIR
)

logger = logging.getLogger(__name__)


class JobAgent:
    """
    L'agent qui fait tout le boulot.
    Pas de code compliqué ici, juste de la coordination.
    """

    def __init__(self, profile: UserProfile, use_llm: bool = True):
        self.profile = profile
        self.use_llm = use_llm

        # Composants
        self.scrapers = get_all_scrapers()
        self.keyword_filter = KeywordFilter(profile)
        self.vector_search = VectorSearch()
        self.llm_analyzer = ClaudeAnalyzer() if use_llm else None

        # Stats
        self.stats = {
            'scraped': 0,
            'filtered': 0,
            'analyzed': 0,
            'start_time': None,
            'end_time': None
        }

    def run(self) -> List[dict]:
        """
        Pipeline complet. Simple et lisible.
        """
        self.stats['start_time'] = datetime.now()
        logger.info("🚀 Démarrage du Job Agent")
        logger.info(f"📋 Profil: {self.profile.name}")

        # Étape 1: Scraping
        raw_jobs = self._scrape_all()
        self.stats['scraped'] = len(raw_jobs)

        if not raw_jobs:
            logger.warning("Aucune offre trouvée")
            return []

        # Étape 2: Filtrage dur
        filtered = self._filter_jobs(raw_jobs)
        self.stats['filtered'] = len(filtered)

        if not filtered:
            logger.warning("Aucune offre après filtrage")
            return []

        # Étape 3: Recherche sémantique
        ranked = self._semantic_ranking(filtered)

        # Étape 4: Analyse LLM (optionnel)
        if self.use_llm:
            final = self._llm_analysis(ranked)
            self.stats['analyzed'] = len(final)
        else:
            final = ranked

        # Calcul des scores finaux
        final = self._compute_final_scores(final)

        # Tri et sauvegarde
        final.sort(key=lambda x: x['final_score'], reverse=True)
        self._save_results(final)

        self.stats['end_time'] = datetime.now()
        duration = (self.stats['end_time'] - self.stats['start_time']).seconds

        logger.info("=" * 60)
        logger.info("✅ Recherche terminée")
        logger.info(f"⏱️  Durée: {duration}s")
        logger.info(f"📊 Scrapé: {self.stats['scraped']}")
        logger.info(f"📊 Filtré: {self.stats['filtered']}")
        logger.info(f"📊 Analysé: {self.stats['analyzed']}")
        logger.info("=" * 60)

        return final[:20]  # Top 20

    def _scrape_all(self) -> List[dict]:
        """Lance tous les scrapers en parallèle (ou pas)"""
        logger.info("\n🔍 Phase 1: Scraping")

        all_jobs = []
        for scraper in self.scrapers:
            jobs = scraper.safe_scrape(
                skills=self.profile.skills,
                locations=self.profile.locations,
                job_titles=self.profile.job_titles
            )
            all_jobs.extend(jobs)

        # Déduplication par URL
        seen_urls = set()
        unique = []
        for job in all_jobs:
            if job['url'] not in seen_urls:
                seen_urls.add(job['url'])
                unique.append(job)

        logger.info(f"✅ {len(unique)} offres uniques collectées")
        return unique

    def _filter_jobs(self, jobs: List[dict]) -> List[dict]:
        """Applique les filtres durs"""
        logger.info("\n🔎 Phase 2: Filtrage")
        return self.keyword_filter.filter(jobs)

    def _semantic_ranking(self, jobs: List[dict]) -> List[dict]:
        """Ranking par similarité sémantique"""
        logger.info("\n🧠 Phase 3: Recherche sémantique")
        return self.vector_search.rank_jobs(jobs, self.profile)

    def _llm_analysis(self, jobs: List[dict]) -> List[dict]:
        """Analyse approfondie avec LLM"""
        logger.info(f"\n🤖 Phase 4: Analyse LLM (top {LLM_ANALYSIS_TOP_K})")

        # Prend seulement les meilleurs
        top_jobs = sorted(jobs, key=lambda x: x['semantic_score'], reverse=True)
        top_jobs = top_jobs[:LLM_ANALYSIS_TOP_K]

        analyzed = self.llm_analyzer.analyze_batch(top_jobs, self.profile)

        # Les autres gardent juste leur score sémantique comme LLM score
        job_ids = {j['id'] for j in analyzed}
        for job in jobs:
            if job['id'] not in job_ids:
                job['llm_score'] = job['semantic_score']
                job['llm_analysis'] = None

        return jobs

    def _compute_final_scores(self, jobs: List[dict]) -> List[dict]:
        """Calcule le score final pondéré"""
        for job in jobs:
            kw = job.get('keyword_score', 0)
            sem = job.get('semantic_score', 0)
            llm = job.get('llm_score', sem)  # Fallback sur semantic

            job['final_score'] = (
                kw * WEIGHT_KEYWORDS +
                sem * WEIGHT_SEMANTIC +
                llm * WEIGHT_LLM
            )

        return jobs

    def _save_results(self, jobs: List[dict]):
        """Sauvegarde dans la DB et fichiers"""
        logger.info("\n💾 Sauvegarde des résultats")

        # Base de données
        for job in jobs:
            save_job(job)

        # Fichier JSON pour backup
        import json
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = PROCESSED_DIR / f"search_{timestamp}.json"
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(jobs[:50], f, ensure_ascii=False, indent=2)

        logger.info(f"✅ Résultats sauvegardés: {output_file}")


def quick_search(profile_name: str = "default") -> List[dict]:
    """
    Recherche rapide sans LLM.
    Utile pour des tests rapides.
    """
    from config.settings import PROFILES_DIR

    profile_path = PROFILES_DIR / f"{profile_name}.json"
    if not profile_path.exists():
        raise FileNotFoundError(f"Profil non trouvé: {profile_path}")

    profile = UserProfile.load(profile_path)
    agent = JobAgent(profile, use_llm=False)
    return agent.run()


def full_search(profile_name: str = "default") -> List[dict]:
    """
    Recherche complète avec LLM.
    """
    from config.settings import PROFILES_DIR

    profile_path = PROFILES_DIR / f"{profile_name}.json"
    if not profile_path.exists():
        raise FileNotFoundError(f"Profil non trouvé: {profile_path}")

    profile = UserProfile.load(profile_path)
    agent = JobAgent(profile, use_llm=True)
    return agent.run()
