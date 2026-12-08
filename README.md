# Engineering Atlas

> Maîtriser les fondamentaux. Décider avec méthode.

Le condensé de référence du Software Engineer & Tech Lead en français : fondamentaux CS, architecture, craft, stacks techniques, qualité, DevSecOps, exploitation/SRE et leadership. Le site est 100 % statique, sans backend, CDN externe, tracking ni clé API, avec une Content Security Policy stricte (`style-src 'self'`, `script-src 'self'`).

URL cible GitHub Pages : `https://soleanos.github.io/engineering-atlas/`

## Aperçu

- **22 règles d’or** numérotées avec anti-patterns, preuves attendues et liens croisés.
- **23 guides condensés** couvrant les 8 domaines de l’ingénieur (algorithmique & structures, réseau/HTTP/TLS, concurrence, system design, architecture hexagonale, 23 patterns GoF + 10 distribués, Clean Code/SOLID, Java/Spring, Angular, BFF/GraphQL, tests, NFR/SLO, code review, qualité numérique, CI/CD, sécurité, observabilité, cadrage C4, leadership et engineering agentique).
- **24 schémas SVG sur-mesure et uniques** (1 carte système en page d’accueil + 1 schéma dédié par guide, vérifiés sans répétition par `validate.py`).
- **6 projets & kits GitHub publics** (`@soleanos`) reliés depuis les fiches pertinentes et la page [Projets & kits](docs/assets.html).
- **50 pages HTML**, recherche plein texte locale (`Ctrl+K`) avec surlignage, filtres par domaine, barre de progression de lecture, ScrollSpy sur sommaire et thèmes sombre/clair.

## 1. Démarrage immédiat

Ouvrir `docs/index.html` dans un navigateur, ou servir localement via HTTP :

```powershell
python -m http.server 8000 --directory docs
```

Puis ouvrir http://localhost:8000.

## 2. Build et validation

```text
engineering-atlas/
├── content/
│   ├── __init__.py
│   ├── catalog.py           # 8 domaines, 22 règles d'or et 23 guides en Markdown
│   └── diagrams.py          # 24 schémas SVG distincts (accueil + 23 guides)
├── src/                     # CSS, JS (coloration syntaxique, recherche, ScrollSpy) et favicon
├── build.py                 # générateur statique
├── validate.py              # contrôle liens, ancres, Pages, unicité des schémas et CSP
├── requirements.txt         # dépendance unique : mistune==3.2.1
├── docs/                    # site statique généré prêt pour GitHub Pages
└── .github/                 # workflow GitHub Actions Pages & Dependabot
```

Pour régénérer et valider le site (Python 3.12+ recommandé) :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python build.py
python validate.py
```

`python validate.py` vérifie :
- tous les liens locaux, ancres `#fragment`, chemins relatifs compatibles GitHub Pages, `.nojekyll` et absence d’IDs HTML dupliqués ;
- l’unicité stricte de chaque schéma SVG (zéro `data-diagram` ni balise `<svg>` répétée) ;
- la conformité CSP (zéro attribut `style=` et zéro `<script>` inline) ;
- la complétude éditoriale des 23 guides et 22 règles.

## 3. Publier sur GitHub Pages

1. Commiter et pousser le dépôt sur GitHub (`git push -u origin main`).
2. Dans **Settings → Pages → Build and deployment → Source**, vérifier que **GitHub Actions** est bien sélectionné.
3. Le workflow [pages.yml](.github/workflows/pages.yml) exécute `python build.py` puis `python validate.py` sur Python 3.12, empaquette `docs/` avec `actions/upload-pages-artifact@v3` et publie sur `https://soleanos.github.io/engineering-atlas/` via `actions/deploy-pages@v4`.
