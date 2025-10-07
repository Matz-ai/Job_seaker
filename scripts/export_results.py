#!/usr/bin/env python3
"""
Exporte les résultats de recherche dans différents formats.
JSON, CSV, HTML, ou même email.
"""

import sys
import json
import csv
from pathlib import Path
from datetime import datetime
import sqlite3

import click
from rich.console import Console

sys.path.insert(0, str(Path(__file__).parent.parent))

from config.settings import DATA_DIR, PROCESSED_DIR
from src.models.database import get_db

console = Console()


@click.command()
@click.option('--format', '-f',
              type=click.Choice(['json', 'csv', 'html', 'markdown']),
              default='json',
              help='Format de sortie')
@click.option('--limit', '-l', default=20, help='Nombre de résultats')
@click.option('--output', '-o', help='Fichier de sortie (optionnel)')
@click.option('--email', is_flag=True, help='Préparer pour envoi email')
@click.option('--min-score', default=0.0, help='Score minimum')
def export(format, limit, output, email, min_score):
    """
    Exporte les meilleurs résultats de la dernière recherche.

    Exemples:
        python export_results.py --format json
        python export_results.py --format html --email
        python export_results.py --format csv --limit 50 --output mes_jobs.csv
    """

    # Récupère les résultats de la DB
    jobs = fetch_top_jobs(limit, min_score)

    if not jobs:
        console.print("[yellow]Aucun résultat à exporter[/yellow]")
        console.print("Lancez d'abord une recherche avec: [cyan]python scripts/run_search.py[/cyan]")
        return

    console.print(f"[green]✅ {len(jobs)} offres à exporter[/green]\n")

    # Génère le fichier selon le format
    if format == 'json':
        content = export_json(jobs)
        default_filename = f"jobs_{datetime.now().strftime('%Y%m%d')}.json"

    elif format == 'csv':
        content = export_csv(jobs)
        default_filename = f"jobs_{datetime.now().strftime('%Y%m%d')}.csv"

    elif format == 'html':
        content = export_html(jobs, for_email=email)
        default_filename = f"jobs_{datetime.now().strftime('%Y%m%d')}.html"

    elif format == 'markdown':
        content = export_markdown(jobs)
        default_filename = f"jobs_{datetime.now().strftime('%Y%m%d')}.md"

    # Détermine le fichier de sortie
    if not output:
        output = PROCESSED_DIR / default_filename
    else:
        output = Path(output)

    # Sauvegarde
    output.parent.mkdir(parents=True, exist_ok=True)

    if format == 'csv':
        with open(output, 'w', encoding='utf-8', newline='') as f:
            f.write(content)
    else:
        with open(output, 'w', encoding='utf-8') as f:
            f.write(content)

    console.print(f"[bold green]✅ Exporté vers: {output}[/bold green]")

    if email and format == 'html':
        console.print("\n📧 Fichier prêt pour email. Copiez le contenu HTML dans votre client email.")


def fetch_top_jobs(limit: int, min_score: float) -> list:
    """Récupère les meilleurs jobs depuis la DB"""

    with get_db() as conn:
        cursor = conn.execute("""
            SELECT * FROM jobs
            WHERE final_score >= ?
            ORDER BY final_score DESC
            LIMIT ?
        """, (min_score, limit))

        columns = [desc[0] for desc in cursor.description]
        jobs = []

        for row in cursor.fetchall():
            job = dict(zip(columns, row))
            jobs.append(job)

    return jobs


def export_json(jobs: list) -> str:
    """Export JSON propre"""
    return json.dumps(jobs, ensure_ascii=False, indent=2)


