import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from src.models.profile import UserProfile
from config.settings import PROFILES_DIR

print("🎯 Configuration du profil de Mathieu Zinzen\n")

mon_profil = UserProfile(
    name="Mathieu Zinzen",

    # Compétences - PRIORISÉES pour GenAI/LLM
    skills=[
        # === PRIORITÉ 1: GenAI / LLM / RAG ===
        "LLM", "Large Language Models", "GenAI", "Generative AI",
        "RAG", "Retrieval-Augmented Generation", "MRAG",
        "LangChain", "LangGraph", "Multi-Agent", "AI Agents",
        "CrewAI", "AutoGen", "Agentic AI",
        "Prompt Engineering", "Fine-tuning",

        # === Core Data Science (polyvalence) ===
        "Python", "SQL", "Pandas", "NumPy",

        # === Machine Learning (backup) ===
        "Scikit-learn", "XGBoost", "Random Forest",
        "Feature Engineering", "Model Optimization",

        # === Deep Learning (backup) ===
        "TensorFlow", "PyTorch", "CNN", "NLP",
        "Transformers", "BERT", "GPT",

        # === Tools & Engineering ===
        "Git", "GitHub", "API", "REST",
        "Docker", "MLOps",

        # === Data ===
        "EDA", "Data Visualization", "Data Cleaning",
        "Statistics", "Linear Algebra", "Probabilities"
    ],

    # Expérience
    experience_years=1,  # Bootcamp + projets = junior

    # Postes recherchés - PRIORISÉS GenAI puis élargis
    job_titles=[
        # Priorité GenAI/LLM
        "Junior GenAI Engineer",
        "Junior LLM Engineer",
        "Junior AI Engineer - GenAI",
        "Junior Data Scientist - LLM",
        "Junior ML Engineer - NLP",

        # Généraliste (backup)
        "Junior Data Scientist",
        "Junior Machine Learning Engineer",
        "Junior AI/ML Engineer",
        "Junior Python Developer - AI",

        # Variantes
        "Data Scientist Junior",
        "ML Engineer Junior",
        "AI Engineer Entry Level"
    ],

    # Secteurs - LARGE sauf défense
    industries=[
        "Tech", "AI/ML", "GenAI", "LLM",
        "SaaS", "Startup", "Scale-up",
        "Fintech", "E-commerce", "EdTech",
        "Healthcare Tech", "Gaming", "Media",
        "Consulting", "Research", "B2B"
        # PAS de défense/armement
    ],

    # Localisation - INTERNATIONAL
    locations=[
        # France
        "Paris", "Remote France", "France",

        # Europe (principaux hubs tech)
        "Remote Europe", "Remote EU", "European Union",
        "Berlin", "Amsterdam", "London", "Dublin",
        "Barcelona", "Lisbon", "Stockholm", "Copenhagen",
        "Remote Germany", "Remote Netherlands", "Remote UK",
        "Remote Spain", "Remote Portugal", "Remote Sweden",

        # US
        "Remote US", "Remote USA", "United States",
        "Remote North America",

        # Général
        "Remote", "Full Remote", "Remote Worldwide",
        "Work from Anywhere", "100% Remote"
    ],

    # Remote OBLIGATOIRE (tu es en France, tu postules international)
    remote_preference="remote_only",

    # Salaire - PAS DE CONTRAINTE (varie par pays)
    min_salary=None,  # Ouvert à négociation
    max_salary=None,

    # Langues
    languages=["French", "English", "Français", "Anglais"],

    # Formation
    education="Data Science Bootcamp (Le Wagon) + IBM RAG & Agentic AI Specialization + "
              "Math-CS Engineering (CY-Tech)",

    # Bio - OPTIMISÉE pour GenAI/LLM + Remote International
    bio=(
        "Junior Data Scientist specializing in Generative AI, LLM applications, and "
        "Multi-Agent Systems. Recent graduate from Le Wagon bootcamp and IBM RAG & Agentic AI "
        "certification (2025), with hands-on experience in LangChain, LangGraph, RAG pipelines, "
        "and autonomous AI agents. Strong analytical foundation from mathematics engineering and "
        "2 years as a professional poker player (strategic thinking, data-driven decision-making). "
        "Proven ability in feature engineering, ML/DL modeling (XGBoost, CNN), and rapid learning "
        "of new technologies. Passionate about building intelligent systems that solve real-world "
        "problems. Seeking remote opportunities in Europe or US to contribute to cutting-edge "
        "GenAI/LLM projects while continuously growing technical expertise. "
        "Fluent in French and English, ready for international collaboration."
    ),

    # Mots-clés OBLIGATOIRES - "Junior" doit être présent
    must_have_keywords=[
        "junior"  # En lowercase pour matcher "Junior", "junior", "JUNIOR"
    ],

    # Bonus - Augmente le score si présents
    nice_to_have=[
        # GenAI stack
        "OpenAI", "Anthropic", "Claude", "ChatGPT", "GPT-4",
        "Hugging Face", "Vector Database", "Embeddings",
        "Semantic Search", "LlamaIndex",

        # Culture
        "Remote-first", "Async", "International team",
        "Startup", "Scale-up", "Fast-paced",
        "Learning", "Mentorship", "Growth",

        # Tools
        "AWS", "GCP", "Azure", "Kubernetes",
        "PostgreSQL", "MongoDB", "Redis",

        # Domains
        "Chatbot", "Virtual Assistant", "Search",
        "Recommendation", "Personalization"
    ]
)

# Sauvegarde
profile_path = PROFILES_DIR / "mathieu.json"
mon_profil.save(profile_path)

