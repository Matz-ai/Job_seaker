import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from src.models.profile import UserProfile
from config.settings import PROFILES_DIR

print("🎯 Configuration du profil de Marine Zinzen\n")

mon_profil = UserProfile(
    name="Marine Zinzen",

    # Compétences - Secteur associatif, droits humains, enfance
    skills=[
        # === PRIORITÉ 1: Gestion de projets associatifs ===
        "Gestion de projets", "Project Management", "Coordination",
        "Animation de réseaux", "Partenariats", "Fundraising",
        "Pilotage d'activités", "Gestion administrative",

        # === Droits humains & Protection de l'enfance ===
        "Droits de l'enfant", "Droits humains", "Human Rights",
        "Protection de l'enfance", "Child Protection",
        "Éducation aux droits humains", "Sensibilisation",
        "Prévention", "Accompagnement social",

        # === Communication & Animation ===
        "Animation pédagogique", "Formation", "Pédagogie",
        "Communication digitale", "Rédaction web",
        "Gestion réseaux sociaux", "Community Management",
        "Organisation d'événements", "Mobilisation citoyenne",

        # === Compétences transversales ===
        "Conseil", "Accompagnement", "Écoute active",
        "Représentation institutionnelle", "Plaidoyer", "Advocacy",
        "Gestion de base de données", "Reporting",
        "Microsoft Office", "Gestion administrative",

        # === International ===
        "Coopération internationale", "Droit international",
        "Relations interculturelles", "Environnement multiculturel",

        # === Langues ===
        "Français", "French", "Anglais", "English"
    ],

    # Expérience
    experience_years=6,  # 2018-2024 (stages + postes)

    # Postes recherchés - Secteur associatif/humanitaire
    job_titles=[
        # Gestion de projets
        "Chargée de projets", "Chargé de projet",
        "Chef de projet associatif", "Project Manager",
        "Coordinatrice de projets", "Coordinateur",

        # Droits humains / Enfance
        "Chargée de mission droits de l'enfant",
        "Chargé de mission protection de l'enfance",
        "Responsable programmes enfance",
        "Child Protection Officer",

        # Plaidoyer / Communication
        "Chargée de plaidoyer", "Advocacy Officer",
        "Chargée de communication associative",
        "Responsable partenariats",

        # Éducation / Animation
        "Chargée de l'éducation aux droits humains",
        "Coordinatrice pédagogique",
        "Responsable programmes éducatifs",

        # International
        "Program Officer", "Project Coordinator",
        "Human Rights Officer",

        # Variantes
        "Chargé de mission associatif",
        "Responsable de programmes",
        "Officer", "Coordinator"
    ],

    # Secteurs - Associatif, humanitaire, droits humains
    industries=[
        # ONG / Humanitaire
        "ONG", "NGO", "Humanitaire", "Humanitarian",
        "Association", "Non-profit", "Associatif",
        "Solidarité internationale", "International Development",

        # Droits humains
        "Droits humains", "Human Rights",
        "Protection de l'enfance", "Child Protection",
        "Droits de l'enfant", "Children's Rights",

        # Social / Éducation
        "Action sociale", "Social", "Éducation",
        "Education", "Jeunesse", "Youth",
        "Famille", "Family Support",

        # International
        "Coopération internationale", "International Cooperation",
        "Développement", "Development",

        # Public / Parapublic
        "Secteur public", "Public Sector",
        "Collectivité territoriale", "Services sociaux",

        # Fondations
        "Fondation", "Foundation", "Philanthropie"
    ],

    # Localisation - Paris + International
    locations=[
        # France
        "Paris", "Île-de-France", "France",
        "Région parisienne", "Malakoff", "Bruxelles",

        # Remote
        "Remote France", "Télétravail",
        "Hybride", "Hybrid",

        # International (expérience à distance)
        "Remote Europe", "Remote International",
        "Europe", "Belgique", "Suisse", "Genève",

        # Zones géographiques (si missions terrain)
        "Remote", "International"
    ],

    # Remote - Flexible (accepte hybride)
    remote_preference="hybrid",

    # Salaire - Secteur associatif parisien (6 ans d'expérience)
    min_salary=35000,  # Minimum acceptable
    max_salary=48000,  # Réaliste pour coordinateur/chef de projet

    # Langues
    languages=["Français", "French", "Anglais", "English"],

    # Formation
    education="Master droits de l'enfant (Université de Genève) + "
              "Maîtrise droit international (Paris II Panthéon-Assas) + "
              "Certifications ESSEC, Institut international des droits de l'homme",

    # Bio - Profil humanitaire/associatif
    bio=(
        "Professionnelle du secteur associatif avec 6 ans d'expérience en gestion de projets, "
        "droits humains et protection de l'enfance. Formation spécialisée en droits de l'enfant "
        "(Master Université de Genève) et droit international (Paris II). Expérience diversifiée "
        "chez Amnesty International Belgique (activisme et éducation aux droits humains), "
        "Fédération Adédom (conseil technique enfance-familles), et Association Mosaïques9 "
        "(responsable enfance-familles). Compétences clés : coordination de réseaux, "
        "développement de partenariats, animation pédagogique, représentation institutionnelle, "
        "gestion de projets et plaidoyer. Fondatrice de l'association Vacances de rue. "
        "Capacité démontrée à travailler avec des publics variés (enfants, familles, bénévoles, "
        "partenaires institutionnels) dans des environnements multiculturels. Forte sensibilité "
        "aux enjeux de protection de l'enfance et d'éducation aux droits fondamentaux. "
        "Recherche un poste à responsabilités en gestion de projets associatifs ou coordination "
        "de programmes, idéalement dans le secteur des droits humains, de l'enfance ou de "
        "l'éducation. Bilingue français-anglais, disponible pour missions en France ou à "
        "l'international."
    ),

    # Mots-clés OBLIGATOIRES - Secteur associatif
    must_have_keywords=[
        # Au moins un de ces termes doit être présent
        "projet", "projects", "coordinat", "mission",
        "associat", "ong", "ngo", "humanitaire"
    ],

    # Bonus - Augmente le score si présents
    nice_to_have=[
        # Organisations type
        "Amnesty", "UNICEF", "Save the Children", "Plan International",
        "Croix-Rouge", "Red Cross", "Médecins", "Action contre la Faim",
        "Secours Catholique", "Emmaüs", "Fondation",

        # Thématiques
        "Migration", "Réfugiés", "Refugees", "Inclusion",
        "Égalité", "Genre", "Gender", "Jeunesse",
        "Éducation populaire", "Animation socioculturelle",

        # Approches
        "Participation", "Empowerment", "Community-based",
        "Approche par les droits", "Rights-based",
        "Sensibilisation", "Mobilisation",

        # Outils / Méthodes
        "Cycle de projet", "Logical Framework",
        "Théorie du changement", "Suivi-évaluation",
        "Reporting bailleurs", "Gestion budgétaire",

        # Culture organisationnelle
        "Valeurs associatives", "Engagement", "Militantisme",
        "Bénévolat", "Volontariat", "Impact social",

        # International
        "Mission terrain", "Expatriation", "Coopération",
        "Développement durable", "ODD", "SDG"
    ]
)

