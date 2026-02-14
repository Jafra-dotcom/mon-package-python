# Instructions pour Utiliser le Projet

## 📋 Vue d'ensemble

Ce projet est un package Python professionnel complet avec toutes les bonnes pratiques :
- ✅ Structure de projet optimale avec src layout
- ✅ Gestion des dépendances avec Poetry
- ✅ Tests unitaires avec Pytest
- ✅ Couverture de code
- ✅ Linting et formatage avec Ruff
- ✅ Pre-commit hooks
- ✅ Documentation Sphinx
- ✅ CI/CD avec GitHub Actions
- ✅ Prêt pour publication sur PyPI

## 🚀 Démarrage Rapide

### 1. Prérequis

Installer Python 3.10+ et pipx :

```bash
# Sur macOS/Linux
python3 -m pip install --user pipx
python3 -m pipx ensurepath

# Sur Windows
py -m pip install --user pipx
py -m pipx ensurepath
```

### 2. Installer Poetry

```bash
pipx install poetry
```

### 3. Initialiser le Projet

```bash
# Se placer dans le dossier du projet
cd package_python_project

# Installer les dépendances
poetry install

# Activer l'environnement virtuel
poetry shell
```

### 4. Installer les Pre-commit Hooks

```bash
pre-commit install
```

## 🧪 Tests

### Exécuter tous les tests

```bash
poetry run pytest
```

### Avec couverture de code

```bash
poetry run pytest --cov
```

### Avec rapport HTML de couverture

```bash
poetry run pytest --cov --cov-report=html
# Ouvrir htmlcov/index.html dans un navigateur
```

### Tests en mode verbose

```bash
poetry run pytest -v
```

## 🎨 Qualité du Code

### Vérifier avec Ruff

```bash
# Vérification
ruff check .

# Vérification avec corrections automatiques
ruff check --fix .

# Formatage
ruff format .
```

### Exécuter les pre-commit hooks manuellement

```bash
pre-commit run --all-files
```

## 📚 Documentation

### Construire la documentation

```bash
cd docs/
make html
```

### Visualiser la documentation

Ouvrir `docs/build/html/index.html` dans votre navigateur.

### Nettoyer la documentation

```bash
cd docs/
make clean
```

## ▶️ Exécuter le Code

### Script de démonstration

```bash
python main.py
```

### Utiliser le package en Python

```python
from mon_package_python.string_ops import reverse_string, count_vowels
from mon_package_python.math_ops import factorial, fibonacci

# Exemples
print(reverse_string("Hello"))
print(count_vowels("Python"))
print(factorial(5))
print(fibonacci(10))
```

## 🔨 Construction du Package

### Construire le package

```bash
poetry build
```

Cela créera un dossier `dist/` avec :
- Un fichier `.whl` (wheel)
- Un fichier `.tar.gz` (source distribution)

### Installer localement

```bash
pip install dist/mon_package_python-0.1.0-py3-none-any.whl
```

## 🌐 Git et GitHub

### Initialiser Git

```bash
git init
git add .
git commit -m "Initial commit"
```

### Créer un dépôt sur GitHub

1. Allez sur GitHub et créez un nouveau dépôt
2. Ne cochez PAS "Initialize with README"
3. Suivez les instructions pour pousser un dépôt existant :

```bash
git remote add origin https://github.com/username/mon-package-python.git
git branch -M main
git push -u origin main
```

### Workflow Git standard

```bash
# Créer une branche pour une nouvelle fonctionnalité
git checkout -b feature/ma-fonctionnalite

# Faire vos modifications
# ...

# Ajouter et commiter
git add .
git commit -m "feat: ajoute une nouvelle fonctionnalité"

# Pousser
git push origin feature/ma-fonctionnalite

# Créer une Pull Request sur GitHub
```

## 🚢 Publication sur PyPI

### 1. Créer un compte PyPI

Allez sur https://pypi.org et créez un compte.

### 2. Créer un token API

