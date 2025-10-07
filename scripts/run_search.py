#!/usr/bin/env python3
"""
Script pour lancer une recherche d'emploi.
Usage simple, options claires.
"""

import sys
import logging
from pathlib import Path
from datetime import datetime

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint

# Ajoute le dossier parent au path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.agent import JobAgent
from src.models.profile import UserProfile
from config.settings import PROFILES_DIR, LOG_LEVEL

console = Console()


def setup_logging(verbose: bool):
    """Configure le logging"""
    level = logging.DEBUG if verbose else getattr(logging, LOG_LEVEL)

    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/search.log'),
            logging.StreamHandler()
        ]
    )


@click.command()
@click.option('--profile', '-p', default='default', help='Nom du profil à utiliser')
@click.option('--quick', '-q', is_flag=True, help='Recherche rapide sans LLM')
@click.option('--verbose', '-v', is_flag=True, help='Mode verbeux')
@click.option('--limit', '-l', default=20, help='Nombre de résultats à afficher')
def search(profile: str, quick: bool, verbose: bool, limit: int):
    """
    Lance une recherche d'emploi avec le profil spécifié.

    Exemples:
        python run_search.py
        python run_search.py --profile senior_dev
        python run_search.py --quick
        python run_search.py --verbose --limit 10
    """
    setup_logging(verbose)

    # Charge le profil
    profile_path = PROFILES_DIR / f"{profile}.json"

    if not profile_path.exists():
        console.print(f"[red]❌ Profil introuvable: {profile}[/red]")
        console.print(f"\nCréez-en un avec: [cyan]python scripts/setup_profile.py[/cyan]")

        # Liste les profils disponibles
        available = [p.stem for p in PROFILES_DIR.glob("*.json")]
        if available:
            console.print(f"\nProfils disponibles: {', '.join(available)}")
        return

    user_profile = UserProfile.load(profile_path)

    # Banner
    console.print(Panel.fit(
        f"[bold cyan]🎯 Job Hunt Agent[/bold cyan]\n"
        f"Profil: [yellow]{user_profile.name}[/yellow]\n"
        f"Mode: [green]{'Quick' if quick else 'Full'}[/green]",
        border_style="cyan"
    ))

    # Lance la recherche
    try:
        agent = JobAgent(user_profile, use_llm=not quick)
        results = agent.run()

        if not results:
            console.print("[yellow]Aucun résultat trouvé[/yellow]")
            return

        # Affichage des résultats
        display_results(results[:limit], agent.stats)

    except KeyboardInterrupt:
        console.print("\n[yellow]Recherche interrompue[/yellow]")
    except Exception as e:
        console.print(f"[red]❌ Erreur: {e}[/red]")
        if verbose:
            raise


def display_results(results: list, stats: dict):
    """Affiche joliment les résultats"""

    # Stats globales
    duration = (stats['end_time'] - stats['start_time']).seconds

    console.print(f"\n[bold green]✅ Recherche terminée en {duration}s[/bold green]")
    console.print(f"Offres scrapées: {stats['scraped']}")
    console.print(f"Offres filtrées: {stats['filtered']}")
    console.print(f"Offres analysées: {stats['analyzed']}\n")

    # Table des résultats
    table = Table(title="🎯 Top Offres", show_lines=True)

    table.add_column("#", style="cyan", width=3)
    table.add_column("Poste", style="bold", width=30)
    table.add_column("Entreprise", width=20)
    table.add_column("Lieu", width=15)
    table.add_column("Score", justify="right", style="green", width=8)
    table.add_column("Salaire", width=15)

    for i, job in enumerate(results, 1):
        # Score avec couleur
        score = job['final_score']
        if score >= 0.8:
            score_str = f"[bold green]{score:.2f}[/bold green]"
        elif score >= 0.6:
            score_str = f"[yellow]{score:.2f}[/yellow]"
        else:
            score_str = f"[dim]{score:.2f}[/dim]"

        # Salaire
        salary = ""
        if job.get('salary_min') and job.get('salary_max'):
            salary = f"{job['salary_min']//1000}k-{job['salary_max']//1000}k€"

        # Remote indicator
        location = job['location']
        if job['remote']:
            location = f"🏠 {location}"

        table.add_row(
            str(i),
            job['title'][:30],
            job['company'][:20],
            location[:15],
            score_str,
            salary
        )

    console.print(table)

    # Détails du top 3
    console.print("\n[bold]📋 Analyse détaillée (Top 3)[/bold]\n")

    for i, job in enumerate(results[:3], 1):
        console.print(f"[bold cyan]{i}. {job['title']} @ {job['company']}[/bold cyan]")
        console.print(f"   📍 {job['location']} {'🏠 Remote' if job['remote'] else ''}")
        console.print(f"   🔗 {job['url']}")
        console.print(f"   📊 Scores: KW:{job['keyword_score']:.2f} | Sem:{job['semantic_score']:.2f} | LLM:{job.get('llm_score', 0):.2f}")

        # Analyse LLM si disponible
        if job.get('llm_analysis'):
            import json
            try:
                analysis = json.loads(job['llm_analysis'])
                console.print(f"   💡 [italic]{analysis.get('summary', 'N/A')}[/italic]")

                if analysis.get('match_reasons'):
                    console.print(f"   ✅ Points forts:")
                    for reason in analysis['match_reasons'][:2]:
                        console.print(f"      • {reason}")

            except:
                pass

        console.print()


if __name__ == "__main__":
    # Créer le dossier logs s'il n'existe pas
    Path("logs").mkdir(exist_ok=True)
    search()
