# ============================================================================
# setup.py (optionnel, pour installation via pip)
# ============================================================================
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name="job-hunt-agent",
    version="0.1.0",
    author="Ton Nom",
    author_email="ton@email.com",
    description="Agent intelligent de recherche d'emploi avec IA",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/you/job-hunt-agent",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.10",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "job-hunt=scripts.run_search:search",
            "job-export=scripts.export_results:export",
        ],
    },
)
