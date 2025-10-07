# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Job Hunt Agent** is an AI-powered job search assistant that scrapes job listings, filters them based on user profiles, and ranks them using a multi-stage pipeline combining keyword matching, semantic search, and LLM analysis.

## Common Commands

### Setup and Installation
```bash
make install              # Install dependencies, init database, create directories
make setup-profile        # Interactive profile creation (data/profiles/)
```

### Running Searches
```bash
make search              # Full search with LLM analysis (slower, more accurate)
make search-quick        # Fast search without LLM (keyword + semantic only)
```

### Exporting Results
```bash
make export-json         # Export to JSON format
make export-html         # Export to HTML report
make export-csv          # Export to CSV
```

### Development
```bash
make test                # Run tests with pytest (coverage in htmlcov/)
make lint                # Check code with flake8
make format              # Format with black + isort
make clean               # Remove temp files, logs, __pycache__
make clean-all           # Also delete database and ChromaDB vectors
```

### Running Directly
```bash
python scripts/run_search.py                    # Use default profile
python scripts/run_search.py --profile custom   # Use custom profile
python scripts/run_search.py --quick            # Skip LLM analysis
python scripts/export_results.py --format csv   # Export results
```

## Architecture Overview

### Four-Stage Pipeline

The `JobAgent` (src/agent.py) orchestrates a sequential pipeline:

1. **Scraping** (`src/scrapers/`)
   - All scrapers inherit from `BaseScraper` with `scrape()` method
   - Each scraper normalizes output to standard job dict format
   - Rate limiting via `SCRAPER_DELAY` (default 1.0s)
   - Deduplication by URL
   - Available scrapers loaded dynamically in `src/scrapers/__init__.py`

2. **Keyword Filtering** (`src/filters/keywords.py`)
   - Hard filtering using `UserProfile.must_have_keywords`
   - Scores based on skill matches
   - Minimum threshold: `MIN_KEYWORD_SCORE` (default 0.3)

3. **Semantic Ranking** (`src/search/vector_store.py`)
   - Uses ChromaDB for vector similarity search
   - Embeddings via sentence-transformers
   - Compares job descriptions to profile embedding text
   - Top `SEMANTIC_TOP_K` results (default 50) proceed

4. **LLM Analysis** (`src/analysis/llm.py`)
   - ClaudeAnalyzer analyzes top `LLM_ANALYSIS_TOP_K` jobs (default 20)
   - Uses claude-sonnet-4 with structured JSON output
   - Provides: score (0-100), match_reasons, concerns, summary
   - Rate limited with 0.5s delay between requests
   - Jobs not analyzed inherit their semantic_score as llm_score

### Final Scoring

```python
final_score = (keyword_score × 0.2) + (semantic_score × 0.3) + (llm_score × 0.5)
```

Weights configurable via environment variables (`WEIGHT_KEYWORDS`, `WEIGHT_SEMANTIC`, `WEIGHT_LLM`). Must sum to 1.0.

## Key Components

### UserProfile (`src/models/profile.py`)

Dataclass containing:
- `skills`, `job_titles`, `industries`, `locations`
- `experience_years`, `education`, `bio`
- `must_have_keywords`, `nice_to_have`
- `remote_preference`: "remote_only" | "hybrid" | "on_site" | "any"
- `min_salary`, `max_salary`

Profiles saved as JSON in `data/profiles/{name}.json`. The `to_embedding_text()` method converts profile to text for semantic search.

### Database (`src/models/database.py`)

SQLite database at `data/jobs.db` with two tables:
- `jobs`: All scraped jobs with scores and analysis
- `search_runs`: Metadata about search executions

Helper functions: `init_db()`, `save_job()`, `get_db()` (context manager)

### Scrapers (`src/scrapers/`)

All scrapers follow the pattern:
```python
class CustomScraper(BaseScraper):
    def scrape(self, skills, locations, job_titles, **kwargs) -> List[Dict]:
        # Return list of raw job dicts
```

