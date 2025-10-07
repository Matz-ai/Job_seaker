# ============================================================================
# tests/test_filters.py
# ============================================================================
"""
Tests pour les filtres.
"""

import pytest
from datetime import datetime, timedelta
from src.filters.keywords import KeywordFilter
from src.models.profile import UserProfile


@pytest.fixture
def test_profile():
    return UserProfile(
        name="Test",
        skills=["Python", "Django", "React"],
        experience_years=5,
        job_titles=["Backend Developer"],
        industries=["Tech"],
        locations=["Paris", "Remote"],
        remote_preference="hybrid",
        min_salary=50000,
        max_salary=70000,
        languages=["Français", "Anglais"],
        education="Master",
        bio="Test bio"
    )


@pytest.fixture
def test_jobs():
    return [
        {
            'id': '1',
            'title': 'Python Developer',
            'company': 'TechCorp',
            'description': 'Python Django PostgreSQL',
            'requirements': 'Python, Django',
            'location': 'Paris',
            'remote': False,
            'salary_min': 45000,
            'salary_max': 60000,
            'posted_date': datetime.now().isoformat(),
            'url': 'https://example.com/1',
            'source': 'Test'
        },
        {
            'id': '2',
            'title': 'Java Developer',
            'company': 'JavaCorp',
            'description': 'Java Spring Boot',
            'requirements': 'Java, Spring',
            'location': 'Lyon',
            'remote': False,
            'salary_min': 40000,
            'salary_max': 55000,
            'posted_date': (datetime.now() - timedelta(days=10)).isoformat(),
            'url': 'https://example.com/2',
            'source': 'Test'
        },
        {
            'id': '3',
            'title': 'Remote Python Engineer',
            'company': 'RemoteCo',
            'description': 'Python FastAPI React',
            'requirements': 'Python, FastAPI, React',
            'location': 'Remote',
            'remote': True,
            'salary_min': 55000,
            'salary_max': 75000,
            'posted_date': datetime.now().isoformat(),
            'url': 'https://example.com/3',
            'source': 'Test'
        }
    ]


def test_keyword_filter_basic(test_profile, test_jobs):
    """Test filtrage basique."""
    kw_filter = KeywordFilter(test_profile)
    filtered = kw_filter.filter(test_jobs)

    # Job 1: OK (Paris, Python, date OK, salaire limite)
    # Job 2: NOK (pas Python, date trop vieille, Lyon pas dans locations)
    # Job 3: OK (Remote, Python + React, bon salaire)

    assert len(filtered) >= 1
    assert all(job['keyword_score'] >= 0.3 for job in filtered)


def test_check_date(test_profile, test_jobs):
    """Test du filtre de date."""
    kw_filter = KeywordFilter(test_profile)

    assert kw_filter._check_date(test_jobs[0]) == True  # Aujourd'hui
    assert kw_filter._check_date(test_jobs[1]) == False  # 10 jours


def test_check_salary(test_profile, test_jobs):
    """Test du filtre de salaire."""
    kw_filter = KeywordFilter(test_profile)

    assert kw_filter._check_salary(test_jobs[0]) == True  # 60k max >= 50k min
    assert kw_filter._check_salary(test_jobs[1]) == False  # 55k max < 50k min (limite)


def test_keyword_score(test_profile, test_jobs):
    """Test du calcul de score."""
    kw_filter = KeywordFilter(test_profile)

    score_1 = kw_filter._compute_keyword_score(test_jobs[0])
    score_3 = kw_filter._compute_keyword_score(test_jobs[2])

    # Job 3 a plus de skills matchés (Python + React vs juste Python)
    assert score_3 > score_1
