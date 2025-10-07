#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Script interactif pour creer un profil utilisateur."""

import sys
from pathlib import Path

# Ajoute le dossier parent au path
sys.path.insert(0, str(Path(__file__).parent.parent))

from rich.console import Console
from rich.prompt import Prompt, Confirm, IntPrompt
from rich.panel import Panel

from src.models.profile import UserProfile
from config.settings import PROFILES_DIR

console = Console()


def create_profile():
    """Cree un profil interactivement."""

    console.print(Panel.fit(
        "[bold cyan]Creation de Profil[/bold cyan]\n"
        "Repondez aux questions pour creer votre profil de recherche",
        border_style="cyan"
    ))

    # Nom du profil
    profile_name = Prompt.ask("\n[bold]Nom du profil[/bold]", default="default")

    # Informations de base
    name = Prompt.ask("[bold]Votre nom[/bold]")
    experience_years = IntPrompt.ask("[bold]Annees d'experience[/bold]", default=3)
    education = Prompt.ask("[bold]Niveau d'etudes[/bold]", default="Bac+5")

    # Competences
    console.print("\n[bold cyan]Competences[/bold cyan] (separees par des virgules)")
    skills_input = Prompt.ask("Ex: Python, Django, React")
    skills = [s.strip() for s in skills_input.split(",")]

    # Postes recherches
    console.print("\n[bold cyan]Postes recherches[/bold cyan] (separes par des virgules)")
    titles_input = Prompt.ask("Ex: Developpeur Python, Backend Engineer")
    job_titles = [t.strip() for t in titles_input.split(",")]

    # Secteurs
    console.print("\n[bold cyan]Secteurs d'activite[/bold cyan] (separes par des virgules)")
    industries_input = Prompt.ask("Ex: Fintech, E-commerce, SaaS", default="Tech")
    industries = [i.strip() for i in industries_input.split(",")]

    # Localisation
    console.print("\n[bold cyan]Localisations[/bold cyan] (separees par des virgules)")
    locations_input = Prompt.ask("Ex: Paris, Lyon, Remote", default="France")
    locations = [l.strip() for l in locations_input.split(",")]

    # Preference remote
    console.print("\n[bold cyan]Preference teletravail[/bold cyan]")
    console.print("1. Remote uniquement")
    console.print("2. Hybride (mix remote/bureau)")
    console.print("3. Sur site uniquement")
    console.print("4. Indifferent")

    remote_choice = IntPrompt.ask("Choix", default=2)
    remote_map = {
        1: "remote_only",
        2: "hybrid",
        3: "on_site",
        4: "any"
    }
    remote_preference = remote_map.get(remote_choice, "hybrid")

    # Salaire
    has_salary = Confirm.ask("\n[bold]Definir un salaire minimum?[/bold]", default=False)
    min_salary = None
    max_salary = None

    if has_salary:
        min_salary = IntPrompt.ask("Salaire minimum annuel (EUR)", default=40000)
        max_salary = IntPrompt.ask("Salaire maximum annuel (EUR)", default=70000)

    # Langues
    console.print("\n[bold cyan]Langues[/bold cyan] (separees par des virgules)")
    languages_input = Prompt.ask("Ex: Francais, Anglais", default="Francais, Anglais")
    languages = [l.strip() for l in languages_input.split(",")]

    # Bio
    console.print("\n[bold cyan]Bio courte[/bold cyan] (2-3 phrases)")
    bio = Prompt.ask("Decrivez-vous brievement")

    # Mots-cles obligatoires
    has_must_have = Confirm.ask("\n[bold]Mots-cles obligatoires?[/bold]", default=False)
    must_have_keywords = []

    if has_must_have:
        console.print("[dim]Mots qui DOIVENT apparaitre dans l'offre[/dim]")
        must_have_input = Prompt.ask("Mots-cles (separes par des virgules)", default="")
        if must_have_input:
            must_have_keywords = [k.strip() for k in must_have_input.split(",")]

    # Nice to have
    has_nice = Confirm.ask("[bold]Mots-cles bonus?[/bold]", default=False)
    nice_to_have = []

    if has_nice:
        console.print("[dim]Mots qui donnent des points bonus[/dim]")
        nice_input = Prompt.ask("Mots-cles (separes par des virgules)", default="")
        if nice_input:
            nice_to_have = [k.strip() for k in nice_input.split(",")]

    # Cree le profil
    profile = UserProfile(
        name=name,
        skills=skills,
        experience_years=experience_years,
        job_titles=job_titles,
        industries=industries,
        locations=locations,
        remote_preference=remote_preference,
        min_salary=min_salary,
        max_salary=max_salary,
        languages=languages,
        education=education,
        bio=bio,
        must_have_keywords=must_have_keywords,
        nice_to_have=nice_to_have
    )

    # Sauvegarde
    profile_path = PROFILES_DIR / f"{profile_name}.json"
    profile.save(profile_path)

    console.print(f"\n[bold green]Profil cree: {profile_path}[/bold green]")
    console.print("\nVous pouvez maintenant lancer:")
    console.print(f"[cyan]python scripts/run_search.py --profile {profile_name}[/cyan]")


if __name__ == "__main__":
    try:
        create_profile()
    except KeyboardInterrupt:
        console.print("\n[yellow]Creation annulee[/yellow]")
    except Exception as e:
        console.print(f"\n[red]Erreur: {e}[/red]")
        raise
