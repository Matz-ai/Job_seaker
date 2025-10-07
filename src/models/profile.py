"""
Modèle de profil utilisateur.
"""

from dataclasses import dataclass, asdict, field
from typing import List, Optional
import json
from pathlib import Path


@dataclass
class UserProfile:
    """Profil utilisateur pour la recherche d'emploi."""

    name: str
    skills: List[str]
    experience_years: int
    job_titles: List[str]
    industries: List[str]
    locations: List[str]
    remote_preference: str  # "remote_only", "hybrid", "on_site", "any"
    min_salary: Optional[int]
    max_salary: Optional[int]
    languages: List[str]
    education: str
    bio: str
    must_have_keywords: List[str] = field(default_factory=list)
    nice_to_have: List[str] = field(default_factory=list)

    def to_embedding_text(self) -> str:
        """Convertit le profil en texte pour embeddings."""
        parts = [
            f"Profil: {self.name}",
            f"Compétences: {', '.join(self.skills)}",
            f"Expérience: {self.experience_years} ans",
            f"Postes recherchés: {', '.join(self.job_titles)}",
            f"Secteurs: {', '.join(self.industries)}",
            f"Langues: {', '.join(self.languages)}",
            f"À propos: {self.bio}"
        ]
        return "\n".join(parts)

    def save(self, filepath: Path):
        """Sauvegarde le profil en JSON."""
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(asdict(self), f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, filepath: Path):
        """Charge un profil depuis JSON."""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return cls(**data)
