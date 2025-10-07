# ============================================================================
# Makefile
# ============================================================================
.PHONY: help install setup-profile search search-quick export-json export-html test clean lint format

help:
	@echo "Commandes disponibles:"
	@echo "  make install        - Installer les dépendances"
	@echo "  make setup-profile  - Créer un profil utilisateur"
	@echo "  make search         - Lancer une recherche complète"
	@echo "  make search-quick   - Recherche rapide (sans LLM)"
	@echo "  make export-json    - Exporter en JSON"
	@echo "  make export-html    - Exporter en HTML"
	@echo "  make test           - Lancer les tests"
	@echo "  make lint           - Vérifier le code"
	@echo "  make format         - Formater le code"
	@echo "  make clean          - Nettoyer les fichiers temporaires"

install:
	@echo "📦 Installation des dépendances..."
	pip install -r requirements.txt
	@echo "🗄️  Initialisation de la base de données..."
	python -c "from src.models.database import init_db; init_db()"
	@echo "📁 Création des dossiers..."
	mkdir -p data/profiles data/raw data/processed data/chroma_db logs
	touch data/.gitkeep data/profiles/.gitkeep
	@echo "✅ Installation terminée!"
	@echo ""
	@echo "Prochaines étapes:"
	@echo "1. Copie .env.example vers .env et remplis tes clés API"
	@echo "2. Lance: make setup-profile"
	@echo "3. Lance: make search"

setup-profile:
	@echo "🎯 Création de ton profil..."
	python scripts/setup_profile.py

search:
	@echo "🔍 Lancement de la recherche complète..."
	python scripts/run_search.py

search-quick:
	@echo "⚡ Recherche rapide (sans LLM)..."
	python scripts/run_search.py --quick

export-json:
	@echo "📄 Export JSON..."
	python scripts/export_results.py --format json

export-html:
	@echo "🌐 Export HTML..."
	python scripts/export_results.py --format html

export-csv:
	@echo "📊 Export CSV..."
	python scripts/export_results.py --format csv

test:
	@echo "🧪 Lancement des tests..."
	pytest tests/ -v --cov=src --cov-report=html

lint:
	@echo "🔍 Vérification du code..."
	flake8 src/ scripts/ --max-line-length=100 --ignore=E501,W503
	@echo "✅ Code propre!"

format:
	@echo "✨ Formatage du code..."
	black src/ scripts/ tests/ --line-length=100
	isort src/ scripts/ tests/ --profile black
	@echo "✅ Code formaté!"

clean:
	@echo "🧹 Nettoyage..."
	rm -rf data/raw/* data/processed/* logs/*.log
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	@echo "✅ Nettoyé!"

clean-all: clean
	@echo "🧹 Nettoyage complet (y compris DB et vector store)..."
	rm -rf data/chroma_db/*
	rm -f data/*.db
	@echo "⚠️  Base de données supprimée. Relance 'make install' si nécessaire."

dev:
	@echo "🚀 Mode développement..."
	@echo "Installe pre-commit hooks..."
	pip install pre-commit
	pre-commit install
	@echo "✅ Environnement de dev prêt!"