print(f"✅ Profil sauvegardé: {profile_path}\n")
print("=" * 70)
print("📋 PROFIL - MATHIEU ZINZEN")
print("=" * 70)
print(f"🎯 Cible: Junior GenAI/LLM Engineer (Remote International)")
print(f"🌍 Géo: UE + US + Worldwide Remote")
print(f"💰 Salaire: Ouvert (varie selon pays)")
print(f"📍 Remote: Obligatoire (remote_only)")
print()
print(f"🔧 Stack prioritaire:")
print(f"   1. LLM/GenAI/RAG (LangChain, agents)")
print(f"   2. ML/DL (backup - scikit-learn, PyTorch)")
print(f"   3. Data Science généraliste")
print()
print(f"📊 Postes visés: {len(mon_profil.job_titles)} titres")
print(f"   Principaux: Junior GenAI Engineer, Junior LLM Engineer...")
print()
print(f"🏢 Secteurs: Large (sauf défense/armement)")
print(f"   Tech, AI/ML, SaaS, Startups, Fintech, EdTech...")
print()
print(f"⚡ Compétences: {len(mon_profil.skills)} skills")
print(f"   Focus: LLM, RAG, LangChain, Multi-Agent, GenAI")
print()
print(f"✅ Filtre obligatoire: 'junior' dans l'offre")
print("=" * 70)

print("\n🎯 Points forts pour le matching:")
print("  ✅ Formation récente GenAI (IBM RAG & Agentic AI 2025)")
print("  ✅ Stack ultra-tendance (LangChain, RAG, agents)")
print("  ✅ Background analytique différenciant (poker pro)")
print("  ✅ Bilingue FR/EN pour postes internationaux")
print("  ✅ Expérience projets concrets (chess optimization)")
print("  ✅ Recherche remote-only = élargit le marché")

print("\n💡 Stratégie de recherche:")
print("  1. Priorité: Junior GenAI/LLM roles (marché de niche)")
print("  2. Backup: Junior Data Scientist généraliste (plus d'offres)")
print("  3. Géo: Remote EU/US = beaucoup plus d'opportunités")
print("  4. Filtre 'junior' = évite les faux positifs senior")

print("\n⚠️  Notes importantes:")
print("  • Pas de filtre salaire = trouvera des offres US (60-120k$)")
print("  • Remote-only = normal pour international")
print("  • 'Junior' obligatoire = élimine les seniors")
print("  • Défense/armement PAS dans les secteurs")

print("\n🚀 Commandes de test:")
print()
print("# 1. Test GRATUIT (15-20 offres)")
print("python scripts/run_search.py --quick --profile mathieu --limit 20")
print()
print("# 2. Export résultats")
print("python scripts/export_results.py --format html --limit 20")
print()
print("# 3. Si satisfait → Test LLM (5 offres = ~$0.05)")
print("python scripts/run_search.py --profile mathieu --limit 5")
print()
print("# 4. Recherche complète (~$0.20)")
print("python scripts/run_search.py --profile mathieu --limit 20")

print("\n" + "=" * 70)
print("✨ Profil prêt ! Lance le test gratuit pour voir les résultats.")
print("=" * 70)

# Sauvegarde
profile_path = PROFILES_DIR / "mathieu.json"
mon_profil.save(profile_path)

print(f"✅ Profil sauvegardé: {profile_path}\n")
print("=" * 60)
print("📋 RÉCAPITULATIF DU PROFIL")
print("=" * 60)
print(f"Nom: {mon_profil.name}")
print(f"Postes: {', '.join(mon_profil.job_titles[:3])}...")
print(f"Compétences: {len(mon_profil.skills)} skills")
print(f"  → Core: Python, SQL, ML, DL")
print(f"  → Spécialité: {', '.join(['RAG', 'LangChain', 'Multi-Agent'])}")
print(f"Expérience: {mon_profil.experience_years} an (junior)")
print(f"Localisation: {', '.join(mon_profil.locations[:3])}")
print(f"Remote: {mon_profil.remote_preference}")
print(f"Salaire: {mon_profil.min_salary:,}€ - {mon_profil.max_salary:,}€")
print(f"Langues: {', '.join(mon_profil.languages)}")
print("=" * 60)

print("\n🎯 Points forts de ton profil:")
print("  ✅ Formation récente + à jour (IBM RAG 2025)")
print("  ✅ Stack GenAI/LLM tendance (LangChain, agents)")
print("  ✅ Background analytique unique (poker pro)")
print("  ✅ Solide base math (prépa intégrée)")
print("  ✅ Projets concrets (chess optimization)")

print("\n💡 Ajustements recommandés:")
print("  1. Si tu veux UNIQUEMENT du remote: change remote_preference='remote_only'")
print("  2. Si tu vises des postes mid-level: augmente experience_years=2")
print("  3. Si tu veux éviter certains secteurs: retire-les de industries")
print("  4. Si 'Junior' est obligatoire: ajoute dans must_have_keywords=['Junior']")

print("\n🚀 Prochaines étapes:")
print("  1. Ajuste ce fichier si besoin")
print("  2. Relance: python test_mon_profil.py")
print("  3. Test GRATUIT: python scripts/run_search.py --quick --profile mathieu --limit 15")
print("  4. Si satisfait: python scripts/run_search.py --profile mathieu --limit 5")

print("\n⚠️  Note sur les salaires:")
print("  Junior DS Paris: 35-50k€ (bootcamp)")
print("  Avec ton profil (math + poker): 38-52k€ est réaliste")
print("  Mid-level (2-3 ans): 50-70k€")