Base class (`base.py`) provides:
- `_normalize_job()`: Standardize to common schema
- `safe_scrape()`: Error handling wrapper
- `_rate_limit()`: Delay between requests

Current implementations: AdzunaScraper (API), RemoteOKScraper (web scraping)

### Vector Search (`src/search/vector_store.py`)

ChromaDB collection at `data/chroma_db/` stores job embeddings. The `VectorSearch.rank_jobs()` method:
1. Embeds all job descriptions
2. Adds to ChromaDB collection
3. Queries with profile embedding
4. Returns jobs sorted by similarity

## Configuration

Environment variables in `.env` (copy from `.env.example`):

**Required:**
- `ANTHROPIC_API_KEY`: For ClaudeAnalyzer

**Optional:**
- `VOYAGE_API_KEY`: For Voyage embeddings (falls back to sentence-transformers)
- `ADZUNA_APP_ID`, `ADZUNA_API_KEY`: Adzuna API credentials

**Search Parameters:**
- `MIN_KEYWORD_SCORE`: Minimum keyword score to pass filter (0-1)
- `SEMANTIC_TOP_K`: How many jobs pass to LLM stage
- `LLM_ANALYSIS_TOP_K`: How many jobs to analyze with Claude
- `MAX_JOBS_PER_SOURCE`: Limit per scraper

**Scoring Weights:**
- `WEIGHT_KEYWORDS`, `WEIGHT_SEMANTIC`, `WEIGHT_LLM` (must sum to 1.0)

**Scraper Behavior:**
- `SCRAPER_DELAY`: Seconds between requests
- `USER_AGENT`: HTTP user agent string

All paths managed in `config/settings.py` which creates required directories on import.

## Project Structure

```
src/
├── agent.py              # JobAgent orchestrator (main pipeline)
├── models/
│   ├── profile.py        # UserProfile dataclass
│   └── database.py       # SQLite helpers
├── scrapers/
│   ├── base.py           # BaseScraper abstract class
│   ├── __init__.py       # Dynamic scraper loading
│   ├── adzuna.py         # Adzuna API scraper
│   └── remoteok.py       # RemoteOK web scraper
├── filters/
│   └── keywords.py       # KeywordFilter for hard filtering
├── search/
│   ├── vector_store.py   # ChromaDB vector search
│   └── embeddings.py     # Embedding utilities
└── analysis/
    └── llm.py            # ClaudeAnalyzer for LLM scoring

scripts/
├── setup_profile.py      # Interactive profile creator
├── run_search.py         # CLI for running searches
└── export_results.py     # Export results to various formats

config/
└── settings.py           # Centralized config (loads .env)

data/
├── profiles/             # User profile JSON files
├── jobs.db               # SQLite database
├── chroma_db/            # ChromaDB vector storage
├── raw/                  # Raw scraping results
├── processed/            # Timestamped search results
└── logs/                 # Application logs
```

## Development Notes

- **Virtual Environment**: The project uses `job_venv/` for dependencies
- **Python Version**: Requires Python 3.10+
- **Entry Points**: Defined in setup.py as `job-hunt` and `job-export` console scripts
- **Testing**: Use pytest with coverage reports
- **Logging**: Configured via `LOG_LEVEL` env var (default: INFO)

### Adding a New Scraper

1. Create `src/scrapers/yoursite.py` inheriting from `BaseScraper`
2. Implement `scrape(**kwargs) -> List[Dict]` returning normalized job dicts
3. Import in `src/scrapers/__init__.py` and add to `get_all_scrapers()`
4. Handle API keys/config in `config/settings.py` and `.env.example`

### Testing Without API Keys

- Adzuna scraper falls back to `_mock_data()` when credentials missing
- Set `use_llm=False` in JobAgent or use `make search-quick`
- The pipeline gracefully skips unavailable scrapers