# Sauvegarde
profile_path = PROFILES_DIR / "marine.json"
mon_profil.save(profile_path)

print(f"✅ Profil sauvegardé: {profile_path}\n")
print("=" * 70)
print("📋 PROFIL - MARINE ZINZEN")
print("=" * 70)
print(f"🎯 Cible: Chargée de projets / Coordinatrice (Secteur associatif)")
print(f"🌍 Géo: Paris, Île-de-France, International (hybride/remote)")
print(f"💰 Salaire: {mon_profil.min_salary:,}€ - {mon_profil.max_salary:,}€")
print(f"📍 Remote: Hybride accepté")
print()
print(f"🔧 Domaines d'expertise:")
print(f"   1. Gestion de projets associatifs")
print(f"   2. Droits de l'enfant & protection de l'enfance")
print(f"   3. Éducation aux droits humains")
print(f"   4. Coordination de réseaux & partenariats")
print()
print(f"📊 Postes visés: {len(mon_profil.job_titles)} titres")
print(f"   Principaux: Chargée de projets, Coordinatrice, Chef de projet...")
print()
print(f"🏢 Secteurs: ONG, associations, humanitaire, droits humains")
print(f"   Enfance, éducation, action sociale, solidarité internationale")
print()
print(f"⚡ Compétences: {len(mon_profil.skills)} skills")
print(f"   Focus: Project Management, Droits humains, Animation, Plaidoyer")
print()
print(f"✅ Filtres: 'projet', 'coordinat', 'mission', 'associat', 'ong'")
print("=" * 70)

print("\n🎯 Points forts pour le matching:")
print("  ✅ 6 ans d'expérience diversifiée (ONG internationale + associations)")
print("  ✅ Master spécialisé droits de l'enfant (Genève)")
print("  ✅ Expérience Amnesty International (notoriété)")
print("  ✅ Compétences complètes (gestion, animation, plaidoyer)")
print("  ✅ Fondatrice d'association (entrepreneuriat associatif)")
print("  ✅ Bilingue FR/EN, expérience multiculturelle")
print("  ✅ Certifications secteur (ESSEC, IIDH)")

print("\n💡 Stratégie de recherche:")
print("  1. Priorité: ONG moyennes/grandes (Amnesty, UNICEF, etc.)")
print("  2. Backup: Associations locales, fondations, collectivités")
print("  3. Géo: Paris/IDF prioritaire, ouvert international")
print("  4. Niveau: Postes confirmés (6 ans) avec responsabilités")

print("\n⚠️  Notes importantes:")
print("  • Salaire 35-48k€ = réaliste secteur associatif parisien")
print("  • Hybride = adapté au secteur (souvent présentiel partiel)")
print("  • Expérience variée = polyvalence appréciée en ONG")
print("  • Réseau Amnesty/Genève = atout pour postes internationaux")

print("\n🚀 Commandes de test:")
print()
print("# 1. Test GRATUIT (15-20 offres)")
print("python scripts/run_search.py --quick --profile marine --limit 20")
print()
print("# 2. Export résultats")
print("python scripts/export_results.py --format html --limit 20")
print()
print("# 3. Si satisfait → Test LLM (5 offres = ~$0.05)")
print("python scripts/run_search.py --profile marine --limit 5")
print()
print("# 4. Recherche complète (~$0.20)")
print("python scripts/run_search.py --profile marine --limit 20")

print("\n" + "=" * 70)
print("✨ Profil prêt ! Lance le test gratuit pour voir les résultats.")
print("=" * 70)

print("\n💼 Exemples d'organisations cibles:")
print("  🌍 Internationales: Amnesty, UNICEF, Save the Children, Plan")
print("  🇫🇷 Nationales: Secours Catholique, Croix-Rouge, Emmaüs")
print("  👶 Enfance: Apprentis d'Auteuil, SOS Villages d'Enfants, Enfance & Partage")
print("  🏛️  Institutionnelles: Défenseur des droits, CNAPE, collectivités")
print("  🌱 Fondations: Fondation de France, Fondation Abbé Pierre")
