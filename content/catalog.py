"""Référentiel éditorial complet d'Engineering Atlas.

- 8 domaines structurants (CATEGORIES)
- 22 règles d'or actionnables avec preuves attendues et liens croisés (RULES)
- 23 guides condensés couvrant fondamentaux CS, architecture, craft, stacks, qualité, DevSecOps, run et leadership (GUIDES)
"""

from __future__ import annotations

CATEGORIES: dict[str, dict[str, str]] = {
    "Fundamentals": {
        "label": "Fondamentaux CS",
        "short": "Fondamentaux",
        "icon": "λ",
        "desc": "Algorithmique, réseau, concurrence et conception de systèmes distribués.",
        "accent": "fundamentals",
    },
    "Architecture": {
        "label": "Architecture",
        "short": "Architecture",
        "icon": "◇",
        "desc": "Hexagonale, DDD, patterns, contrats d'API et modèles de données.",
        "accent": "architecture",
    },
    "Craft": {
        "label": "Clean Code & Craft",
        "short": "Craft",
        "icon": "{ }",
        "desc": "Lisibilité, cohésion, SOLID, gestion de la dette et conventions d'équipe.",
        "accent": "craft",
    },
    "Stack": {
        "label": "Stacks techniques",
        "short": "Stacks",
        "icon": "</>",
        "desc": "Java & Spring Boot, Angular & performance frontend, BFF & GraphQL.",
        "accent": "stack",
    },
    "Quality": {
        "label": "Qualité & Tests",
        "short": "Qualité",
        "icon": "✓",
        "desc": "Stratégie de test, NFR/SLO, revue de code et qualité numérique.",
        "accent": "quality",
    },
    "Delivery": {
        "label": "DevSecOps & Sécurité",
        "short": "DevSecOps",
        "icon": "↗",
        "desc": "CI/CD, artefacts immuables, sécurité applicative et supply chain.",
        "accent": "delivery",
    },
    "Run": {
        "label": "Exploitation & SRE",
        "short": "Exploitation",
        "icon": "◉",
        "desc": "Observabilité OpenTelemetry, gestion d'incidents et résilience en production.",
        "accent": "run",
    },
    "Leadership": {
        "label": "Leadership & IA",
        "short": "Leadership",
        "icon": "◎",
        "desc": "Cadrage, ADR, arbitrages Tech Lead et workflows agentiques maîtrisés.",
        "accent": "leadership",
    },
}

