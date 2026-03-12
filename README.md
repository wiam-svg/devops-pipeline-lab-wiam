# 🎯 Analyseur de Sentiments

Une application Streamlit pour analyser les sentiments d'un texte en utilisant la bibliothèque TextBlob.

## 📋 Fonctionnalités

- **Analyse de sentiment**: Classifie le texte en Positif, Négatif ou Neutre
- **Score de Polarité**: Mesure l'intensité du sentiment (-1 à +1)
- **Subjectivité**: Évalue le caractère subjectif du texte (0 à 1)
- **Interface intuitive**: Interface utilisateur simple et agréable avec Streamlit

## 🗂️ Structure du Projet

```
project/
│
├── .github/
│   └── workflows/
│       └── ci.yml                # Pipeline CI/CD GitHub Actions
│
├── src/
│   └── sentiment_app.py          # Application principale
│
├── tests/
│   └── (tests unitaires à ajouter)
│
└── README.md                      # Ce fichier
```

## 🚀 Pipeline CI/CD

Le projet utilise **GitHub Actions** pour l'intégration continue.

### Configuration du Pipeline

Le fichier `.github/workflows/ci.yml` déclenche automatiquement:
- **Sur chaque push** aux branches `main` ou `develop`
- **Sur chaque pull request** vers `main` ou `develop`

### Étapes du Pipeline

1. ✅ **Checkout du code** - Récupère le code du repository
2. ✅ **Configuration Python** - Configure Python 3.9, 3.10, 3.11
3. ✅ **Installation des dépendances** - Installe les packages requis
4. ✅ **Linting** - Vérifie la qualité du code avec flake8
5. ✅ **Vérification de la syntaxe** - Compile le code Python
6. ✅ **Exécution des tests** - Lance les tests avec pytest

## 📥 Installation

1. **Cloner le projet**:
   ```bash
   git clone <repository-url>
   cd project
   ```

2. **Créer un environnement virtuel** (recommandé):
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```

3. **Installer les dépendances**:
   ```bash
   pip install streamlit textblob
   ```

## ▶️ Utilisation

Exécutez l'application avec:

```bash
streamlit run src/sentiment_app.py
```

L'application s'ouvrira dans votre navigateur par défaut à `http://localhost:8501`.

## 📊 Comment ça fonctionne

1. Entrez un texte dans la zone de saisie
2. Cliquez sur "Analyser le sentiment"
3. Consultez les résultats:
   - **Sentiment**: Classification (Positif, Négatif, Neutre)
   - **Polarité**: Score numérique (-1 à +1)
   - **Subjectivité**: Niveau de subjectivité (0 à 1)

## 📦 Dépendances

- **Streamlit**: Framework web pour les applications ML
- **TextBlob**: Bibliothèque NLP pour l'analyse de sentiments

## 📝 Licence

Ce projet est sous licence libre. Consultez le fichier LICENSE pour plus de détails.

## 👤 Auteur

DevOps Pipeline Lab

---

**Note**: Pour plus d'informations sur TextBlob, consultez la [documentation officielle](https://textblob.readthedocs.io/).
