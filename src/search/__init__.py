# ============================================================================
# src/search/__init__.py
# ============================================================================
"""Search module."""

from .embeddings import EmbeddingService
from .vector_store import VectorSearch

__all__ = ['EmbeddingService', 'VectorSearch']