1. Allez dans Account Settings > API tokens
2. Créez un nouveau token avec scope "Entire account"
3. Copiez le token (il ne sera affiché qu'une fois)

### 3. Configurer Poetry

```bash
poetry config pypi-token.pypi pypi-VOTRE_TOKEN_ICI
```

### 4. Publier

```bash
# Construire
poetry build

# Publier
poetry publish
```

### 5. Vérifier

Votre package sera visible sur https://pypi.org/project/mon-package-python/

## 📋 Configuration GitHub Actions

### 1. Activer les permissions d'écriture

1. Allez dans Settings > Actions > General
2. Sous "Workflow permissions", sélectionnez "Read and write permissions"
3. Cliquez sur "Save"

### 2. Configurer GitHub Pages

1. Allez dans Settings > Pages
2. Sous "Source", sélectionnez "Deploy from a branch"
3. Sous "Branch", sélectionnez "gh-pages" et "/ (root)"
4. Cliquez sur "Save"

### 3. Les workflows s'exécuteront automatiquement

- `tests.yaml` : À chaque push et PR
- `sphinx_doc.yaml` : À chaque push sur main/master

### 4. Voir la documentation

Une fois déployée, la documentation sera accessible à :
https://username.github.io/mon-package-python/

## 🔧 Personnalisation

### Modifier les métadonnées

Éditez `pyproject.toml` :

```toml
[tool.poetry]
name = "votre-nom-de-package"
version = "0.1.0"
description = "Votre description"
authors = ["Votre Nom <email@example.com>"]
```

### Ajouter des dépendances

```bash
# Dépendance de production
poetry add requests

# Dépendance de développement
poetry add --group dev black
```

### Mettre à jour les dépendances

```bash
poetry update
```

## 📊 Structure du Projet

```
package_python_project/
├── .github/
│   └── workflows/          # GitHub Actions
│       ├── tests.yaml
│       └── sphinx_doc.yaml
├── docs/                   # Documentation Sphinx
│   ├── api/
│   ├── conf.py
│   ├── index.rst
│   ├── installation.rst
│   ├── quickstart.rst
│   └── Makefile
├── src/
│   └── mon_package_python/
│       ├── __init__.py
│       ├── string_ops.py
│       └── math_ops.py
├── tests/                  # Tests unitaires
│   ├── __init__.py
│   ├── test_string_ops.py
│   └── test_math_ops.py
├── .gitignore
├── .pre-commit-config.yaml
├── CONTRIBUTING.md
├── LICENSE
├── main.py
├── pyproject.toml
└── README.md
```

## 🆘 Dépannage

### Problème : Poetry n'est pas reconnu

```bash
# Fermer et rouvrir le terminal
# Ou ajouter Poetry au PATH manuellement
```

### Problème : Les tests échouent

```bash
# Vérifier que toutes les dépendances sont installées
poetry install

# Vérifier que l'environnement est activé
poetry shell
```

### Problème : Pre-commit échoue

```bash
# Réinstaller
pre-commit uninstall
pre-commit install

# Exécuter manuellement
pre-commit run --all-files
```

### Problème : La documentation ne se construit pas

```bash
# Vérifier que Sphinx est installé
poetry add sphinx sphinx_rtd_theme

# Nettoyer et reconstruire
cd docs/
make clean
make html
```

## 📚 Ressources Supplémentaires

- [Documentation Poetry](https://python-poetry.org/docs/)
- [Documentation Pytest](https://docs.pytest.org/)
- [Documentation Ruff](https://docs.astral.sh/ruff/)
- [Documentation Sphinx](https://www.sphinx-doc.org/)
- [Guide GitHub Actions](https://docs.github.com/en/actions)
- [Guide PyPI](https://packaging.python.org/)

## 💡 Conseils

1. **Commiter souvent** avec des messages clairs
2. **Tester avant de commiter** (les pre-commit hooks vous y aident)
3. **Documenter votre code** avec des docstrings
4. **Maintenir une couverture de tests élevée** (>80%)
5. **Suivre le semantic versioning** pour les versions
6. **Lire CONTRIBUTING.md** avant de contribuer

Bon codage ! 🚀