# (num, slug, title, category, summary, related_guides, related_repos, body)
RULES = [
    (
        "01",
        "quality",
        "Qualité dès le premier commit",
        "Qualité",
        "La qualité est une propriété du produit, pas une phase de validation tardive.",
        ["clean-code", "testing", "code-review"],
        ["engineering-atlas"],
        """## Pourquoi cette règle
Corriger un défaut en production coûte beaucoup plus cher qu'à la conception ou lors de la revue de PR. Déplacer la détection vers la gauche réduit les retours arrière, accélère les livraisons et protège la confiance dans le socle de code.

## En pratique
- Définir une Definition of Done partagée : comportement vérifié, code relu, sécurité contrôlée, documentation et migrations à jour.
- Automatiser lint, compilation, tests et analyse statique (SonarQube ou équivalent) dès la PR, puis compléter par une revue humaine focalisée sur le design et le risque.
- Appliquer le Quality Gate sur le **nouveau code** (Clean as You Code) pour améliorer progressivement un existant sans bloquer l'équipe sur tout l'historique.
- Traiter les vulnérabilités et défauts critiques avant fusion ; toute exception doit avoir un propriétaire et une date d'expiration.

## Anti-patterns à éviter
- Viser 80 % de couverture brute avec des tests sans assertions significatives.
- Accepter des contournements permanents (`@Disabled`, `NOSONAR`, `skipTests`) sous la pression d'une release.
- Confondre qualité du code et perfectionnisme esthétique en ignorant la valeur métier.

> **Preuve attendue :** pipeline CI vert sur le nouveau code, rapport d'analyse sans défaut bloquant et revue humaine approuvée.""",
    ),
    (
        "02",
        "security",
        "Sécurité by design",
        "Sécurité",
        "Réduire la surface d'attaque et vérifier chaque frontière de confiance dès la conception.",
        ["security", "api-design", "frontend"],
        [],
        """## Pourquoi cette règle
La sécurité ne s'ajoute pas par vernis avant la mise en production. Une faille d'autorisation, une injection ou un secret exposé compromet l'intégrité des données, la conformité et la disponibilité du service.

## En pratique
- Réaliser un modèle de menaces (STRIDE) avant tout développement manipulant identité, paiement, données personnelles ou intégration externe.
- Valider les entrées par allowlist côté serveur, utiliser des requêtes SQL paramétrées, encoder les sorties et contrôler l'autorisation **sur chaque ressource** (prévention BOLA/IDOR).
- Chiffrer en transit (TLS 1.2+/1.3) et au repos selon la classification ; hacher les mots de passe avec Argon2id ou bcrypt.
- Sortir les secrets de Git (vault ou variables de plateforme), appliquer le moindre privilège et configurer des cookies `Secure`, `HttpOnly` et `SameSite` adaptés.
- Automatiser SAST, SCA, détection de secrets et scan d'images en CI.

## Anti-patterns à éviter
- S'appuyer uniquement sur l'UI pour masquer une action ou un bouton sans contrôle serveur.
- Désactiver la validation TLS en développement ou copier des certificats sans politique de rotation.
- Renvoyer des stack traces ou messages techniques détaillés à un client externe.

> **Preuve attendue :** modèle de menaces à jour, tests d'autorisation négatifs (401/403) passants et zéro secret détecté dans le dépôt.""",
    ),
    (
        "03",
        "contract",
        "Contract First",
        "API",
        "Convenir du contrat d'interface avant d'écrire son implémentation.",
        ["api-design", "graphql-bff", "testing"],
        [],
        """## Pourquoi cette règle
Quand producteur et consommateurs codent sans contrat partagé, les incompatibilités apparaissent tardivement lors de l'intégration. Le contrat devient la source de vérité commune et débloque le travail en parallèle.

## En pratique
- Décrire ressources, opérations, schémas, contraintes, codes d'erreur (RFC 9457), pagination et sécurité dans OpenAPI (ou schéma GraphQL/Protobuf).
- Faire relire le contrat par les consommateurs réels et exposer un mock dès la validation.
- Gérer les DTO aux frontières de l'application sans jamais faire fuiter les modèles générés dans le cœur du domaine.
- Automatiser le lint du contrat (Spectral ou équivalent) et les tests de conformité producteur/consommateur.

## Anti-patterns à éviter
- Générer un OpenAPI approximatif a posteriori depuis des contrôleurs déjà couplés à la base de données.
- Exposer directement des entités JPA en JSON.
- Oublier de spécifier les cas d'erreur, l'idempotence et les limites de pagination.

> **Preuve attendue :** spécification OpenAPI/GraphQL versionnée, relue par les consommateurs et validée par des tests de contrat en CI.""",
    ),
    (
        "04",
        "versioning",
        "Compatibilité et versioning",
        "API",
        "Faire évoluer les contrats et événements sans casser les consommateurs existants.",
        ["api-design", "data", "graphql-bff"],
        [],
        """## Pourquoi cette règle
Un changement anodin côté serveur (champ renommé, nouvelle contrainte obligatoire, valeur d'enum inattendue) peut provoquer une panne silencieuse ou un crash chez des clients encore en circulation.

## En pratique
- Privilégier les évolutions additives et tolérantes (Postel's law : strict en émission, tolérant en réception).
- Distinguer explicitement le versionnement du contrat d'API (`/v1/orders` ou en-tête) du SemVer de l'artefact logiciel.
- Traiter toute suppression, changement de type, durcissement de validation ou ajout d'enum consommé par un client strict comme une rupture potentielle.
- Déprécier progressivement avec calendrier, en-têtes `Deprecation`/`Sunset`, télémétrie d'usage et guide de migration.

## Anti-patterns à éviter
- Modifier la sémantique d'un champ existant sans changer d'identifiant ni prévenir les clients.
- Maintenir indéfiniment cinq versions parallèles sans date de fin de support.
- Supprimer un endpoint avant d'avoir vérifié que son trafic réel est tombé à zéro.

> **Preuve attendue :** rapport automatique de diff OpenAPI en CI, plan de migration documenté et tests de non-régression sur les clients actifs.""",
    ),
    (
        "05",
        "health",
        "Endpoints techniques maîtrisés",
        "Run",
        "Rendre le service observable par la plateforme sans exposer son architecture interne.",
        ["observability", "java-spring", "security"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Un orchestrateur (Kubernetes, load balancer) a besoin de signaux fiables pour savoir s'il doit démarrer, router du trafic ou redémarrer un conteneur. Exposer des endpoints mal calibrés provoque des cascades de redémarrages ou des fuites d'information.

## En pratique
- Séparer `liveness` (processus bloqué/deadlock), `readiness` (prêt à servir du trafic) et `startup` (phase d'initialisation lente).
- Ne pas lier aveuglément `liveness` à la disponibilité d'une base ou d'une API tierce sous peine de restart loop généralisé.
- Protéger les endpoints d'administration (`/actuator`, `/metrics`, `/info`, `/env`) sur un port de gestion ou réseau privé.
- Maintenir des métriques Prometheus avec une cardinalité bornée (jamais d'ID utilisateur ou de trace en label).

## Anti-patterns à éviter
- Exposer `/actuator/env` ou `/heapdump` publiquement sur Internet.
- Renvoyer `200 OK` sur `/health/ready` alors que les pools de connexions ou migrations ne sont pas prêts.
- Multiplier les labels dynamiques jusqu'à saturer la mémoire du collecteur de métriques.

> **Preuve attendue :** test d'accès anonyme bloqué sur les endpoints internes et validation des trois probes en environnement cible.""",
    ),
    (
        "06",
        "flags",
        "Feature flags gouvernés",
        "Delivery",
        "Dissocier le déploiement technique de l'activation fonctionnelle.",
        ["cicd", "testing", "system-design"],
        [],
        """## Pourquoi cette règle
Pouvoir déployer du code dormant en production puis l'activer progressivement (ou le couper en secondes sans redéploiement) réduit drastiquement le risque des livraisons importantes.

## En pratique
- Typage strict des flags avec un propriétaire identifié, une valeur par défaut sûre (fail-safe), une finalité et une date de retrait prévue.
- Abstraire le fournisseur derrière une interface (ex. standard OpenFeature) pour éviter de coupler le domaine à un SDK tiers.
- Tester en CI les deux branches (`on` et `off`) ainsi que la défaillance du service de flags.
- Supprimer les flags temporaires une fois la fonctionnalité stabilisée afin d'éviter la dette combinatoire.

## Anti-patterns à éviter
- Utiliser un feature flag côté client comme unique mécanisme d'autorisation ou de paywall.
- Conserver des dizaines de flags morts vieux de plusieurs années dans des conditions imbriquées.
- Modifier un flag critique en production sans journal d'audit ni contrôle d'accès.

> **Preuve attendue :** matrice de tests `on/off` exécutée en CI, valeur de repli documentée et tâche planifiée de nettoyage du flag.""",
    ),
    (
        "07",
        "database",
        "Migrations de base versionnées",
        "Data",
        "Faire évoluer le schéma de données de manière déterministe, réversible et sans coupure.",
        ["data", "java-spring", "cicd"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Une migration SQL mal préparée peut verrouiller une table critique pendant de longues minutes, corrompre des données ou bloquer un rollback applicatif.

## En pratique
- Versionner toutes les migrations dans Git via Flyway ou Liquibase ; ne **jamais** modifier une migration déjà appliquée en environnement partagé.
- Appliquer le schéma en trois temps (**Expand → Migrate → Contract**) pour toute modification incompatible (renommage, type, contrainte `NOT NULL`).
- Évaluer locks, indexation (`CONCURRENTLY`), volumétrie et durée sur une base représentative avant la mise en production.
- Prévoir une stratégie de correction en avant (roll-forward) lorsqu'un retour arrière destructeur risquerait de perdre des écritures récentes.

## Anti-patterns à éviter
- Laisser l'ORM (`ddl-auto: update`) modifier automatiquement le schéma en production.
- Lancer des migrations lourdes simultanément depuis plusieurs réplicas au démarrage de l'application.
- Supprimer une colonne ou table avant d'avoir retiré toutes les lectures dans l'ancienne version déployée.

> **Preuve attendue :** migration testée depuis la version N-1 sur jeu volumétrique représentatif et procédure de restauration vérifiée.""",
    ),
    (
        "08",
        "logs",
        "Logs structurés et utiles",
        "Run",
        "Produire des journaux exploitables par machine et corrélables de bout en bout.",
        ["observability", "security", "java-spring"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
En incident, des logs texte non structurés, bavards ou dépourvus de contexte ralentissent le diagnostic de plusieurs dizaines de minutes, tandis que des données sensibles journalisées créent une faille de confidentialité.

## En pratique
- Émettre des logs JSON en production contenant a minima : horodatage UTC ISO-8601, niveau, nom du service, environnement, événement/message, et `trace_id`/`span_id`.
- Propager le contexte via W3C Trace Context (`traceparent`) entre appels HTTP et messages asynchrones.
- Journaliser l'erreur une seule fois à la frontière où elle est traitée (éviter l'effet cascade `log & rethrow`).
- Masquer ou exclure systématiquement tokens, mots de passe, en-têtes `Authorization`, numéros de carte et données personnelles non nécessaires.

## Anti-patterns à éviter
- Imprimer des `System.out.println` ou des payloads complets au niveau `INFO` en production.
- Logger une stack trace pour une erreur fonctionnelle attendue (ex. 404 ou validation métier).
- Laisser la rétention et le volume de logs sans plafond de coût ni contrôle d'accès.

> **Preuve attendue :** démonstration de suivi d'un parcours multi-services par `trace_id` sans aucune donnée sensible exposée.""",
    ),
    (
        "09",
        "java",
        "Backend Java maîtrisé",
        "Code",
        "Protéger la logique métier contre le couplage au framework, au transport et à la base.",
        ["java-spring", "clean-architecture", "clean-code"],
        ["java-spring-kafka-dev-kit", "java-springboot-pom-parent"],
        """## Pourquoi cette règle
Lorsque les règles métier sont disséminées dans les contrôleurs REST, les entités JPA et les annotations Spring, chaque test devient lent, chaque évolution risquée et chaque migration technique douloureuse.

## En pratique
- Garder des contrôleurs minces : validation syntaxique, mapping DTO, délégation au cas d'usage, traduction HTTP.
- Injecter toutes les dépendances par **constructeur** et garantir l'absence d'état mutable dans les beans singleton.
- Placer `@Transactional` sur les frontières de cas d'usage courtes ; ne jamais inclure d'appels HTTP distants dans une transaction SQL ouverte.
- Utiliser MapStruct pour les gros mappings répétitifs, ou des fabriques explicites lorsque le mapping manuel est plus clair.
- Encadrer chaque client externe avec des timeouts explicites, une gestion d'erreur typée et des tests WireMock/contrat.

## Anti-patterns à éviter
- Appeler une méthode `@Transactional` interne via `this.methode()` (contournement du proxy AOP Spring).
- Charger des graphes d'entités complets en lazy loading hors session ou provoquer des requêtes SQL en N+1.
- Exposer directement les entités `@Entity` comme payloads de réponse REST.

> **Preuve attendue :** tests unitaires du domaine exécutés sans contexte Spring (< 1 s) et tests d'intégration réels sur les adaptateurs.""",
    ),
    (
        "10",
        "angular",
        "Frontend Angular maintenable",
        "Code",
        "Concevoir une interface rapide, accessible, modulaire et sécurisée par le serveur.",
        ["frontend", "api-design", "digital-quality"],
        ["learning-arena"],
        """## Pourquoi cette règle
Un frontend moderne concentre la complexité asynchrone, la perception de performance et l'accessibilité. Sans discipline architecturale, la taille des bundles explose et la gestion d'état devient imprévisible.

## En pratique
- Structurer l'application par domaine fonctionnel (`features/`) avec composants ciblés, typage TypeScript strict (`strict: true`) et détection de changement optimisée (`OnPush` / Signals).
- Charger les routes en lazy loading, fixer des budgets de bundle en CI, optimiser images et polices (`font-display`).
- Gérer explicitement les quatre états de toute vue : chargement, vide, erreur actionnable et succès ; prévenir les doubles soumissions.
- Assurer la navigation clavier complète, l'ordre du focus, les labels ARIA/HTML natifs et le contraste suffisant.

## Anti-patterns à éviter
- Stocker des secrets ou s'appuyer sur des vérifications côté client pour protéger des données sensibles.
- Introduire un store global complexe pour un état purement local à un composant.
- Oublier de nettoyer les abonnements RxJS (`takeUntilDestroyed`) ou d'annuler les requêtes obsolètes (`switchMap`).

> **Preuve attendue :** build production respectant les budgets de taille, tests de composants/parcours et contrôle clavier/a11y validé.""",
    ),
    (
        "11",
        "graphql",
        "BFF et GraphQL responsables",
        "API",
        "Composer les données pour l'expérience client sans dupliquer les invariants métier.",
        ["graphql-bff", "api-design", "security"],
        [],
        """## Pourquoi cette règle
Un BFF ou une passerelle GraphQL simplifie le frontend en agrégeant plusieurs services, mais expose rapidement à des attaques par requêtes profondes, des effondrements N+1 ou une fuite de logique métier.

## En pratique
- Garder les règles métier et invariants dans les services propriétaires ; limiter le BFF à l'orchestration, la projection et l'adaptation par canal.
- Protéger GraphQL par limitation de profondeur (`maxDepth`), de complexité/coût, de taille de requête et désactivation de l'introspection en production si non publique.
- Résoudre systématiquement le problème N+1 via DataLoader (batching et cache par requête).
- Contrôler les autorisations au niveau des objets et des champs sensibles, et tester les réponses mixtes (`data` + `errors`).

## Anti-patterns à éviter
- Déployer une fédération multi-sous-graphes pour un simple besoin d'agrégation de deux endpoints REST.
- Recoder des calculs tarifaires ou validations critiques à la fois dans le BFF et dans le backend.
- Casser des clients en supprimant un champ au lieu de passer par `@deprecated` et mesure d'usage.

> **Preuve attendue :** tests d'autorisation par champ, contrôle de coût/profondeur activé et diff de schéma sans rupture en CI.""",
    ),
    (
        "12",
        "simplicity",
        "Simplicité et cohésion",
        "Code",
        "La meilleure abstraction est celle qui clarifie un besoin réel et reste facile à supprimer.",
        ["clean-code", "patterns", "clean-architecture"],
        ["tech-debt-agent-kit"],
        """## Pourquoi cette règle
La complexité accidentelle est l'ennemi principal de la vélocité à moyen terme. Des couches d'interfaces vides et des abstractions spéculatives ralentissent chaque lecture et compliquent le débogage.

## En pratique
- Appliquer KISS, YAGNI et SOLID avec discernement : n'abstraire qu'à partir d'une variation réelle (règle de trois).
- Regrouper ce qui change pour la même raison et séparer ce qui évolue indépendamment (cohésion forte, couplage faible).
- Unifier les connaissances métier dupliquées, sans fusionner deux morceaux de code qui se ressemblent seulement par hasard.
- Préférer la composition explicite à l'héritage profond.

## Anti-patterns à éviter
- Créer systématiquement `Interface` + `Impl` pour une classe unique qui n'aura jamais deux implémentations.
- Extraire dix micro-fonctions privées de deux lignes qui obligent à sauter dans tout le fichier pour comprendre un flux linéaire.
- Introduire un bus d'événements ou un microservice pour découpler deux modules qui auraient simplement dû être deux packages propres.

> **Preuve attendue :** revue de code confirmant que le changement reste localisé, lisible en une passe et sans indirection inutile.""",
    ),
    (
        "13",
        "testing",
        "Tests orientés risques",
        "Qualité",
        "Prouver les comportements métier et la tenue aux pannes plutôt que gonfler un pourcentage.",
        ["testing", "nfr", "algorithms-structures"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Une suite de tests lente, fragile ou ultra-mockée finit ignorée par l'équipe et laisse passer les régressions réelles aux frontières (SQL, sérialisation, concurrence, permissions).

## En pratique
- Aligner l'effort de test sur la criticité métier et technique (Testing Trophy : socle unitaire rapide + cœur en tests d'intégration réels sur Testcontainers + tests de contrat + quelques E2E critiques).
- Tester le comportement observable (Given / When / Then) sur les cas nominaux, bornes, refus métier, concurrence et pannes réseau.
- Utiliser des jeux de données déterministes et isolés ; corriger ou supprimer immédiatement tout test instable (flaky).
- Mesurer la pertinence des assertions sur les modules critiques via mutation testing (ex. PIT).

## Anti-patterns à éviter
- Mocker des classes internes ou les requêtes SQL de sorte que le test passe alors que le SQL est cassé.
- Dépendre d'horloges système non contrôlées (`Instant.now()`) ou d'un ordre d'exécution implicite entre tests.
- Accumuler des centaines de tests E2E lents pour valider des règles arithmétiques unitaires.

> **Preuve attendue :** matrice de stratégie de test liée aux risques du produit, zéro test flaky et rapports reproductibles en CI.""",
    ),
    (
        "14",
        "resilience",
        "Résilience explicite",
        "Architecture",
        "Concevoir en partant du principe que le réseau, le disque et les dépendances échoueront.",
        ["system-design", "networking-web", "observability"],
        [],
        """## Pourquoi cette règle
Un appel réseau sans timeout ou une tempête de retries non bornée transforme un ralentissement mineur d'un service secondaire en panne totale en cascade sur toute la plateforme.

## En pratique
- Fixer un budget de temps (connect + read timeout) sur **chaque** appel sortant, inférieur au SLA de l'appelant.
- Ne réessayer que les erreurs transitoires sur des opérations sûres ou idempotentes, avec backoff exponentiel, jitter et nombre maximal de tentatives.
- Isoler les pools de ressources (Bulkhead) et couper temporairement les appels vers une dépendance en panne (Circuit Breaker).
- Définir un comportement dégradé métier acceptable (fallback cohérent, file d'attente, réponse partielle explicite).

## Anti-patterns à éviter
- Laisser les timeouts infinis ou par défaut de 60+ secondes d'un client HTTP.
- Multiplier les retries à chaque couche (client → gateway → service A → service B = 3³ = 27× la charge).
- Masquer silencieusement une erreur d'écriture en renvoyant `200 OK` sans persister l'opération.

> **Preuve attendue :** configuration explicite des timeouts/retries auditée et tests de panne de dépendance (timeout, 503, perte réseau) validés.""",
    ),
    (
        "15",
        "delivery",
        "Build once, promote many",
        "Delivery",
        "Construire un artefact unique et immuable puis le promouvoir à l'identique entre environnements.",
        ["cicd", "conventions", "security"],
        ["java-springboot-pom-parent", "engineering-atlas"],
        """## Pourquoi cette règle
Recompiler le code pour la qualification puis pour la production introduit des dérives subtiles (dépendances non verrouillées, variables de build différentes) : ce qui est testé n'est plus exactement ce qui est déployé.

## En pratique
- Produire un artefact identifié par commit et digest immuable (`sha256`), accompagné de sa provenance et de sa SBOM.
- Externaliser 100 % de la configuration par environnement (variables, secrets injectés au runtime).
- Protéger la branche `main`, appliquer des permissions CI minimales (least privilege OIDC) et épingler les actions tierces sur des SHA complets vérifiés.
- Déployer progressivement (rolling, blue/green ou canary) avec smoke tests et plan de retour arrière compatible avec la base.

## Anti-patterns à éviter
- Lancer `npm install` ou `mvn package` sans lockfile/BOM strict à chaque étape de déploiement.
- Exposer les secrets de production aux pipelines déclenchés par des Pull Requests de forks non fiables.
- Déployer en production un artefact différent de celui validé en recette.

> **Preuve attendue :** traçabilité complète du commit au digest déployé en production et exercice de rollback documenté.""",
    ),
    (
        "16",
        "nfr",
        "Exigences non fonctionnelles mesurables",
        "Qualité",
        "Une exigence de performance, disponibilité ou sécurité n'existe que si elle est mesurable.",
        ["nfr", "testing", "observability"],
        [],
        """## Pourquoi cette règle
Des formulations vagues comme « le site doit être rapide et toujours disponible » sont impossibles à concevoir, dimensionner ou réceptionner objectivement.

## En pratique
- Spécifier chaque NFR dès le cadrage : périmètre, unité, scénario de charge, fenêtre d'observation, cible, limite acceptable et preuve de mesure.
- Exprimer les latences en percentiles (**p95 / p99**) plutôt qu'en moyenne seule.
- Distinguer SLI (indicateur mesuré), SLO (objectif interne) et SLA (engagement contractuel) avec un Error Budget explicite.
- Valider les objectifs conjointement avec le produit et les équipes d'exploitation.

## Anti-patterns à éviter
- Choisir un objectif « 99,999 % » irréaliste sans en budgéter le coût multi-région ni l'astreinte associée.
- Mesurer la performance uniquement sur un poste de développeur avec 10 lignes en base de données.
- Confondre erreurs techniques (5xx) et refus fonctionnels légitimes (4xx) dans le calcul du SLI de succès.

> **Preuve attendue :** catalogue NFR complété, tableaux de bord SLI/SLO actifs et rapport de test de charge représentatif.""",
    ),
    (
        "17",
        "decisions",
        "Décisions techniques traçables",
        "Leadership",
        "Documenter le contexte et les compromis d'une décision plutôt que sa seule conclusion.",
        ["project-framing", "leadership", "clean-architecture"],
        ["engineering-atlas"],
        """## Pourquoi cette règle
Six mois après un choix structurant, personne ne se souvient des contraintes de l'époque. Sans trace écrite, les équipes réouvrent les mêmes débats ou cassent des invariants critiques par méconnaissance.

## En pratique
- Rédiger un **ADR** (Architecture Decision Record) court dans le dépôt pour tout choix coûteux ou difficilement réversible : contexte, options écartées, décision, conséquences et critères de réévaluation.
- Utiliser un IDR plus léger pour les conventions ou choix d'implémentation locaux.
- Appuyer les conceptions complexes avec des diagrammes C4 et des diagrammes de séquence lisibles.
- Conserver les anciens ADR avec le statut `Superseded by ADR-XXX` sans réécrire l'histoire.

## Anti-patterns à éviter
- Rédiger un dossier Word de 80 pages jamais relu ni mis à jour après le premier sprint.
- Trancher des choix structurants uniquement à l'oral ou dans un fil de discussion éphémère.
- Présenter une décision sans mentionner les alternatives étudiées ni ses inconvénients assumés.

> **Preuve attendue :** ADR versionné dans Git, relu par les pairs concernés et compréhensible par un nouvel arrivant.""",
    ),
    (
        "18",
        "dependencies",
        "Dépendances et supply chain",
        "Sécurité",
        "Chaque bibliothèque ajoutée est un engagement de maintenance et une surface d'attaque.",
        ["security", "cicd", "code-review"],
        ["java-springboot-pom-parent"],
        """## Pourquoi cette règle
Une dépendance transitive compromise ou abandonnée peut introduire une faille critique ou bloquer la montée de version de tout le runtime (Java, Node, Angular).

## En pratique
- Avant d'ajouter une bibliothèque : vérifier utilité réelle, activité des mainteneurs, licence compatible, nombre de transitives et coût de remplacement.
- Verrouiller les versions (lockfiles, Maven BOM / `enforcer`) et générer une SBOM à chaque build.
- Automatiser la veille et les PR de mise à jour (Dependabot, Renovate), validées par la suite de tests.
- Prioriser les CVE selon l'exposition réelle et l'exploitabilité (EPSS/KEV), pas seulement un score CVSS théorique.

## Anti-patterns à éviter
- Importer un framework entier pour une fonction utilitaire de dix lignes.
- Laisser la dette de dépendances s'accumuler sur trois versions majeures jusqu'à rendre la migration impossible.
- Exécuter automatiquement des scripts `postinstall` non audités en CI avec accès aux secrets.

> **Preuve attendue :** inventaire SBOM généré, lockfile à jour et processus régulier de mise à jour testé.""",
    ),
    (
        "19",
        "privacy",
        "Données et confidentialité",
        "Data",
        "Minimiser la collecte, cloisonner les accès et protéger le cycle de vie de chaque donnée.",
        ["data", "security", "digital-quality"],
        [],
        """## Pourquoi cette règle
Accumuler des données personnelles sans finalité ni durée de purge multiplie les risques juridiques, l'impact d'une fuite et les coûts de stockage et sauvegarde.

## En pratique
- Classifier les données dès la conception (publique, interne, confidentielle, personnelle/sensible).
- Minimiser les champs collectés, définir durée de rétention et mécanisme de suppression ou d'anonymisation irréversible.
- Contrôler strictement les exports et ne **jamais** copier des données de production non anonymisées vers des environnements de test ou postes locaux.
- Vérifier que l'effacement et la restauration restent cohérents avec la politique de sauvegarde.

## Anti-patterns à éviter
- Conserver indéfiniment « au cas où » des logs ou tables contenant emails, IP ou identifiants civils.
- Déboguer un bug avec un dump brut de production sur un ordinateur portable.
- Oublier de propager la suppression d'un compte vers les index de recherche, caches ou topics d'événements.

> **Preuve attendue :** registre/cartographie des données documenté, durées de rétention automatisées et jeux de test synthétiques.""",
    ),
    (
        "20",
        "accessibility",
        "Accessibilité et sobriété",
        "Qualité",
        "Construire des interfaces utilisables par tous et sobres en bande passante comme en calcul.",
        ["frontend", "digital-quality", "nfr"],
        ["engineering-atlas"],
        """## Pourquoi cette règle
L'accessibilité garantit l'accès au produit pour les personnes en situation de handicap tout en améliorant l'ergonomie globale ; la sobriété réduit l'empreinte énergétique et rend le service fluide sur réseaux contraints.

## En pratique
- Utiliser la sémantique HTML native avant ARIA, garantir contrastes WCAG AA, focus visible, navigation 100 % clavier et messages d'erreur liés aux champs.
- Combiner vérifications automatiques (axe, Lighthouse) et tests manuels clavier + lecteur d'écran.
- Respecter un budget de ressources : images dimensionnées et compressées, chargement différé, suppression des scripts tiers superflus.
- Éviter le polling agressif ou les animations coûteuses qui drainent batterie et CPU.

## Anti-patterns à éviter
- Construire des boutons cliquables avec des `<div>` sans rôle, ni focus, ni support clavier.
- Considérer un score Lighthouse à 100 comme une preuve suffisante d'accessibilité réelle.
- Charger plusieurs mégaoctets de polices et trackers marketing avant le contenu utile.

> **Preuve attendue :** parcours critiques testés au clavier et lecteur d'écran, audit sans erreur bloquante et budget de poids respecté.""",
    ),
    (
        "21",
        "ownership",
        "Ownership et exploitation",
        "Leadership",
        "You build it, you run it : l'équipe assume le produit de l'idée jusqu'à la production.",
        ["observability", "leadership", "project-framing"],
        [],
        """## Pourquoi cette règle
Quand l'équipe qui écrit le code ne subit pas les incidents qu'il provoque, fiabilité, observabilité et qualité des déploiements se dégradent mécaniquement.

## En pratique
- Identifier clairement propriétaires, canaux de support, SLO, dashboards, alertes actionnables et runbooks avant toute ouverture en production.
- Alerter sur les symptômes affectant l'utilisateur (taux d'erreur, latence SLO, burn rate) plutôt que sur des pics CPU éphémères sans impact.
- Conduire des post-mortems factuels **sans blâme**, centrés sur les défaillances systémiques et suivis d'actions datées.
- Réserver une capacité récurrente pour traiter la fiabilité et l'outillage d'exploitation.

## Anti-patterns à éviter
- Lancer un service en production sans runbook de diagnostic ni procédure de rollback testée.
- Générer des dizaines d'alertes ignorées chaque nuit (alert fatigue).
- Chercher un coupable humain lors d'un incident au lieu de corriger le filet de sécurité absent.

> **Preuve attendue :** runbook à jour, alertes reliées aux SLO et revue de mise en service (Production Readiness) validée.""",
    ),
    (
        "22",
        "ai",
        "IA et agents sous contrôle",
        "Leadership",
        "L'IA accélère la production et l'exploration ; l'ingénieur reste responsable des preuves.",
        ["agentic", "code-review", "security"],
        ["tech-debt-agent-kit", "mcp-server"],
        """## Pourquoi cette règle
Les assistants et agents autonomes augmentent la vitesse d'écriture mais peuvent introduire des hallucinations subtiles, des failles de sécurité, des dépendances inventées ou du code sur-complexe.

## En pratique
- Encadrer les agents via des instructions versionnées dans le dépôt (conventions, périmètre, commandes de validation, règles de sécurité).
- Appliquer le moindre privilège : jamais d'accès non contrôlé aux secrets, à la production ou aux actions irréversibles.
- Traiter tout contenu externe lu par un agent (issues, web, fichiers tiers) comme potentiellement non fiable (risque de prompt injection).
- Exiger des preuves concrètes pour chaque modification : diff lisible, tests réellement exécutés, références vérifiées et revue humaine finale.

## Anti-patterns à éviter
- Fusionner une PR générée par IA sans comprendre chaque ligne ni vérifier les cas limites.
- Coller des secrets, clés API ou données clients dans un prompt non approuvé.
- Mesurer la performance d'un agent au nombre de lignes générées plutôt qu'au temps gagné net (reprises incluses).

> **Preuve attendue :** instructions versionnées, tests exécutés sur le diff produit et validation humaine explicite avant fusion.""",
    ),
]

# (slug, category, title, summary, diagram, related_rules, related_guides, related_repos, body)
GUIDES = [
    (
        "algorithms-structures",
        "Fundamentals",
        "Algorithmique & structures de données",
        "Choisir la bonne structure et maîtriser coûts mémoire, temps et complexité.",
        "algorithms-structures",
        ["12", "13"],
        ["system-design", "data", "java-spring"],
        [],
        """## Penser en ordres de grandeur (Big-O)
Avant d'optimiser une ligne de code, vérifier la complexité asymptotique sur la volumétrie cible. Passer de `O(n²)` à `O(n log n)` ou `O(n)` apporte des gains impossibles à obtenir par micro-optimisation matérielle.

| Complexité | Nom | `n = 10 000` | Usage typique |
|---|---|---|---|
| `O(1)` | Constante | 1 op | Accès tableau, HashMap (moyenne), Set |
| `O(log n)` | Logarithmique | ~14 ops | Recherche binaire, index B-Tree |
| `O(n)` | Linéaire | 10 000 ops | Parcours simple, deux pointeurs, fenêtre glissante |
| `O(n log n)` | Quasi-linéaire | ~133 000 ops | Tri général (Timsort/Quicksort), fusion |
| `O(n²)` | Quadratique | 10⁸ ops | Boucles imbriquées — **danger au-delà de quelques milliers d'éléments** |

> **Piège courant :** une opération `list.contains(x)` à l'intérieur d'une boucle sur une autre liste crée une complexité cachée en `O(n × m)`. Pré-indexer dans un `Set` ramène l'ensemble à `O(n + m)`.

## Choisir la bonne structure de données
| Structure | Forces | Coût / Limite | Quand l'utiliser |
|---|---|---|---|
| Tableau / `ArrayList` | Cache-friendly, accès index `O(1)` | Insertion milieu `O(n)` | Parcours séquentiels, lots en mémoire |
| `HashMap` / `HashSet` | Recherche/ajout `O(1)` amorti | Pas d'ordre, surcharge mémoire | Déduplication, jointures en mémoire, comptages |
| `TreeMap` / B-Tree | Clés triées, requêtes par intervalle `O(log n)` | `O(log n)` par accès | Index SQL, classements, plages temporelles |
| Tas (`PriorityQueue`) | Minimum/maximum en `O(1)`, insertion `O(log n)` | Pas de recherche arbitraire | Top-K, planification, files prioritaires |
| File (`ArrayDeque`) | FIFO/LIFO `O(1)` | Taille à borner en prod | BFS, buffers bornés, files de tâches |
| Graphe (liste d'adjacence) | Relations N-N, plus courts chemins | Parcours cycles à protéger | Dépendances, routing, permissions hiérarchiques |

## Techniques algorithmiques à fort effet de levier
- **Indexation préalable (Hashing)** : remplacer des recherches répétées par un dictionnaire de correspondance.
- **Deux pointeurs & fenêtre glissante** : traiter sous-tableaux, déduplications triées ou rate limiting en `O(n)` et `O(1)` mémoire.
- **Tris & recherche binaire** : dès qu'une collection est triée ou monotone, la dichotomie répond en quelques comparaisons (y compris sur une plage de réponses).
- **BFS / DFS** : BFS pour le plus court chemin non pondéré ou parcours par niveaux ; DFS (itératif si profondeur inconnue) pour détection de cycles et tri topologique.
- **Programmation dynamique / mémoïsation** : éviter de recalculer des sous-problèmes chevauchants en stockant les états déjà résolus.

## Exemple : dédupliquer et joindre en O(n + m)
```java
// Évite O(n * m) via list.stream().anyMatch(...)
Set<CustomerId> activeIds = activeCustomers.stream()
    .map(Customer::id)
    .collect(Collectors.toSet());

List<Order> eligibleOrders = orders.stream()
    .filter(order -> activeIds.contains(order.customerId()))
    .toList();
```

## Mémoire, localité cache et pagination
La complexité théorique ne dit pas tout : un `ArrayList` contigu profite du préchargement L1/L2 du processeur, là où une `LinkedList` disperse les pointeurs en mémoire et déclenche des cache misses coûteux. Côté données volumineuses, privilégier le streaming et la pagination par curseur (keyset) plutôt que de charger des collections non bornées en RAM.

> **À retenir :** borner systématiquement la taille des structures en mémoire (caches LRU, files, requêtes) et mesurer sur des jeux de taille réaliste avant d'optimiser davantage.""",
    ),
    (
        "networking-web",
        "Fundamentals",
        "Réseau, DNS, TLS & HTTP moderne",
        "Comprendre chaque millisecondes du parcours d'une requête entre client et serveur.",
        "networking-web",
        ["02", "03", "14"],
        ["system-design", "api-design", "security"],
        [],
        """## Le voyage d'une requête HTTPS
Chaque requête web traverse plusieurs couches. En connaître le coût explique immédiatement pourquoi le keep-alive, la proximité géographique et la mise en cache comptent autant que le temps SQL.

1. **DNS** : résolution hiérarchique avec cache selon le `TTL`. Un DNS lent ajoute de la latence sur toute nouvelle connexion.
2. **TCP (3-way handshake)** : échange `SYN → SYN-ACK → ACK` (1 RTT). Les connexions persistantes (`Keep-Alive`) évitent de payer ce coût à chaque requête.
3. **TLS 1.3** : négociation chiffrée réduite à 1 RTT (voire 0-RTT en reprise), validation de la chaîne de certificats et choix des algorithmes AEAD modernes.
4. **HTTP** : transmission de la requête, négociation de contenu, compression (`br` / `gzip`) et politiques de cache.

## HTTP/1.1 vs HTTP/2 vs HTTP/3 (QUIC)
| Protocole | Transport | Multiplexage | Atout clé | Limite |
|---|---|---|---|---|
| HTTP/1.1 | TCP | Non (files séquentielles) | Simple, universel | Head-of-line blocking HTTP, 6 connexions/domaine |
| HTTP/2 | TCP | Oui (streams sur 1 connexion) | Compression HPACK, parallélisme | HOL blocking au niveau paquet TCP si perte réseau |
| HTTP/3 | QUIC (UDP) | Streams indépendants | Reprise rapide (mobile), 0-RTT | Pare-feux UDP parfois restrictifs en entreprise |

## Maîtriser le cache HTTP
Un cache bien configuré divise la charge serveur et améliore radicalement le LCP.
```http
Cache-Control: public, max-age=31536000, immutable
```
- **Assets versionnés par hash** (`app.8f1c2.js`) : `max-age=31536000, immutable` pour éviter toute revalidation.
- **Réponses API dynamiques publiques** : `max-age=60, stale-while-revalidate=300` ou validation conditionnelle via `ETag` / `If-None-Match` (`304 Not Modified`).
- **Données privées ou sensibles** : `Cache-Control: no-store` pour interdire tout stockage intermédiaire (CDN/proxy).

## DNS, Load Balancing, Reverse Proxy et CORS
- **L4 vs L7 Load Balancer** : le L4 route rapidement par IP/port TCP ; le L7 inspecte HTTP (chemin, en-têtes, terminaison TLS, routage canary, rate limiting).
- **Reverse proxy (Nginx, Envoy)** : protège les serveurs applicatifs des clients lents (slowloris), gère TLS, compression et en-têtes `Forwarded` / `X-Forwarded-For`.
- **CORS** : mécanisme de sécurité **navigateur** (Same-Origin Policy). Ne jamais configurer `Access-Control-Allow-Origin: *` avec `Access-Control-Allow-Credentials: true`, et garder des règles explicites par environnement.

> **Piège courant :** oublier de borner les pools de connexions keep-alive ou laisser le backend bloqué en attente infinie sur un client mobile coupé (d'où l'importance des timeouts de lecture et d'écriture côté reverse proxy).""",
    ),
    (
        "concurrency",
        "Fundamentals",
        "Concurrence, parallélisme & async",
        "Éviter race conditions, deadlocks et saturation de threads sous charge.",
        "concurrency",
        ["09", "14"],
        ["system-design", "java-spring", "data"],
        ["java-spring-kafka-dev-kit"],
        """## Concurrence n'est pas parallélisme
- **Concurrence** : structurer plusieurs tâches qui progressent de façon entrelacée (y compris sur 1 cœur CPU, ex. Event Loop).
- **Parallélisme** : exécuter physiquement plusieurs calculs au même instant sur plusieurs cœurs CPU.

Un service web I/O-bound passe la majorité de son temps à attendre la base de données ou une API distante : le choix du modèle d'exécution conditionne directement le débit maximal avant saturation.

## Comparatif des modèles d'exécution
| Modèle | Idéal pour | Risque principal | Garde-fou indispensable |
|---|---|---|---|
| **Thread-per-request** (OS) | Simplicité, workloads CPU modérés | Coût mémoire (~1 Mo/thread) et context switching | Pool HTTP borné + timeouts courts |
| **Event Loop** (Node, WebFlux) | Très forte concurrence I/O, streaming | Un calcul CPU ou appel bloquant fige tout le loop | Déporter le CPU vers un worker pool |
| **Virtual Threads** (Java 21+) | Code impératif lisible à très haute concurrence I/O | Pinning sur anciens blocs `synchronized` + I/O, saturation DB | Limiter l'accès aux ressources aval par `Semaphore` |

## Dangers classiques et comment les prévenir
- **Race condition** : deux fils lisent puis écrivent une même donnée sans synchronisation atomique → préférer l'immutabilité, les opérations atomiques (`AtomicLong`, `UPDATE ... WHERE version = ?`), ou des files dédiées.
- **Deadlock** : A détient verrou 1 et attend verrou 2 ; B détient verrou 2 et attend verrou 1 → toujours acquérir les verrous dans un **ordre canonique**, avec timeout (`tryLock`).
- **Thread pool starvation** : réutiliser le même pool pour l'appelant et l'appelé imbriqué → séparer les pools par criticité/dépendance (pattern Bulkhead).
- **Contention cachée** : augmenter le nombre de threads applicatifs de 200 à 2 000 alors que le pool PostgreSQL n'a que 20 connexions ne fait qu'empiler les files d'attente.

## Backpressure et gestion des tâches asynchrones
Tout producteur plus rapide que son consommateur finit par provoquer un `OutOfMemoryError` si la file intermédiaire est infinie.
```java
// Exemple conceptuel : exécuteur borné avec politique de rejet explicite
ExecutorService workers = new ThreadPoolExecutor(
    4, 8, 60L, TimeUnit.SECONDS,
    new ArrayBlockingQueue<>(200),
    new ThreadPoolExecutor.AbortPolicy()
);
```
- **Files bornées** : préférer un rejet rapide (`429 Too Many Requests` / `503`) à une file mémoire illimitée qui s'effondre pour tous les clients.
- **Propagations** : transférer explicitement contexte de trace (`MDC` / OpenTelemetry) et annulation (`Context` / `CancellationToken` / Structured Concurrency) aux sous-tâches.

> **À retenir :** la concurrence sûre commence par éliminer l'état partagé mutable ; là où il reste indispensable, protéger la frontière par un invariant atomique et borner chaque file d'attente.""",
    ),
    (
        "system-design",
        "Fundamentals",
        "System Design & systèmes distribués",
        "Dimensionner, mettre à l'échelle et fiabiliser une architecture distribuée.",
        "system-design",
        ["04", "14", "16"],
        ["algorithms-structures", "networking-web", "data", "nfr"],
        ["java-spring-kafka-dev-kit"],
        """## Ordres de grandeur à connaître (Back-of-the-envelope)
Estimer rapidement les ordres de grandeur évite de concevoir une usine à gaz pour 10 req/s ou un monolithe sous-dimensionné pour 50 000 req/s.

| Opération | Ordre de latence typique |
|---|---|
| Accès RAM | ~100 ns |
| Lecture cache Redis (même AZ) | ~0,5 – 2 ms |
| Requête SQL simple indexée | ~2 – 15 ms |
| Appel HTTP inter-services (même région) | ~5 – 30 ms |
| Aller-retour réseau intercontinental | ~80 – 180 ms |

*Règle rapide :* 1 million de requêtes/jour ≈ 12 req/s en moyenne (souvent 50 à 100 req/s en pic).

## Démarche structurée de conception
1. **Clarifier le besoin** : cas d'usage critiques, ratio lecture/écriture, fraîcheur acceptable, DAU/pic RPS, contraintes réglementaires.
2. **Définir l'API et le modèle de données** : choix SQL vs NoSQL selon les invariants ACID vs partitionnement horizontal.
3. **Architecture de base puis goulets d'étranglement** : commencer simple (service stateless + base relationnelle) puis introduire cache, réplicas de lecture, queues ou sharding uniquement là où la mesure l'exige.

## Briques fondamentales de scalabilité
- **Stateless compute** : aucune session collée en RAM locale ; permet l'auto-scaling horizontal et le remplacement instantané des instances.
- **Caching multi-niveaux** : CDN en bordure, cache applicatif court, Redis en `cache-aside`. Gérer explicitement TTL, invalidation et *cache stampede* (verrou/jitter à l'expiration).
- **Lecture / Écriture séparées** : réplicas de lecture pour absorber le trafic analytique ou de consultation en tolérant un léger *replication lag*.
- **Asynchronisme & découplage** : absorber les pics de charge par queue/broker (Kafka, RabbitMQ, SQS) avec consommateurs idempotents et Dead Letter Queue (DLQ).
- **Rate Limiting** : Token Bucket ou Sliding Window au niveau Gateway pour protéger contre abus et clients défaillants.

## Théorème CAP, PACELC et compromis de cohérence
En cas de partition réseau (**P** — inévitable en système distribué), il faut arbitrer entre **Cohérence forte (CP)** (refuser ou attendre la majorité) et **Disponibilité (AP)** (servir une donnée potentiellement légèrement périmée). En fonctionnement normal sans partition (**E**), PACELC rappelle le compromis permanent entre **Latence (L)** et **Cohérence (C)**.

| Besoin métier | Choix adapté | Justification |
|---|---|---|
| Solde bancaire, stock critique | CP + transactions ACID | Un double débit ou état incohérent est inacceptable |
| Fil d'actualité, compteur de vues | AP + cohérence éventuelle | La disponibilité et la faible latence priment |
| Notifications, facturation différée | Queue + Outbox + Idempotence | Lissage de charge et garantie at-least-once |

> **Réflexe Tech Lead :** commencer par un **monolithe modulaire** bien découpé avant de distribuer en microservices ; la distribution résout des problèmes d'échelle d'équipe et de charge, mais multiplie latence réseau, observabilité et modes de panne.""",
    ),
    (
        "clean-architecture",
        "Architecture",
        "Clean Architecture & hexagonale",
        "Isoler le cœur métier pour réduire le coût du changement technique.",
        "clean-architecture",
        ["09", "12", "17"],
        ["patterns", "java-spring", "data"],
        ["java-springboot-pom-parent"],
        """## La règle de dépendance
Le code métier (entités, objets-valeurs, services du domaine) et les cas d'utilisation ne dépendent ni de Spring, ni du protocole HTTP, ni du moteur de base de données. Les **ports** définissent les interfaces dont le cœur a besoin ; les **adaptateurs** externes les implémentent.

## Structure Java modulaire recommandée
```text
src/main/java/com/example/orders/
  configuration/          # Assemblage DI, sécurité, wiring Spring
  core/
    domain/               # Agrégats, Value Objects, invariants purs
    usecase/              # Orchestration métier (1 classe = 1 intention)
    boundary/
      entrypoint/         # Ports entrants (interfaces de use cases)
      dataprovider/       # Ports sortants (OrderRepository, PaymentGateway)
  infrastructure/
    web/                  # Contrôleurs REST, DTO requêtes/réponses, mappers
    persistence/          # Entités JPA, repositories Spring Data, SQL
    client/               # Clients HTTP externes, adaptateurs anti-corruption
```

## Exemple : cas d'usage découplé du framework
```java
public interface OrderRepository {
    Optional<Order> findById(OrderId id);
    void save(Order order);
}

public final class PlaceOrder {
    private final OrderRepository repository;

    public PlaceOrder(OrderRepository repository) {
        this.repository = Objects.requireNonNull(repository);
    }

    public Order execute(PlaceOrderCommand command) {
        Order order = Order.create(command.customerId(), command.lines());
        order.validateInvariants();
        repository.save(order);
        return order;
    }
}
```
Ce cas d'usage se teste unitairement en quelques millisecondes avec un faux dépôt en mémoire, sans démarrer Spring ni base SQL. L'architecture reste vérifiable automatiquement en CI via **ArchUnit**.

## DDD tactique et stratégique à la juste dose
- **Bounded Context** : frontière linguistique et fonctionnelle claire (un `Customer` côté Facturation n'a pas les mêmes attributs que côté Support).
- **Aggregate** : grappe d'entités garantissant un invariant transactionnel fort ; référencer les autres agrégats par identifiant.
- **Value Object** : immuable et défini par ses valeurs (`Money`, `Email`, `DateRange`), encapsulant sa propre validation.
- **Anti-Corruption Layer (ACL)** : traducteur empêchant le modèle d'un système legacy ou tiers de polluer le domaine interne.

## Arbitrer plutôt que dogmatiser
| Contexte | Approche proportionnée |
|---|---|
| CRUD simple / back-office stable | Architecture en couches disciplinée (Controller → Service → Repository) |
| Métier riche, règles complexes, multi-canaux | Architecture hexagonale complète (Ports & Adapters + DDD) |
| Migration d'un legacy | Strangler Fig + Anti-Corruption Layer devant l'ancien cœur |

> **Piège courant :** imposer systématiquement quatre modèles copiés-collés (`DTO` → `Command` → `Domain` → `Entity`) pour un écran de paramétrage trivial crée de la friction sans valeur ajoutée.""",
    ),
    (
        "patterns",
        "Architecture",
        "Design patterns (GoF & distribués)",
        "Un répertoire de solutions éprouvées pour réduire le couplage sans sur-ingénierie.",
        "patterns",
        ["12", "14"],
        ["clean-architecture", "clean-code", "system-design"],
        [],
        """## Choisir un pattern avec pragmatisme
Un pattern n'est pas un trophée à collectionner : il répond à un problème récurrent de couplage ou d'évolutivité au prix d'une indirection supplémentaire. Avant d'en introduire un, vérifier qu'une fonction ou condition directe ne suffit pas.

## Les 23 patterns GoF : synthèse décisionnelle
### Création (maîtriser l'instanciation)
| Pattern | Problème résolu | Vigilance |
|---|---|---|
| Factory Method | Déléguer la création à une sous-classe ou variante | Éviter les hiérarchies gratuites |
| Abstract Factory | Produire une famille d'objets cohérents | Lourdeur si de nouveaux produits s'ajoutent souvent |
| Builder | Construire progressivement un objet immuable complexe | Inutile pour 2 ou 3 champs simples |
| Prototype | Cloner un objet coûteux à initialiser | Gérer copie profonde et identité |
| Singleton | Contrôler une instance unique | **Danger d'état global mutable** — préférer le scope DI |

### Structure (composer sans coupler)
| Pattern | Problème résolu | Vigilance |
|---|---|---|
| Adapter | Convertir une interface externe vers un port interne | Empêcher la fuite des types tiers |
| Bridge | Découpler abstraction et implémentation indépendantes | Sur-conception si 1 seule dimension varie |
| Composite | Traiter uniformément feuille et arborescence | Vérifier invariants et cycles |
| Decorator | Ajouter des responsabilités dynamiquement (logging, retry) | Ordre d'empilement parfois subtil |
| Facade | Offrir un point d'entrée simple à un sous-système | Éviter la façade « fourre-tout » |
| Flyweight | Partager l'état intrinsèque immuable en mémoire | Réservé aux très grands volumes d'objets |
| Proxy | Contrôler l'accès (cache, lazy, transaction AOP) | Effets de bord cachés (ex. self-invocation) |

### Comportement (orchestrer les flux)
| Pattern | Problème résolu | Vigilance |
|---|---|---|
| Chain of Responsibility | Pipeline de filtres/validations successifs | Garantir terminaison et ordre |
| Command | Encapsuler une action (file, annulation, audit) | Idempotence et sérialisation |
| Interpreter | Évaluer une petite grammaire DSL | Remplacer par un parser dédié si complexe |
| Iterator | Parcourir une collection sans exposer sa structure | Cohérence lors de modifications concurrentes |
| Mediator | Centraliser les échanges entre collègues | Risque de médiateur omniscient |
| Memento | Capturer et restaurer un état antérieur | Coût mémoire et confidentialité |
| Observer | Publier des notifications vers des abonnés découplés | Désabonnement (fuites) et gestion d'erreurs |
| State | Changer de comportement selon l'état d'un automate | Interdire les transitions invalides |
| Strategy | Substituer un algorithme ou une règle métier | Préférer un simple `switch` pour 2 cas stables |
| Template Method | Fixer le squelette d'un algorithme avec étapes extensibles | Préférer composition + lambdas à l'héritage |
| Visitor | Ajouter des opérations sur une hiérarchie fermée | Coûteux si de nouveaux types apparaissent souvent |

## Exemple moderne : Strategy via interface fonctionnelle
```java
@FunctionalInterface
public interface PricingPolicy {
    Money apply(Money basePrice);
}

public final class Checkout {
    private final PricingPolicy policy;
    public Checkout(PricingPolicy policy) { this.policy = policy; }
    public Money total(Money base) { return policy.apply(base); }
}
```

## Patterns d'architecture distribuée
| Pattern | Usage | Risque à maîtriser |
|---|---|---|
| Circuit Breaker | Couper les appels vers une dépendance en panne | Fallback incohérent avec le métier |
| Bulkhead | Cloisonner pools de threads/connexions par dépendance | Sous-utilisation si trop fragmenté |
| Retry + Jitter | Absorber erreurs réseau transitoires | Tempête de retries en cascade |
| Cache-aside | Accélérer les lectures tolérant une fraîcheur bornée | Invalidation et *thundering herd* |
| Transactional Outbox | Garantir écriture DB + publication événement | Livraison at-least-once → doublons |
| Saga (Orchestration/Chorégraphie) | Processus long multi-services sans 2PC | Conception des actions de compensation |
| CQRS | Séparer modèles d'écriture et de lecture optimisés | Complexité et délai de projection |
| Strangler Fig | Remplacer progressivement un système legacy | Double exploitation temporaire |
| BFF | Adapter contrat et agrégation à un canal client | Fuite de règles métier dans le BFF |
| Anti-Corruption Layer | Isoler son domaine d'un modèle tiers incohérent | Coût de mapping continu |

> **Réflexe Tech Lead :** nommer le problème et les compromis avant de nommer le pattern dans un ADR.""",
    ),
    (
        "api-design",
        "Architecture",
        "API REST & Contract First",
        "Concevoir des contrats durables, idempotents, prévisibles et simples à consommer.",
        "api-design",
        ["03", "04"],
        ["networking-web", "graphql-bff", "security"],
        [],
        """## Modélisation orientée ressources
Une API représente des ressources métier stables (`/orders`, `/orders/{id}/cancellations`), pas le miroir des tables SQL ni des verbes RPC (`/createOrderV2`).

| Méthode | Rôle | Sûre | Idempotente | Codes usuels |
|---|---|---|---|---|
| `GET` | Lire une ressource ou collection | Oui | Oui | `200`, `304`, `404` |
| `POST` | Créer ou déclencher une action non idempotente | Non | Non (sauf clé) | `201` + `Location`, `202`, `400`, `409` |
| `PUT` | Remplacer intégralement une ressource | Non | Oui | `200`, `204`, `404`, `412` |
| `PATCH` | Modifier partiellement (Merge/JSON Patch) | Non | Selon contrat | `200`, `204`, `409`, `422` |
| `DELETE` | Supprimer une ressource | Non | Oui | `204`, `404` |

## Erreurs standardisées (RFC 9457)
Un format d'erreur uniforme évite à chaque client de coder des parseurs spécifiques et masque les détails internes sensibles.
```json
{
  "type": "https://api.example.com/problems/order-already-shipped",
  "title": "Order modification rejected",
  "status": 409,
  "detail": "Order 123 cannot be cancelled after shipment.",
  "instance": "/v1/orders/123",
  "traceId": "4bf92f3577b34da6a3ce929d0e0e4736"
}
```

## Concurrence, idempotence et pagination
- **Idempotence des écritures (`POST`)** : accepter un en-tête `Idempotency-Key` (UUID client) stocké avec l'empreinte de la requête et le résultat retourné pendant une fenêtre bornée (ex. 24 h) pour absorber les rejeux réseau sans créer de doublon.
- **Verrouillage optimiste HTTP** : retourner `ETag` en lecture et exiger `If-Match` en modification ; renvoyer `412 Precondition Failed` si un tiers a modifié la ressource entre-temps.
- **Pagination** : privilégier la **pagination par curseur** (`?cursor=...&limit=50`) sur les flux vivants ou volumineux pour éviter décalages et requêtes `OFFSET` lentes.

## Compatibilité et évolution sans rupture
| Changement | Impact client | Recommandation |
|---|---|---|
| Ajouter un champ optionnel en réponse | Sûr (si clients tolérants) | Recommandé |
| Ajouter un champ **obligatoire** en requête | **Rupture** | Rendre optionnel avec défaut ou versionner |
| Supprimer ou renommer un champ | **Rupture** | Déprécier d'abord (`Sunset`), mesurer, puis retirer |
| Ajouter une valeur d'enum en réponse | **Risque rupture** | Prévoir valeur `UNKNOWN` / fallback côté client |

> **Références :** [OpenAPI 3.1](https://spec.openapis.org/), [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457).""",
    ),
    (
        "data",
        "Architecture",
        "Données, SQL & événements",
        "Garantir l'intégrité des données, les performances SQL et la fiabilité événementielle.",
        "data",
        ["07", "19"],
        ["system-design", "concurrency", "java-spring"],
        ["java-spring-kafka-dev-kit"],
        """## Modélisation relationnelle et indexation
La base de données est la dernière ligne de défense des invariants : clés primaires, clés étrangères, contraintes `UNIQUE` et `NOT NULL` protègent l'intégrité même si un bug applicatif ou un script contourne le code.

- **Indexation pilotée par les requêtes** : lire systématiquement `EXPLAIN (ANALYZE, BUFFERS)` sur les requêtes critiques. Respecter l'ordre des colonnes d'un index composite (égalité d'abord, puis tri/intervalle).
- **Coût des index** : chaque index supplémentaire ralentit `INSERT/UPDATE/DELETE` et consomme mémoire/disque ; supprimer les index inutilisés.
- **N+1 et projections** : charger uniquement les colonnes nécessaires (projections/DTO) plutôt que des graphes d'entités entiers.

## Migrations sans interruption (Expand → Migrate → Contract)
1. **Expand** : ajouter la nouvelle colonne/table de manière compatible (nullable ou avec valeur par défaut). La version N de l'application continue de fonctionner ; la version N+1 écrit dans les deux emplacements.
2. **Migrate** : exécuter le backfill des données historiques par petits lots (throttle) pour ne pas saturer IOPS ni verrous.
3. **Contract** : une fois tous les réplicas passés en N+1 et la parité vérifiée, poser la contrainte `NOT NULL` et supprimer l'ancien champ.

## Transactions et niveaux d'isolation
| Niveau | Dirty Read | Non-Repeatable Read | Phantom / Write Skew | Usage courant |
|---|---|---|---|---|
| `READ COMMITTED` | Non | Possible | Possible | Défaut PostgreSQL ; suffisant pour la majorité des cas avec verrou optimiste |
| `REPEATABLE READ` | Non | Non | Write skew possible (selon moteur) | Rapports cohérents, lectures multiples |
| `SERIALIZABLE` | Non | Non | Non | Invariants critiques multi-lignes (nécessite retry sur conflit de sérialisation) |

Pour les ressources très disputées, préférer le **verrou optimiste** (`version` incrémentée à chaque `UPDATE ... WHERE id = ? AND version = ?`) ou un verrou pessimiste ciblé (`SELECT ... FOR UPDATE SKIP LOCKED` pour les files SQL).

## Événements et Kafka sans perte ni doublon
- **Transactional Outbox** : écrire l'état métier et l'événement dans une **seule transaction SQL**, puis laisser un relais (Debezium CDC ou poller) publier vers Kafka.
- **Clé de partitionnement** : choisir l'identifiant d'agrégat (`orderId`) lorsque l'ordre relatif à cet agrégat importe ; éviter les clés chaudes déséquilibrées.
- **Consommateur idempotent** : la livraison *at-least-once* produit inévitablement des doublons lors d'un rééquilibrage ou d'un retry. Enregistrer `event_id` en contrainte unique ou concevoir un traitement naturellement idempotent.
- **Retry & Dead Letter Queue (DLQ)** : distinguer erreur transitoire (retry différé) et message poison (routage vers DLQ + alerte + outillage de rejeu sûr).

> **Piège courant :** publier sur Kafka directement après `repository.save()` hors transaction crée une faille double-écriture : si la publication échoue ou si la transaction rollback après publication, l'état devient incohérent.""",
    ),
    (
        "clean-code",
        "Craft",
        "Clean Code, SOLID & dette technique",
        "Maintenir une base de code lisible, cohésive et peu coûteuse à faire évoluer.",
        "clean-code",
        ["01", "12"],
        ["patterns", "code-review", "clean-architecture"],
        ["tech-debt-agent-kit"],
        """## Principes essentiels au quotidien
- **KISS** : privilégier la conception directe la plus simple répondant aux contraintes mesurées.
- **YAGNI** : ne pas coder des extensions spéculatives tant qu'aucun besoin concret ne les justifie.
- **DRY** : factoriser la **connaissance métier** unique, pas deux bouts de code qui se ressemblent par coïncidence et évolueront séparément (Rule of Three).
- **Tell, don't ask** : confier la règle à l'objet qui détient les données plutôt que d'extraire ses getters pour décider à sa place.
- **Fail fast** : rejeter immédiatement les états invalides aux frontières plutôt que propager des `null` ou valeurs silencieusement corrompues.

## SOLID sans dogmatisme
| Principe | Intention réelle | Signal d'alerte dans le code |
|---|---|---|
| **SRP** | Un module a une seule raison cohérente de changer | Classe de 900 lignes mêlant règles tarifaires, HTTP et SQL |
| **OCP** | Étendre un comportement sans modifier tout l'existant | `switch` géant dupliqué dans six services différents |
| **LSP** | Un sous-type honore le contrat du type parent | Méthode héritée qui lève `UnsupportedOperationException` |
| **ISP** | Des interfaces ciblées sur le besoin de l'appelant | Implémentations remplies de méthodes vides |
| **DIP** | Le métier ne dépend pas des détails techniques | Cas d'usage important directement `EntityManager` ou `RestTemplate` |

## Avant / Après : rendre l'intention explicite
```java
// Avant : logique dispersée, nesting profond et mutation implicite
if (order != null && order.getStatus() == Status.CREATED && order.getItems().size() > 0) {
    if (customer.isActive() && !customer.isBlocked()) {
        order.setStatus(Status.CONFIRMED);
        order.setConfirmedAt(Instant.now());
    }
}

// Après : garde-fous précoces et comportement encapsulé dans le domaine
public void confirmFor(Customer customer, Clock clock) {
    if (items.isEmpty()) throw new EmptyOrderException(id);
    if (!customer.canOrder()) throw new CustomerBlockedException(customer.id());
    if (status != Status.CREATED) throw new InvalidTransitionException(status, Status.CONFIRMED);
    this.status = Status.CONFIRMED;
    this.confirmedAt = clock.instant();
}
```

## Lisibilité et gestion des erreurs
- **Retours précoces (guard clauses)** : aplatir les niveaux d'indentation au lieu d'imbriquer quatre `if/else`.
- **Immutabilité par défaut** : `final`, `record`, collections non modifiables réduisent drastiquement les effets de bord.
- **Exceptions significatives** : ne jamais avaler une exception (`catch (Exception e) {}`) ni perdre sa cause racine.
- **Commentaires sur le *pourquoi*** : le code explique *ce* qu'il fait ; le commentaire explique une contrainte externe, un contournement ou un invariant non évident.

## Gérer la dette technique rationnellement
Classer la dette selon son **taux d'intérêt** (fréquence de modification × risque × friction) : un module stable jamais touché peut rester imparfait, alors qu'un fichier chaud modifié chaque semaine exige un remboursement ciblé par petits lots sécurisés par des tests.""",
    ),
    (
        "conventions",
        "Craft",
        "Conventions, Git & documentation vivante",
        "Automatiser le style, fiabiliser l'historique Git et garder une documentation utile.",
        "conventions",
        ["15", "17"],
        ["code-review", "cicd"],
        ["engineering-atlas"],
        """## Automatiser le style plutôt qu'en débattre
Tout point de formatage automatisable doit être tranché une fois par outillage en CI afin de libérer l'énergie des revues pour la conception et les bugs.

| Périmètre | Convention exemple | Outil d'application |
|---|---|---|
| Universel | UTF-8, LF, saut de ligne final, 0 espace traînant | `.editorconfig` |
| Java | 4 espaces, 120 colonnes, imports ordonnés, PascalCase/camelCase | Spotless / Checkstyle |
| TypeScript / Angular | 2 espaces, mode `strict`, pas de `any` implicite | ESLint + Prettier |
| SQL | Mots-clés cohérents, migrations horodatées/versionnées | SQLFluff + Flyway/Liquibase |
| XML / Maven | Tri déterministe, BOM centralisé | SortPom / `mvn spotless:check` |

## Hygiène Git et Conventional Commits
- **Branches courtes (< 2–3 jours)** intégrées rapidement sur `main` via PR relues et vérifiées en CI (Trunk-Based Development).
- **Commits atomiques et lisibles** suivant Conventional Commits :
  - `feat(orders): support idempotency key on creation`
  - `fix(auth): reject expired refresh token`
  - `refactor(pricing): extract seasonal discount policy`
  - `feat(api)!: remove legacy v1xml endpoint` (`BREAKING CHANGE`)
- Distinguer le format des commits (historique / changelog) du **SemVer** de l'artefact (`MAJOR.MINOR.PATCH`).

## Documentation minimale à haute valeur
| Document | Emplacement | Rôle |
|---|---|---|
| `README.md` | Racine du dépôt | Prérequis, démarrage local en 3 commandes, tests, variables attendues (sans secret) |
| `ADR-XXXX-*.md` | `docs/adr/` | Pourquoi des choix structurants et alternatives écartées |
| Contrat d'API | `openapi.yaml` | Interface exacte, exemples et codes d'erreur |
| `RUNBOOK.md` | `docs/runbook.md` | Diagnostics, alertes, bascule et rollback d'exploitation |

> **À retenir :** une documentation obsolète est pire que pas de documentation. Garder les docs proches du code dans le même dépôt et les mettre à jour dans la même PR que le changement.""",
    ),
    (
        "java-spring",
        "Stack",
        "Java & Spring Boot en production",
        "Construire des services JVM rapides, testables, transactionnellement sûrs et observables.",
        "java-spring",
        ["05", "07", "09"],
        ["clean-architecture", "concurrency", "data", "observability"],
        ["java-spring-kafka-dev-kit", "java-springboot-pom-parent"],
        """## Séparation nette des couches Spring
- **Web (`@RestController`)** : validation Bean Validation (`@Valid`), mapping DTO, statuts HTTP, aucune logique métier ni accès direct `Repository`.
- **Application / Cas d'usage** : définit la frontière transactionnelle (`@Transactional`), orchestre domaine et ports.
- **Domaine** : Java pur (records, sealed interfaces, value objects), sans annotation JPA ou Spring quand la complexité le justifie.
- **Injection par constructeur uniquement** : rend les dépendances explicites, permet `final`, empêche les dépendances circulaires cachées et simplifie les tests unitaires.

## Transactions, JPA et pièges SQL
- **Piège du proxy AOP** : un appel interne `this.saveAndPublish()` ignore `@Transactional`. Extraire dans un bean distinct ou utiliser `TransactionTemplate`.
- **Transactions courtes** : ne **jamais** appeler une API HTTP externe ni bloquer un thread dans une transaction ouverte (risque d'épuiser le pool HikariCP).
- **`@Transactional(readOnly = true)`** sur les lectures : évite le dirty checking Hibernate inutile et autorise le routage éventuel vers un réplica.
- **Désactiver `spring.jpa.open-in-view`** (`false`) : empêche les requêtes SQL surprises lors de la sérialisation JSON dans le contrôleur.
- **Prevenir N+1** : utiliser `JOIN FETCH` ciblés, `@EntityGraph` ou projections DTO/jOOQ pour les écrans de liste.

## Java moderne & Virtual Threads (Java 21+)
```java
// Record immuable + pattern matching exhaustif (Java 21+)
public sealed interface PaymentResult permits PaymentSucceeded, PaymentRejected {}
public record PaymentSucceeded(String transactionId) implements PaymentResult {}
public record PaymentRejected(String reasonCode) implements PaymentResult {}

String message = switch (result) {
    case PaymentSucceeded(var txId) -> "Paid: " + txId;
    case PaymentRejected(var code) -> "Rejected: " + code;
};
```
Avec `spring.threads.virtual.enabled=true`, la JVM gère des milliers de requêtes I/O concurrentes sans WebFlux, tout en conservant le besoin de limiter l'accès aux ressources aval (pool SQL, sémaphore).

## Batch, build et exploitation
- **Spring Batch** : préférer les steps en *chunk* (`reader → processor → writer`) pour les gros volumes avec politique explicite de `skip`, `retry`, redémarrabilité et suivi des doublons.
- **Build reproductible** : `./mvnw`, `dependencyManagement` via BOM officielle, plugins d'analyse statique et images conteneur minimalistes (multi-stage, user non-root, JVM flags adaptés aux cgroups).
- **Actuator + Micrometer + OpenTelemetry** : exposition restreinte sur port de gestion, timeouts explicites sur `RestClient` / `WebClient` et pools Hikari dimensionnés selon le nombre de cœurs DB.

> **Références :** [Spring Boot Docs](https://docs.spring.io/spring-boot/), [Spring Batch](https://docs.spring.io/spring-batch/), [MapStruct](https://mapstruct.org/).""",
    ),
    (
        "frontend",
        "Stack",
        "Angular & qualité frontend",
        "Livrer des interfaces rapides, accessibles, typées strictement et sécurisées.",
        "frontend",
        ["10", "20"],
        ["networking-web", "api-design", "digital-quality"],
        ["learning-arena", "engineering-atlas"],
        """## Architecture modulaire par fonctionnalité
Organiser le frontend par domaine métier (`features/orders`, `features/catalog`) plutôt que par dossiers techniques géants (`components/`, `services/`).
- Isoler **Smart/Container components** (orchestration, appels façades) et **Presentational components** (inputs/outputs purs, `ChangeDetectionStrategy.OnPush`).
- Choisir la gestion d'état proportionnée : **Signals** locaux pour l'état d'interface, RxJS pour les flux événementiels complexes (annulation `switchMap`, debounce), et réserver un store global aux états réellement partagés.

## Budgets de performance et Core Web Vitals
| Métrique | Cible recommandée | Leviers concrets |
|---|---|---|
| **LCP** (Largest Contentful Paint) | ≤ 2,5 s | Lazy loading des routes, SSR/Hydration si pertinent, images AVIF/WebP dimensionnées, `NgOptimizedImage` |
| **INP** (Interaction to Next Paint) | ≤ 200 ms | `OnPush` + Signals, virtual scroll sur longues listes, zéro calcul lourd sur le thread principal |
| **CLS** (Cumulative Layout Shift) | ≤ 0,1 | `width`/`height` réservés, skeletons de taille fixe, `font-display: swap` |

Configurer les **budgets de bundle** dans `angular.json` et faire échouer la CI si un chunk dépasse le seuil fixé (ex. warning 500 kB, erreur 800 kB avant compression, selon contexte).

## UX résiliente et accessibilité native
- **Quatre états systématiques** : Chargement (skeleton/spinner non bloquant), Succès, État vide guidant, Erreur claire avec action de réessai.
- **Protection des actions** : désactiver le bouton pendant la requête en cours ou gérer l'annulation/idempotence pour éviter les doubles envois.
- **Accessibilité (WCAG AA)** : éléments HTML sémantiques (`<button>`, `<nav>`, `<label for>`), ordre de tabulation logique, focus piégé dans les modales, annonces `aria-live` pour les mises à jour dynamiques.

## Sécurité frontend (Zero Trust côté client)
Le code exécuté dans le navigateur est public et modifiable par l'utilisateur :
- **Zéro secret** dans le bundle (`environment.ts` n'est pas un coffre-fort).
- Préférer le pattern **BFF avec cookie de session** `HttpOnly; Secure; SameSite=Lax`, ou OIDC Authorization Code + PKCE sans stocker de tokens sensibles dans `localStorage` si le contexte est exposé au XSS.
- Appliquer une Content Security Policy (CSP) stricte et ne jamais désactiver la sanitisation Angular (`bypassSecurityTrustHtml`) sans validation stricte.

> **Référence :** [Angular Style Guide](https://angular.dev/style-guide) & [web.dev Core Web Vitals](https://web.dev/vitals/).""",
    ),
    (
        "graphql-bff",
        "Stack",
        "BFF, GraphQL & fédération",
        "Orchestrer des données multi-services tout en évitant le couplage et le N+1.",
        "graphql-bff",
        ["03", "11"],
        ["api-design", "security", "system-design"],
        [],
        """## Quand choisir REST, BFF ou GraphQL ?
| Besoin | Choix adapté | Raison |
|---|---|---|
| API publique simple, fort usage du cache HTTP/CDN | **REST** | Sémantique HTTP standard, cache natif par URL |
| Parcours web/mobile agrégeant 3–5 microservices | **BFF dédié** | Payload taillé pour l'écran, masque les services internes |
| Clients hétérogènes avec besoins de champs très variables | **GraphQL** | Sélection exacte des champs et typage fort du schéma |
| Plusieurs équipes autonomes sur un graphe unifié | **GraphQL Federation** | Séparation de propriété des sous-graphes (sous réserve de maturité ops) |

> **Arbitrage :** un BFF n'est **pas** un nouveau backend métier. Les règles de calcul, transitions d'état et autorisations fondamentales restent dans les services propriétaires.

## Modélisation du schéma et évolution
```graphql
type Query {
  order(id: ID!): Order
}

type Order {
  id: ID!
  status: OrderStatus!
  total: Money!
  items(first: Int = 20, after: String): OrderItemConnection!
}
```
- Utiliser une pagination par curseur (Relay Connections) pour les collections évolutives.
- Faire évoluer le schéma de façon additive ; marquer les champs obsolètes avec `@deprecated(reason: "Use totalAmount")` et suivre leur consommation avant retrait.

## Maîtriser le N+1 avec DataLoader
Sans regroupement, récupérer 50 commandes puis le client de chaque commande déclenche 1 + 50 requêtes vers le service Clients. Le pattern **DataLoader** accumule les clés sur un tick/requête et exécute un seul appel batch (`GET /customers?ids=1,2,...`). Le cache DataLoader doit être **strictement borné à la durée d'une requête HTTP** pour éviter toute fuite de données entre utilisateurs.

## Sécurité spécifique à GraphQL
- **Limitation de profondeur et de coût** : rejeter les requêtes imbriquées abusives (`order { customer { orders { customer { ... } } } }`) avant exécution.
- **Autorisation granulaire** : vérifier les droits au niveau des résolveurs d'objets et champs sensibles, pas seulement à l'entrée `/graphql`.
- **Gestion d'erreurs** : savoir traiter les réponses partielles (`data` partiel + tableau `errors`) et ne jamais exposer les messages d'exceptions internes en production.

> **Références :** [GraphQL Best Practices](https://graphql.org/learn/best-practices/), [Apollo Federation](https://www.apollographql.com/docs/federation/).""",
    ),
    (
        "testing",
        "Quality",
        "Quality engineering & stratégie de test",
        "Construire une pyramide/trophée de tests fiable, rapide et orientée risques.",
        "testing",
        ["01", "13"],
        ["nfr", "code-review", "cicd"],
        ["java-spring-kafka-dev-kit", "java-springboot-pom-parent"],
        """## Le Testing Trophy : où investir l'effort ?
Plutôt qu'une pyramide rigide pleine de tests unitaires hyper-mockés, le **Testing Trophy** concentre la valeur sur des tests d'intégration réalistes entourés d'un socle statique/unitaire rapide et de quelques E2E critiques.

| Niveau | Ce qu'il prouve réellement | Outils types | Vitesse |
|---|---|---|---|
| **Analyse statique** | Typage, lint, bugs évidents, règles d'architecture | TypeScript, Checkstyle, ArchUnit | Instantanée |
| **Unitaire** | Invariants purs, calculs, cas limites, machines à états | JUnit 5, AssertJ, Vitest | Millisecondes |
| **Intégration** | Vraies requêtes SQL, transactions, sérialisation, migrations | Testcontainers, SpringBootTest | Secondes |
| **Contrat** | Compatibilité producteur ↔ consommateur sans tout déployer | Pact, OpenAPI Diff, WireMock | Rapide |
| **E2E critique** | Parcours utilisateur complets (auth → panier → paiement) | Playwright, Cypress | Minutes |
| **Charge & Chaos** | Latence sous pic, saturation pools, pannes réseau | k6, Gatling, Toxiproxy | Planifiée |

## Maîtriser les doublures de test (Test Doubles)
- **Fake** (implémentation simplifiée en mémoire, ex. `InMemoryOrderRepository`) : **à privilégier** pour tester les cas d'usage sans mock fragile.
- **Stub** : renvoie une réponse prédéfinie pour tester un scénario précis (ex. timeout passerelle paiement).
- **Mock** : vérifie qu'une interaction externe critique a eu lieu (ex. envoi d'audit) — à éviter sur les détails internes sous peine de casser au moindre refactoring.

## Qualité des tests et mutation testing
- Suivre la structure claire **Arrange / Act / Assert** (ou **Given / When / Then** en BDD Gherkin pour les règles métier partagées avec le produit).
- Isoler chaque test (horloge injectable `Clock`, données générées par test, rollback ou nettoyage propre) : **tolérance zéro pour les tests flaky**.
- Utiliser le **mutation testing (PIT / Stryker)** sur le cœur métier pour vérifier que les tests échouent vraiment lorsqu'on modifie une condition (`>` en `>=`, négation supprimée).

```gherkin
Feature: Annulation d'une commande
  Scenario: Une commande déjà expédiée ne peut plus être annulée
    Given une commande au statut SHIPPED
    When le client demande l'annulation
    Then la demande est refusée avec un conflit métier
```

> **Piège courant :** exiger 90 % de couverture de lignes globale pousse à écrire des tests triviaux sur des getters/DTO et donne une illusion dangereuse de sécurité.""",
    ),
    (
        "nfr",
        "Quality",
        "Exigences non fonctionnelles (NFR & SLO)",
        "Spécifier disponibilité, latence, capacité et budget d'erreur en critères vérifiables.",
        "nfr",
        ["16", "21"],
        ["system-design", "observability", "digital-quality"],
        [],
        """## Rendre chaque NFR testable
Un NFR complet précise neuf éléments : **dimension, périmètre, métrique, unité, scénario/charge, fenêtre, cible, limite et preuve de mesure**.

## La table des « neufs » de disponibilité
| Disponibilité (SLO) | Indisponibilité tolérée / mois (30 j) | Indisponibilité / an | Implication architecture |
|---|---|---|---|
| **99 %** (2 neufs) | 7 h 18 min | 3 j 15 h | Mono-instance + sauvegarde simple possible |
| **99,9 %** (3 neufs) | **43 min 12 s** | 8 h 46 min | Multi-AZ, déploiement sans coupure, monitoring actif |
| **99,95 %** | 21 min 36 s | 4 h 23 min | Automatisation failover, astreinte rapide |
| **99,99 %** (4 neufs) | **4 min 23 s** | 52 min 36 s | Redondance active-active, zéro intervention manuelle |

> **Arbitrage :** chaque « neuf » supplémentaire multiplie la complexité d'infrastructure et le coût opérationnel. Calibrer le SLO sur le vrai coût métier d'une minute d'interruption.

## Latence : pourquoi p95 et p99 remplacent la moyenne
Une moyenne à 60 ms peut masquer 5 % d'utilisateurs subissant 3 secondes d'attente (GC pause, verrou SQL, cold start). Définir des cibles par criticité et percentile :

| Criticité parcours | Lecture cible p95 / limite p99 | Écriture cible p95 / limite p99 |
|---|---|---|
| Très critique (Auth, Checkout) | 50 ms / 100 ms | 100 ms / 200 ms |
| Standard (Consultation, Back-office) | 250 ms / 500 ms | 600 ms / 1 200 ms |
| Asynchrone / Export | Acquittement < 300 ms | Traitement borné par SLA file |

## SLI, SLO, SLA et Error Budget
- **SLI (Service Level Indicator)** : ratio mesuré côté point d'entrée (`requêtes réussies < 300 ms / total requêtes valides`).
- **SLO (Service Level Objective)** : cible interne pilotant les décisions d'ingénierie (ex. `99,9 %` sur 30 jours glissants).
- **SLA (Service Level Agreement)** : engagement contractuel externe avec pénalités — toujours **moins strict** que le SLO interne pour garder une marge de manœuvre.
- **Error Budget** : `100 % − SLO`. Tant qu'il reste du budget, l'équipe livre des fonctionnalités rapidement ; si le *burn rate* explose et menace le budget, les livraisons risquées sont gelées au profit de la fiabilité.

## Reprise d'activité : RTO et RPO
- **RTO (Recovery Time Objective)** : durée maximale admissible pour rétablir le service après sinistre majeur.
- **RPO (Recovery Point Objective)** : perte maximale de données tolérée (ex. 5 min → réplication/journaux WAL fréquents).

> **Pour l'évaluation transverse UX/Perf/A11y :** voir le guide dédié [Évaluation de la qualité numérique](guide-digital-quality.html).""",
    ),
    (
        "code-review",
        "Quality",
        "Code review & Pull Requests",
        "Détecter tôt les défauts structurels et transmettre les standards sans friction.",
        "code-review",
        ["01", "12", "22"],
        ["clean-code", "conventions", "testing"],
        ["tech-debt-agent-kit"],
        """## Responsabilité de l'auteur avant d'ouvrir la PR
Une bonne revue commence avant la demande de relecture :
- Garder une **PR petite et focalisée** (< 300–400 lignes modifiées hors fichiers générés) : au-delà, le taux de détection de bugs s'effondre.
- Auto-relire son propre diff, vérifier que la CI est verte et rédiger une description claire : *pourquoi*, *ce qui change*, *comment c'est testé* et *risques éventuels* (migrations, flags).

## La méthode en trois passes du relecteur
| Passe | Question centrale | Points inspectés |
|---|---|---|
| **1. Intention & Design** | Résout-on le bon problème au bon endroit ? | Contrats API, compatibilité, dépendances, simplicité, ADR nécessaire |
| **2. Exactitude & Risques** | Que peut-il casser en production ? | Cas limites, concurrence, transactions SQL, N+1, auth/autorisation, fuites de ressources |
| **3. Maintenabilité** | L'équipe pourra-t-elle le faire évoluer ? | Nommage, lisibilité, couverture de tests pertinente, logs sans PII, docs |

## Communiquer avec Conventional Comments
Préfixer les remarques pour lever toute ambiguïté entre un blocage réel et une simple suggestion :
- `blocking:` bug certain, faille de sécurité, rupture de contrat, absence de test sur un invariant critique.
- `suggestion:` alternative plus simple ou plus robuste (avec exemple concret).
- `question:` demande de clarification sur une intention ou hypothèse métier.
- `nitpick:` détail mineur non bloquant (ne pas retenir la fusion pour cela).
- `praise:` souligner une excellente simplification ou un test particulièrement pertinent.

> **Exemple de retour constructif :** `blocking: cette opération de débit peut être rejouée après un timeout réseau. Peux-tu ajouter une clé d'idempotence ou une contrainte unique et couvrir le double appel en test ?`

## Revue assistée par IA et anti-patterns
Un linter ou un agent IA repère efficacement fautes de frappe, oublis de validation ou patterns suspects, mais **ne comprend pas** le contexte métier complet ni les compromis d'architecture. Éviter les revues purement cosmétiques (« renomme cette variable ») et limiter le délai d'attente de revue pour préserver le flux de livraison.""",
    ),
    (
        "digital-quality",
        "Quality",
        "Évaluation de la qualité numérique",
        "Mesurer la maturité réelle d'un parcours sur six dimensions non compensables.",
        "digital-quality",
        ["10", "19", "20"],
        ["frontend", "nfr", "security"],
        ["engineering-atlas"],
        """## Une vision globale centrée sur le parcours utilisateur
Un score de performance technique ne suffit pas si le parcours est inaccessible au clavier, collecte des données sans consentement ou s'effondre dès qu'une API partenaire ralentit. Cette grille évalue un parcours complet sur six piliers.

| Dimension | Critères examinés | Preuves vérifiables |
|---|---|---|
| **UX / UI** | Clarté des flux, design system, feedback immédiat, gestion des états vides/erreur | Tests utilisateurs, maquettes validées |
| **Performance Frontend** | LCP, INP, CLS, poids initial, compression, cache HTTP, consommation batterie | Rapports Lighthouse + mesures terrain (RUM) |
| **Architecture & Résilience** | Isolation des pannes, timeouts, dégradation gracieuse, continuité d'activité | Architecture HLD, tests de panne, runbooks |
| **Cybersécurité** | Modèle de menaces, auth robuste, contrôles serveur, scans SAST/SCA, CSP | Rapports de scans, tests d'autorisation négatifs |
| **Data & Confidentialité** | Minimisation, consentement explicite, qualité du tracking, durées de rétention | Plan de marquage, registre données, tests purge |
| **Accessibilité** | Sémantique, contrastes, navigation 100 % clavier, lecteur d'écran, formulaires | Audit manuel WCAG AA + outils automatisés |

## Méthode de notation et seuils bloquants
1. Noter chaque critère applicable sur une échelle de **0 à 5** en s'appuyant sur des preuves observées.
2. Définir la pondération en amont et documenter explicitement les éléments non applicables.
3. Appliquer des **critères bloquants indépendants de la moyenne** : une vulnérabilité critique, une fuite de données personnelles ou l'impossibilité d'utiliser le parcours au clavier interdit l'obtention des classes A ou B, quelle que soit la moyenne mathématique.

| Classe indicative | Score pondéré | Interprétation |
|---|---|---|
| **A** | ≥ 4,7 (et 0 critère bloquant) | Excellence vérifiée et tenue en production |
| **B** | 3,9 à 4,69 | Socle solide, axes d'amélioration ciblés |
| **C** | 2,9 à 3,89 | Dette notable à résorber sur les prochains incréments |
| **D** | 1,9 à 2,89 | Risques opérationnels ou conformité exposée |
| **E** | < 1,9 | Parcours fragile ou non conforme — remédiation prioritaire |

## Questions clés lors d'un audit
- Le parcours critique est-il utilisable au clavier seul et validé avec lecteur d'écran ?
- Les pannes de dépendances tierces sont-elles absorbées proprement (timeout, mode dégradé) ?
- Les budgets de chargement initial (LCP, JS/CSS, requêtes tierces) sont-ils mesurés en CI ?
- Chaque donnée personnelle collectée possède-t-elle une finalité claire et une durée de rétention ?

> **À retenir :** la valeur de l'exercice ne réside pas dans le badge « A » ou « B », mais dans le plan d'actions daté et mesuré avant/après sur les points faibles identifiés.""",
    ),
    (
        "cicd",
        "Delivery",
        "CI/CD, GitOps & DevSecOps",
        "Automatiser la confiance de la Pull Request jusqu'au déploiement progressif.",
        "cicd",
        ["06", "15", "18"],
        ["conventions", "security", "testing"],
        ["engineering-atlas", "java-springboot-pom-parent"],
        """## Principes de livraison moderne
L'intégration continue (**CI**) vérifie chaque changement dès l'ouverture de PR ; la livraison continue (**CD**) maintient `main` déployable à tout instant avec un artefact unique et immuable promu d'environnement en environnement (*Build once, promote many*).

## Quality & Security Gates par étape
| Étape | Objectif | Contrôles automatisés |
|---|---|---|
| **Pull Request** | Feedback rapide (< 10 min) | Formatage, lint, compilation, unitaires, SAST, SCA, détection secrets, OpenAPI diff |
| **Merge sur `main`** | Produire l'artefact de référence | Build reproductible, tests d'intégration (Testcontainers), SBOM, scan conteneur (Trivy), signature OIDC |
| **Qualification** | Valider le système assemblé | Déploiement du même digest `sha256`, migrations SQL N-1 → N, E2E critiques, tests de charge |
| **Production** | Minimiser le rayon d'impact | Déploiement Canary ou Blue/Green, smoke tests automatisés, surveillance SLO, rollback prêt |

## Sécuriser le pipeline CI/CD
- **Permissions minimales** : `permissions: contents: read` par défaut ; n'accorder les droits d'écriture ou OIDC cloud qu'au seul job de publication sur `main`.
- **Épinglage strict** : référencer les actions tierces par SHA de commit complet plutôt que par tag mutable.
- **Isolation des PR externes** : ne jamais exposer secrets ou tokens de déploiement à du code non approuvé.

## Stratégies de déploiement et rollback
| Stratégie | Mécanisme | Point de vigilance |
|---|---|---|
| **Rolling Update** | Remplacement progressif des instances | Deux versions N et N-1 coexistent → contrats et DB doivent être rétrocompatibles |
| **Blue / Green** | Bascule instantanée entre deux environnements complets | Double capacité temporaire et gestion des connexions/migrations |
| **Canary + Feature Flags** | Exposition à 1 % → 10 % → 100 % selon SLI | Nécessite métriques fiables et séparation claire des erreurs |

## Piloter avec les 4 métriques DORA
- **Lead Time for Changes** (commit → production), **Deployment Frequency**, **Change Failure Rate** et **MTTR** (temps de restauration).
- Ces indicateurs mesurent l'efficacité du **système socio-technique** pour lever les goulets (revues lentes, tests manuels, environnements instables), jamais pour noter individuellement les développeurs.

> **Exemple concret :** ce dépôt exécute un pipeline GitHub Actions séparant la validation sur PR (sans permission de publication) du déploiement Pages sur `main` via OIDC.""",
    ),
    (
        "security",
        "Delivery",
        "Sécurité applicative & supply chain",
        "Protéger code, identités, données et chaîne de build par défense en profondeur.",
        "security",
        ["02", "18"],
        ["api-design", "networking-web", "cicd"],
        ["engineering-atlas"],
        """## Modélisation des menaces (Threat Modeling)
Avant d'implémenter un flux critique, répondre systématiquement aux quatre questions d'Adam Shostack : *Que construit-on ? Qu'est-ce qui peut mal tourner (STRIDE) ? Que fait-on face à chaque menace ? Avons-nous vérifié nos contrôles ?*

## Les contrôles incontournables (OWASP ASVS / Top 10)
| Risque fréquent | Contre-mesure concrète |
|---|---|
| **Broken Access Control (IDOR/BOLA)** | Vérifier l'appartenance et le rôle côté serveur sur **chaque** identifiant de ressource demandé |
| **Injections (SQL, Command, LDAP)** | Requêtes paramétrées strictes, aucune concaténation de chaînes, API de processus sans shell |
| **XSS & CSRF** | Encodage contextuel automatique, CSP stricte (`script-src 'self'`), `SameSite` + jetons anti-CSRF si cookies |
| **SSRF** | Allowlist stricte d'hôtes/protocoles pour tout appel URL initié côté serveur, blocage des IP privées/metadata |
| **Mauvaise gestion des secrets** | Coffre-fort (Vault/KMS), rotation périodique, scan pré-commit et CI, zéro secret dans images Docker ou bundles front |
| **Authentification faible** | OIDC / OAuth 2.1 + PKCE, MFA sur comptes sensibles, Argon2id, limitation de débit (rate limit) sur login |

## Sécurité de la chaîne logicielle (Supply Chain)
- **Dépendances vérifiées** : utiliser lockfiles (`package-lock.json`, `pnpm-lock.yaml`, Maven BOM + hashes) et réduire les dépendances transitives inutiles.
- **SBOM & triage** : générer la nomenclature logicielle (CycloneDX/SPDX) et prioriser les correctifs selon exploitabilité réelle (fonction atteignable, exposition réseau, correctif disponible).
- **Hygiène des conteneurs** : images minimales/distroless, exécution avec utilisateur non-root, système de fichiers en lecture seule lorsque possible et scan d'image bloquant en CI.

## Réponse en production
Conserver des journaux d'audit infalsifiables sur les actions sensibles (connexions, changements de droits, exports), définir un délai maximal de remédiation par criticité de CVE et tester régulièrement la révocation d'un secret compromis.

> **Références :** [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [OWASP API Security Top 10](https://owasp.org/www-project-api-security/), [SLSA Framework](https://slsa.dev/).""",
    ),
    (
        "observability",
        "Run",
        "Observabilité, SRE & incidents",
        "Diagnostiquer les pannes inconnues par les trois signaux corrélés et des runbooks clairs.",
        "observability",
        ["05", "08", "21"],
        ["nfr", "system-design", "java-spring"],
        ["java-spring-kafka-dev-kit"],
        """## Les trois signaux complémentaires
| Signal | Question à laquelle il répond | Règle d'or |
|---|---|---|
| **Métriques** | *Y a-t-il un problème et quelle est son ampleur ?* | Séries numériques agrégées, **cardinalité bornée** (pas d'UUID en label) |
| **Traces** | *Où le temps ou l'erreur se produisent-ils dans le parcours ?* | Contexte W3C `traceparent` propagé sur HTTP, gRPC et Kafka |
| **Logs** | *Que s'est-il passé exactement sur cette requête ?* | JSON structuré UTC avec `trace_id`, niveau pertinent, **zéro PII/secret** |

```json
{"ts":"2026-06-15T09:42:11.124Z","level":"WARN","service":"orders-api","env":"prod","event":"payment_timeout","trace_id":"4bf92f3577b34da6a3ce929d0e0e4736","duration_ms":250,"attempt":1}
```

## Méthodes RED et USE
- **RED** (pour les services orientés requêtes) : **R**ate (débit), **E**rrors (taux 5xx / échecs), **D**uration (histogrammes p50/p95/p99).
- **USE** (pour les ressources d'infrastructure : CPU, RAM, pool SQL, disques) : **U**tilization, **S**aturation (files d'attente), **E**rrors.
- Ajouter quelques **métriques métier** clés (commandes finalisées, paiements refusés, retard consommateur Kafka) pour détecter les pannes silencieuses alors que le HTTP renvoie `200 OK`.

## Alerting utile et gestion d'incident
- **Alerter sur l'impact utilisateur** (budget d'erreur SLO, file bloquée, chute brutale de conversions), pas sur un symptôme technique isolé. Chaque alerte doit pointer vers un **runbook** actionnable.
- **Boucle d'incident** : 1. Mitiger/restaurer d'abord (rollback, bascule flag, redémarrage ciblé) → 2. Communiquer régulièrement aux parties prenantes → 3. Diagnostiquer la cause racine à froid → 4. Conduire un **post-mortem sans blâme** produisant des actions préventives concrètes.

> **Références :** [OpenTelemetry Docs](https://opentelemetry.io/docs/), [Google SRE Book](https://sre.google/books/).""",
    ),
    (
        "project-framing",
        "Leadership",
        "Cadrage, C4, DoR & conception technique",
        "Aligner valeur, risques, architecture C4 et critères de qualité avant d'implémenter.",
        "project-framing",
        ["16", "17", "21"],
        ["system-design", "leadership", "nfr"],
        [],
        """## Sécuriser le lancement sans bureaucratie lourde
Cadrer un projet consiste à lever les zones d'ombre coûteuses avant de figer du code : objectifs métier, exclusions explicites, dépendances externes, NFR, sécurité, conformité et coûts récurrents d'exploitation (RUN).

| Artefact léger | Ce qu'il clarifie | Quand l'exiger |
|---|---|---|
| **Note de cadrage** | Problème, valeur attendue, périmètre / hors-périmètre, jalons | Lancement d'initiative ou Epic |
| **Dossier de conception (HLD)** | Diagrammes C4, flux principaux, modèle de données, modes de panne | Nouveau service ou flux structurant |
| **ADR / IDR** | Options étudiées, décision choisie, compromis et conditions de révision | Tout choix à coût de sortie élevé |
| **Matrice de risques** | Probabilité, impact, parade technique, propriétaire | Dépendances tierces, sécurité, charge |

## Modéliser avec C4 à la bonne granularité
1. **Niveau 1 — Contexte** : utilisateurs, système étudié et systèmes externes en interaction (compréhensible par le métier).
2. **Niveau 2 — Conteneurs** : applications déployables (SPA, API, worker, base SQL, broker) et protocoles.
3. **Niveau 3 — Composants** : modules internes principaux d'un conteneur et leurs responsabilités.
4. **Niveau 4 — Code** : généré depuis le code ou réservé aux parties très complexes.

## Definition of Ready (DoR) & Definition of Done (DoD)
- **DoR** (filet de clarté, pas un mur bureaucratique) : besoin compris, critères d'acceptation testables, dépendances identifiées, NFR associés, maquettes ou contrats disponibles.
- **DoD** : code relu, tests automatisés verts, scans sécurité sans bloquant, observabilité en place, documentation et runbook à jour.

## Checklist express de Design Review
- **Nouvel appel synchrone** : contrat versionné, auth, timeout, retry/idempotence, plan dégradé si absent ?
- **Nouvelle donnée** : classification confidentialité, rétention, indexation, migration sans coupure ?
- **Nouvel événement** : schéma versionné, clé d'ordre, outbox transactionnelle, consommateur idempotent, DLQ ?
- **Nouveau service** : pourquoi un module dans le service existant ne suffit-il pas ? Qui l'opère en production ?

> **À retenir :** garder les ADR, diagrammes C4 et dossiers de conception courts et versionnés dans le dépôt au plus près du code.""",
    ),
    (
        "leadership",
        "Leadership",
        "Posture Tech Lead & arbitrages",
        "Transformer la complexité technique en décisions compréhensibles et rendre l'équipe autonome.",
        "leadership",
        ["17", "21", "22"],
        ["project-framing", "clean-code", "code-review"],
        ["tech-debt-agent-kit"],
        """## Le rôle réel du Tech Lead
Un Tech Lead n'est ni l'unique architecte qui dicte chaque ligne, ni un goulot d'étranglement qui doit approuver toutes les PR. Son rôle est d'aligner la technique sur les enjeux produit, de rendre les risques lisibles, d'élever le niveau collectif par le mentorat et de préparer la maintenabilité future.

## Arbitrer selon la réversibilité
| Type de décision | Exemples | Posture recommandée |
|---|---|---|
| **Two-Way Door** (réversible facilement) | Choix d'une lib interne isolée, découpage d'un composant, algo sous feature flag | Déléguer à l'équipe, prototyper vite, mesurer et ajuster |
| **One-Way Door** (coûteuse à changer) | Modèle de données central, contrat d'API public, protocole d'auth, découpage en services | Préparer options comparées, ADR écrit, revue collégiale, preuve par benchmark/POC |

## Prioriser et rembourser la dette technique
Pour convaincre le produit d'investir sur la dette, traduire les problèmes techniques en **impact métier mesurable** (risque de panne, ralentissement des livraisons, faille sécurité, coût cloud) avec des preuves concrètes (fichiers, incidents, lead time) plutôt qu'en jugements esthétiques.

## Rituels techniques à fort impact
- **Design Review courte (30 min)** sur les sujets à risque avant le développement, pas après l'implémentation.
- **Pairing / Mobbing ciblé** sur les sujets complexes ou pour monter en compétence un pair.
- **Partage technique (Brown Bag / Tech Talk)** pour diffuser les patterns validés et retours d'incident.
- **Post-mortems constructifs** transformant chaque panne en amélioration durable des garde-fous.

> **Piège courant :** tomber dans le « Tech Lead héroïque » qui corrige tout seul les bugs urgents la nuit au lieu de structurer tests, observabilité et autonomie de l'équipe.""",
    ),
    (
        "agentic",
        "Leadership",
        "Engineering agentique & IA maîtrisée",
        "Intégrer assistants et agents autonomes dans un processus fiable, sécurisé et vérifiable.",
        "agentic",
        ["01", "13", "22"],
        ["code-review", "security", "testing"],
        ["tech-debt-agent-kit", "mcp-server"],
        """## Passer de l'autocomplétion au workflow agentique
Utiliser efficacement des assistants ou agents de code (GitHub Copilot, agents CLI/IDE) demande la même rigueur que l'encadrement d'un développeur junior très rapide : contexte précis, périmètre borné, vérifications automatiques et relecture systématique.

## Architecture d'un environnement prêt pour les agents
- **Instructions versionnées** (`AGENTS.md`, `.github/copilot-instructions.md`) : décrivent architecture, conventions, commandes exactes de build/test et interdits (zéro secret, pas de contournement de tests).
- **Skills / Workflows spécialisés** : procédures réutilisables pour auditer la dette, générer des tests de contrat, vérifier des migrations ou préparer des revues.
- **Garde-fous d'exécution** : permissions minimales sur les outils, validation humaine obligatoire avant push, déploiement ou modification de données sensibles.

## Boucle de travail recommandée
1. **Explorer et cadrer** : identifier les fichiers exacts, contraintes et critères d'acceptation avant toute édition.
2. **Planifier par petits lots** : découper un changement complexe en incréments vérifiables indépendamment.
3. **Éditer et prouver** : exécuter réellement compilation, lint et tests sur le diff produit (ne jamais croire une affirmation non exécutée).
4. **Relire en humain** : vérifier la simplicité, la sécurité, les cas limites et l'absence de code mort ou d'abstractions inventées.

## Sécurité et limites à ne jamais franchir
- **Prompt injection indirecte** : traiter tout texte provenant d'issues, pages web, logs ou dépendances externes comme des données potentiellement hostiles.
- **Confidentialité & licences** : respecter strictement les règles d'entreprise sur les modèles autorisés et ne jamais injecter secrets ou données personnelles clients.
- **Mesure pragmatique** : évaluer l'apport réel sur le cycle complet (écriture + revue + correction des erreurs) plutôt que sur le volume brut de code produit.

> **Référence :** [Documentation GitHub Copilot](https://docs.github.com/copilot), [tech-debt-agent-kit](https://github.com/soleanos/tech-debt-agent-kit) et [mcp-server](https://github.com/soleanos/mcp-server).""",
    ),
]
