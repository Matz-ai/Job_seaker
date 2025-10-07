"""
Tests pour la recherche vectorielle.
"""

import pytest
from src.search.embeddings import EmbeddingService
from src.search.vector_store import VectorSearch
from src.models.profile import UserProfile


@pytest.fixture
def test_profile():
    return UserProfile(
        name="Test Profile",
        skills=["Python", "Django", "FastAPI"],
        experience_years=3,
        job_titles=["Backend Developer"],
        industries=["Tech"],
        locations=["Paris"],
        remote_preference="any",
        min_salary=None,
        max_salary=None,
        languages=["Français", "Anglais"],
        education="Bachelor",
        bio="Développeur passionné par Python"
    )


@pytest.fixture
def test_jobs():
    return [
        {
            'id': '1',
            'title': 'Python Developer',
            'company': 'TechCorp',
            'description': 'Nous cherchons un développeur Python avec Django',
            'requirements': 'Python, Django, PostgreSQL',
            'location': 'Paris',
            'remote': False,
        },
        {
            'id': '2',
            'title': 'Java Developer',
            'company': 'JavaCorp',
            'description': 'Expert Java Spring Boot requis',
            'requirements': 'Java, Spring Boot, MySQL',
            'location': 'Lyon',
            'remote': False,
        },
        {
            'id': '3',
            'title': 'Backend Engineer',
            'company': 'StartupXYZ',
            'description': 'Backend avec Python et FastAPI',
            'requirements': 'Python, FastAPI, Docker',
            'location': 'Remote',
            'remote': True,
        }
    ]


def test_embedding_service_initialization():
    """Test que le service d'embeddings s'initialise."""
    service = EmbeddingService()
    assert service.mode in ['voyage', 'local']
    print(f"Embeddings mode: {service.mode}")


def test_embedding_generation():
    """Test génération d'embeddings."""
    service = EmbeddingService()
    texts = ["Python developer position", "Java backend engineer role"]

    embeddings = service.embed(texts)

    assert len(embeddings) == 2
    assert len(embeddings[0]) > 0
    assert isinstance(embeddings[0], list)
    assert all(isinstance(x, float) for x in embeddings[0])

    print(f"Embedding dimension: {len(embeddings[0])}")


def test_vector_search_basic(test_profile, test_jobs):
    """Test recherche vectorielle basique."""
    vector_search = VectorSearch()

    ranked = vector_search.rank_jobs(test_jobs, test_profile)

    assert len(ranked) == 3
    assert all('semantic_score' in job for job in ranked)
    assert all(0 <= job['semantic_score'] <= 1 for job in ranked)

    # Le job Python devrait scorer plus haut que Java
    python_jobs = [j for j in ranked if 'Python' in j['title']]
    java_jobs = [j for j in ranked if 'Java' in j['title']]

    if python_jobs and java_jobs:
        avg_python = sum(j['semantic_score'] for j in python_jobs) / len(python_jobs)
        avg_java = sum(j['semantic_score'] for j in java_jobs) / len(java_jobs)
        assert avg_python > avg_java, "Python jobs should score higher"


def test_vector_search_empty():
    """Test avec liste vide."""
    vector_search = VectorSearch()
    profile = UserProfile(
        name="Test",
        skills=["Python"],
        experience_years=1,
        job_titles=["Dev"],
        industries=["Tech"],
        locations=["Paris"],
        remote_preference="any",
        min_salary=None,
        max_salary=None,
        languages=["FR"],
        education="Bachelor",
        bio="Test"
    )

    result = vector_search.rank_jobs([], profile)
    assert result == []


def test_similarity_scores_ordering(test_profile, test_jobs):
    """Test que les scores sont bien ordonnés."""
    vector_search = VectorSearch()
    ranked = vector_search.rank_jobs(test_jobs, test_profile)

    # Les jobs avec Python/FastAPI devraient scorer mieux
    scores = {job['id']: job['semantic_score'] for job in ranked}

    # Job 1 (Python Django) et Job 3 (Python FastAPI) devraient scorer mieux que Job 2 (Java)
    assert scores['1'] > scores['2'] or scores['3'] > scores['2']