def export_csv(jobs: list) -> str:
    """Export CSV"""
    from io import StringIO

    output = StringIO()

    if not jobs:
        return ""

    # Colonnes principales
    fieldnames = [
        'title', 'company', 'location', 'remote',
        'salary_min', 'salary_max', 'final_score',
        'keyword_score', 'semantic_score', 'llm_score',
        'url', 'source', 'posted_date'
    ]

    writer = csv.DictWriter(output, fieldnames=fieldnames, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(jobs)

    return output.getvalue()


def export_html(jobs: list, for_email: bool = False) -> str:
    """
    Export HTML joli.
    Peut être embarqué dans un email.
    """

    # Styles inline si c'est pour un email
    style = """
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; }
        h1 { color: #2563eb; margin-bottom: 10px; }
        h2 { color: #1e40af; font-size: 1.2em; margin-top: 20px; }
        .job { border: 1px solid #e5e7eb; border-radius: 8px; padding: 20px; margin: 20px 0; background: #f9fafb; }
        .job-title { font-size: 1.3em; font-weight: bold; color: #1f2937; margin-bottom: 8px; }
        .company { color: #6b7280; font-size: 1.1em; margin-bottom: 8px; }
        .meta { color: #9ca3af; font-size: 0.9em; margin: 5px 0; }
        .score { float: right; background: #10b981; color: white; padding: 5px 12px; border-radius: 20px; font-weight: bold; }
        .score.medium { background: #f59e0b; }
        .score.low { background: #6b7280; }
        .description { margin-top: 15px; line-height: 1.6; }
        .tags { margin-top: 10px; }
        .tag { display: inline-block; background: #dbeafe; color: #1e40af; padding: 4px 10px; border-radius: 4px; margin: 2px; font-size: 0.85em; }
        a { color: #2563eb; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
    """

    html_parts = [
        "<!DOCTYPE html>",
        "<html lang='fr'>",
        "<head>",
        "<meta charset='UTF-8'>",
        "<meta name='viewport' content='width=device-width, initial-scale=1.0'>",
        "<title>Résultats de Recherche d'Emploi</title>",
        style if not for_email else "",
        "</head>",
        "<body>",
        f"<h1>🎯 {len(jobs)} Offres d'Emploi Sélectionnées</h1>",
        f"<p>Exporté le {datetime.now().strftime('%d/%m/%Y à %H:%M')}</p>",
        "<hr>"
    ]

    for i, job in enumerate(jobs, 1):
        score = job.get('final_score', 0)
        score_class = 'high' if score >= 0.8 else ('medium' if score >= 0.6 else 'low')

        salary_info = ""
        if job.get('salary_min') and job.get('salary_max'):
            salary_info = f"<div class='meta'>💰 {job['salary_min']//1000}k - {job['salary_max']//1000}k€</div>"

        remote_badge = "🏠 Remote" if job.get('remote') else ""

        description = job.get('description', '')[:300] + "..." if len(job.get('description', '')) > 300 else job.get('description', '')

        html_parts.extend([
            f"<div class='job'>",
            f"<span class='score {score_class}'>{score:.2f}</span>",
            f"<div class='job-title'>{i}. {job['title']}</div>",
            f"<div class='company'>🏢 {job['company']}</div>",
            f"<div class='meta'>📍 {job['location']} {remote_badge}</div>",
            salary_info,
            f"<div class='meta'>📅 Publié: {job.get('posted_date', 'N/A')[:10]}</div>",
            f"<div class='meta'>🔗 <a href='{job['url']}' target='_blank'>Voir l'offre</a></div>",
            f"<div class='description'>{description}</div>",
            "</div>"
        ])

    html_parts.extend([
        "<hr>",
        f"<p style='text-align: center; color: #6b7280; margin-top: 40px;'>Généré par Job Hunt Agent</p>",
        "</body>",
        "</html>"
    ])

    return "\n".join(html_parts)


def export_markdown(jobs: list) -> str:
    """Export Markdown pour GitHub, Notion, etc."""
    lines = [
        f"# 🎯 Résultats de Recherche d'Emploi",
        f"",
        f"**{len(jobs)} offres sélectionnées** - Exporté le {datetime.now().strftime('%d/%m/%Y')}",
        f"",
        "---",
        ""
    ]

    for i, job in enumerate(jobs, 1):
        score = job.get('final_score', 0)
        salary = ""
        if job.get('salary_min') and job.get('salary_max'):
            salary = f" | 💰 {job['salary_min']//1000}k-{job['salary_max']//1000}k€"

        remote = " | 🏠 Remote" if job.get('remote') else ""

        lines.extend([
            f"## {i}. {job['title']} - Score: {score:.2f}",
            f"",
            f"**🏢 {job['company']}** | 📍 {job['location']}{remote}{salary}",
            f"",
            f"🔗 [Voir l'offre]({job['url']})",
            f"",
            f"📅 Publié: {job.get('posted_date', 'N/A')[:10]}",
            f"",
            "---",
            ""
        ])

    return "\n".join(lines)


if __name__ == "__main__":
    export()
