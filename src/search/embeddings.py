# ============================================================================
# src/search/embeddings.py
# ============================================================================
"""
Service d'embeddings.
Support pour Voyage AI (cloud) et SentenceTransformers (local).
"""

import os
import logging
from typing import List

logger = logging.getLogger(__name__)

# Essaie d'importer Voyage
try:
    import voyageai
    VOYAGE_AVAILABLE = True
except ImportError:
    VOYAGE_AVAILABLE = False

# Fallback sur SentenceTransformers
try:
    from sentence_transformers import SentenceTransformer
    ST_AVAILABLE = True
except ImportError:
    ST_AVAILABLE = False


class EmbeddingService:
    """
    Génère des embeddings pour le texte.
    Automatiquement choisit la meilleure option disponible.
    """

    def __init__(self):
        self.mode = self._select_mode()
        self._init_client()
        logger.info(f"Embeddings: mode {self.mode}")

    def _select_mode(self) -> str:
        """Choisit le service d'embeddings"""

        # 1. Voyage si API key disponible
        if VOYAGE_AVAILABLE and os.getenv("VOYAGE_API_KEY"):
            return "voyage"

        # 2. SentenceTransformers local
        if ST_AVAILABLE:
            return "local"

        raise RuntimeError(
            "Aucun service d'embeddings disponible. "
            "Installez voyageai ou sentence-transformers"
        )

    def _init_client(self):
        """Initialise le client selon le mode"""

        if self.mode == "voyage":
            self.client = voyageai.Client(api_key=os.getenv("VOYAGE_API_KEY"))
            self.model_name = "voyage-2"

        elif self.mode == "local":
            # Modèle léger et performant
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Modèle local chargé (all-MiniLM-L6-v2)")

    def embed(self, texts: List[str]) -> List[List[float]]:
        """
        Génère les embeddings pour une liste de textes.
        Retourne une liste de vecteurs.
        """

        if not texts:
            return []

        if self.mode == "voyage":
            return self._embed_voyage(texts)
        else:
            return self._embed_local(texts)

    def _embed_voyage(self, texts: List[str]) -> List[List[float]]:
        """Embeddings via Voyage AI"""
        result = self.client.embed(
            texts,
            model=self.model_name,
            input_type="document"
        )
        return result.embeddings

    def _embed_local(self, texts: List[str]) -> List[List[float]]:
        """Embeddings locaux avec SentenceTransformers"""
        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False
        )
        return embeddings.tolist()
