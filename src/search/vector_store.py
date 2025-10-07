# -*- coding: utf-8 -*-
# ============================================================================
# src/search/vector_store.py
# ============================================================================
"""Stockage et recherche de similarite avec ChromaDB."""

import logging
from typing import List, Dict
import chromadb
from chromadb.config import Settings

from src.models.profile import UserProfile
from src.search.embeddings import EmbeddingService
from config.settings import CHROMA_DIR, SEMANTIC_TOP_K

logger = logging.getLogger(__name__)


class VectorSearch:
    """Gere l'indexation et la recherche semantique."""

    def __init__(self):
        self.embedding_service = EmbeddingService()

        # ChromaDB persistant
        self.client = chromadb.Client(Settings(
            persist_directory=str(CHROMA_DIR),
            anonymized_telemetry=False
        ))

        # On recree la collection a chaque run
        try:
            self.client.delete_collection("jobs")
        except Exception:
            pass

        self.collection = self.client.create_collection(
            name="jobs",
            metadata={"description": "Current job search session"}
        )

        logger.info("Vector store initialise")

    def rank_jobs(self, jobs: List[Dict], profile: UserProfile) -> List[Dict]:
        """Indexe les jobs et retourne ceux similaires au profil."""

        if not jobs:
            return []

        logger.info(f"Indexation de {len(jobs)} offres...")

        # 1. Preparer les textes
        job_texts = [self._job_to_text(job) for job in jobs]
        profile_text = profile.to_embedding_text()

        # 2. Generer les embeddings (batch pour performance)
        logger.info("Generation des embeddings...")
        job_embeddings = self.embedding_service.embed(job_texts)
        profile_embedding = self.embedding_service.embed([profile_text])[0]

        # 3. Indexer dans ChromaDB
        self.collection.add(
            embeddings=job_embeddings,
            documents=job_texts,
            ids=[job['id'] for job in jobs],
            metadatas=[{
                'title': job['title'][:100],
                'company': job['company'][:50]
            } for job in jobs]
        )

        logger.info("Indexation terminee")

        # 4. Recherche de similarite
        logger.info(f"Recherche des {SEMANTIC_TOP_K} offres les plus similaires...")

        results = self.collection.query(
            query_embeddings=[profile_embedding],
            n_results=min(SEMANTIC_TOP_K, len(jobs))
        )

        # 5. Mapper les distances aux jobs
        similarity_map = {}
        for job_id, distance in zip(results['ids'][0], results['distances'][0]):
            # Conversion distance -> similarite (entre 0 et 1)
            similarity_map[job_id] = 1.0 / (1.0 + distance)

        # 6. Ajouter les scores aux jobs
        for job in jobs:
            job['semantic_score'] = similarity_map.get(job['id'], 0.0)

        logger.info("Scoring semantique termine")

        return jobs

    def _job_to_text(self, job: Dict) -> str:
        """Convertit une offre en texte optimise pour l'embedding."""
        parts = [
            f"Poste: {job['title']}",
            f"Entreprise: {job['company']}",
            f"Lieu: {job['location']}",
        ]

        if job.get('remote'):
            parts.append("Teletravail possible")

        if job.get('description'):
            desc = job['description'][:500]
            parts.append(f"Description: {desc}")

        if job.get('requirements'):
            parts.append(f"Requis: {job['requirements']}")

        return "\n".join(parts)
