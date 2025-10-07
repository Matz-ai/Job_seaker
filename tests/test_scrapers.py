# ============================================================================
# tests/test_scrapers.py
# ============================================================================
"""
Tests pour les scrapers.
"""

import pytest
from src.scrapers.base import BaseScraper
from src.scrapers import get_all_scrapers


def test_base_scraper_interface():
    """Vérifie que BaseScraper a les bonnes méthodes."""
    assert hasattr(BaseScraper, 'scrape')
    assert hasattr(BaseScraper, 'safe_scrape')
    assert hasattr(BaseScraper, '_normalize_job')


def test_get_all_scrapers():
    """Vérifie qu'on récupère au moins un scraper."""
    scrapers = get_all_scrapers()
    assert len(scrapers) > 0
    assert all(isinstance(s, BaseScraper) for s in scrapers)


def test_scraper_normalization():
    """Test la normalisation des jobs."""
    scrapers = get_all_scrapers()
    if not scrapers:
        pytest.skip("Aucun scraper disponible")

    scraper = scrapers[0]

    raw_job = {
        'id': 'test_123',
        'title': '  Python Developer  ',
        'company': 'TestCorp',
        'description': 'Great job',
        'location': 'Paris',
        'remote': True,
        'url': 'https://example.com/job'
    }

    normalized = scraper._normalize_job(raw_job)

    assert normalized['title'] == 'Python Developer'  # Stripped
    assert normalized['source'] == scraper.name
    assert 'id' in normalized
