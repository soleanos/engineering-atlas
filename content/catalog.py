"""Référentiel éditorial d'Engineering Atlas.

- 8 domaines structurants (CATEGORIES)
- 22 règles d'or actionnables avec pièges courants et preuves attendues (RULES)
- 23 guides synthétiques expliqués avec rigueur et clarté (GUIDES)
"""

from __future__ import annotations

CATEGORIES: dict[str, dict[str, str]] = {
    "Fundamentals": {
        "label": "Fondamentaux informatiques",
        "short": "Fondamentaux",
        "icon": "λ",
        "desc": "Complexité algorithmique, réseau, concurrence et dimensionnement des systèmes.",
        "accent": "fundamentals",
    },
    "Architecture": {
        "label": "Architecture",
        "short": "Architecture",
        "icon": "◇",
        "desc": "Structuration du code, patrons de conception, contrats d'API et modèles de données.",
        "accent": "architecture",
    },
    "Craft": {
        "label": "Clean Code & bonnes pratiques",
        "short": "Clean Code",
        "icon": "{ }",
        "desc": "Lisibilité, principes SOLID, maîtrise de la dette technique et standards d'équipe.",
        "accent": "craft",
    },
    "Stack": {
        "label": "Stacks techniques",
        "short": "Stacks",
        "icon": "</>",
        "desc": "Pratiques éprouvées en Java / Spring Boot, Angular et passerelles GraphQL.",
        "accent": "stack",
    },
    "Quality": {
        "label": "Qualité & Tests",
        "short": "Qualité",
        "icon": "✓",
        "desc": "Stratégie de test, exigences de performance, revue de code et qualité numérique.",
        "accent": "quality",
    },
    "Delivery": {
        "label": "Livraison & Sécurité",
        "short": "Livraison",
        "icon": "↗",
        "desc": "Intégration continue, déploiement fiable et sécurité applicative de bout en bout.",
        "accent": "delivery",
    },
    "Run": {
        "label": "Exploitation & fiabilité",
        "short": "Exploitation",
        "icon": "◉",
        "desc": "Observabilité (logs, métriques, traces), fiabilité en production et gestion des incidents.",
        "accent": "run",
    },
    "Leadership": {
        "label": "Leadership & IA",
        "short": "Leadership",
        "icon": "◎",
        "desc": "Cadrage technique, décisions d'architecture, posture Tech Lead et IA encadrée.",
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
        "Vérifier la qualité au fil de l'eau, plutôt qu'en urgence avant la mise en production.",
        ["clean-code", "testing", "code-review"],
        ["engineering-atlas"],
        """## Pourquoi cette règle
Corriger un défaut sur son poste prend quelques minutes ; le corriger une fois en production coûte beaucoup plus cher et fragilise la confiance des utilisateurs. Plus la détection est précoce, plus la livraison reste sereine.

## Les bons réflexes
- Définir en équipe une *Definition of Done* (critères de finition) partagée : tests passants, code relu, sécurité vérifiée et documentation à jour.
- Automatiser en intégration continue (CI) le formatage, la compilation, les tests et l'analyse statique (SonarQube ou équivalent) dès la *Pull Request* (PR).
- Appliquer les seuils de qualité en priorité sur le **nouveau code**, afin d'améliorer l'existant sans bloquer l'équipe sur tout l'historique.
- Corriger les failles critiques avant de fusionner ; toute exception temporaire doit indiquer un responsable et une échéance.

## Les pièges à éviter
- Poursuivre un pourcentage de couverture élevé avec des tests qui ne vérifient aucun comportement réel.
- Désactiver un test gênant (`@Disabled`, `skipTests`) pour accélérer une livraison.
- Confondre propreté du code et perfectionnisme excessif au détriment du besoin métier.

> **Preuve attendue :** pipeline d'intégration continue vert sur le nouveau code, aucun défaut bloquant et revue d'un pair approuvée.""",
    ),
    (
        "02",
        "security",
        "Sécurité by design",
        "Sécurité",
        "Intégrer la protection des accès et des données dès la conception de chaque fonctionnalité.",
        ["security", "api-design", "frontend"],
        [],
        """## Pourquoi cette règle
La sécurité ne s'ajoute pas en fin de projet. Un seul contrôle d'autorisation manquant ou un secret exposé peut compromettre l'ensemble des données clients.

## Les bons réflexes
- Réaliser une analyse de menaces (méthode **STRIDE**) avant tout développement touchant l'authentification, les paiements ou les données personnelles.
- Valider les entrées côté serveur, utiliser des requêtes SQL paramétrées et vérifier sur **chaque** route que l'utilisateur a bien accès à la ressource demandée (prévention des failles IDOR / BOLA, *Broken Object Level Authorization*).
- Chiffrer les échanges réseau (TLS / HTTPS) et hacher les mots de passe avec Argon2id ou bcrypt.
- Exclure tout secret du dépôt Git (coffre-fort ou variables d'environnement) et configurer des cookies `HttpOnly`, `Secure` et `SameSite` adaptés.
- Automatiser en CI l'analyse statique de sécurité (**SAST**, *Static Application Security Testing*), le contrôle des dépendances (**SCA**, *Software Composition Analysis*) et la détection de secrets.

## Les pièges à éviter
- Masquer simplement un bouton dans l'interface sans contrôler les droits côté serveur.
- Désactiver la validation des certificats TLS en développement et propager ce réglage par erreur.
- Exposer des traces d'erreur techniques complètes (*stack traces*) à un client externe.

> **Preuve attendue :** tests d'autorisation négatifs vérifiant les refus (codes HTTP 401/403) et absence totale de secrets dans l'historique Git.""",
    ),
    (
        "03",
        "contract",
        "Définir le contrat d’API avant le code",
        "API",
        "Définir et valider le contrat d'interface avant de démarrer l'implémentation.",
        ["api-design", "graphql-bff", "testing"],
        [],
        """## Pourquoi cette règle
Lorsque le backend et le frontend développent séparément sans contrat commun, les incompatibilités apparaissent au moment de l'assemblage. Le contrat joue le rôle d'un plan d'architecte : chaque équipe avance en parallèle sur une base claire.

## Les bons réflexes
- Rédiger d'abord la spécification **OpenAPI** (ou schéma GraphQL / Protobuf) : routes, schémas, exemples, pagination et formats d'erreur.
- Faire relire ce contrat par les futurs consommateurs et fournir un serveur simulé (*mock*) pour débloquer le développement parallèle.
- Conserver les objets de transfert (**DTO**, *Data Transfer Object*) à la frontière de l'application, sans les mélanger avec le cœur métier.
- Automatiser le contrôle syntaxique du contrat et les tests de conformité en CI.

## Les pièges à éviter
- Exposer directement les entités de base de données (`@Entity`) dans les réponses JSON de l'API.
- Omettre de spécifier les cas d'erreur (`400`, `404`, `409`) ou les limites de pagination.
- Modifier un champ dans le code sans actualiser le contrat partagé.

> **Preuve attendue :** spécification OpenAPI ou GraphQL versionnée, relue par les consommateurs et vérifiée par des tests de contrat.""",
    ),
    (
        "04",
        "versioning",
        "Compatibilité et versioning",
        "API",
        "Faire évoluer les contrats d'API sans interrompre les clients déjà déployés.",
        ["api-design", "data", "graphql-bff"],
        [],
        """## Pourquoi cette règle
Renommer un champ ou le rendre obligatoire côté serveur peut provoquer une panne immédiate chez une application mobile ou un partenaire utilisant encore une version précédente.

## Les bons réflexes
- Privilégier les évolutions additives : ajouter un champ optionnel en réponse reste généralement sûr, alors qu'en supprimer un ou changer son type crée une rupture.
- Distinguer la version du contrat d'API (`/v1/orders`) du numéro de version du logiciel (**SemVer**, *Semantic Versioning* : `MAJEUR.MINEUR.CORRECTIF`).
- Anticiper qu'une nouvelle valeur ajoutée dans une énumération (`enum`) peut perturber un client strict.
- Planifier les dépréciations avec préavis (en-têtes HTTP `Deprecation` et `Sunset`), mesurer l'usage réel des anciennes routes et accompagner la migration.

## Les pièges à éviter
- Modifier silencieusement la signification d'un champ existant (par exemple passer d'euros à centimes).
- Maintenir de nombreuses versions parallèles sans date de fin de support.

> **Preuve attendue :** comparaison automatique OpenAPI en CI signalant toute rupture, et plan de migration documenté si nécessaire.""",
    ),
    (
        "05",
        "health",
        "Endpoints techniques maîtrisés",
        "Run",
        "Fournir des sondes de santé fiables à l'infrastructure sans exposer les détails internes.",
        ["observability", "java-spring", "security"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Un orchestrateur (comme Kubernetes) ou un répartiteur de charge doit savoir si un processus est actif et prêt à recevoir du trafic. Des sondes mal configurées provoquent des redémarrages en chaîne ou des fuites d'informations sensibles.

## Les bons réflexes
- Distinguer la sonde **liveness** (le processus tourne sans blocage interne), **readiness** (le service est prêt à traiter des requêtes) et **startup** (pour les démarrages lents).
- Éviter de faire échouer la *liveness* lorsqu'une dépendance externe répond lentement : redémarrer le service ne résoudra pas la panne du voisin.
- Restreindre les endpoints d'administration (`/actuator`, `/metrics`, `/env`) à un réseau privé ou à un port de gestion dédié.
- Borner la cardinalité des métriques Prometheus : ne jamais utiliser d'identifiant utilisateur ou de trace en étiquette (*label*).

## Les pièges à éviter
- Laisser `/actuator/env` ou `/heapdump` accessibles publiquement.
- Renvoyer un statut prêt sur la *readiness* avant que le pool de connexions SQL soit opérationnel.

> **Preuve attendue :** accès anonyme bloqué sur les routes d'administration et validation des sondes en environnement cible.""",
    ),
    (
        "06",
        "flags",
        "Feature flags gouvernés",
        "Delivery",
        "Dissocier le déploiement du code de son activation pour les utilisateurs.",
        ["cicd", "testing", "system-design"],
        [],
        """## Pourquoi cette règle
Déployer une fonctionnalité majeure d'un seul bloc comporte des risques. Un *feature flag* (interrupteur logiciel) permet de livrer le code en production à l'état éteint, de l'ouvrir progressivement, puis de le désactiver instantanément en cas d'anomalie.

## Les bons réflexes
- Associer à chaque flag un propriétaire, une valeur de repli sûre si le gestionnaire de flags est indisponible, et une date de retrait prévue.
- Encapsuler le fournisseur de flags derrière une interface interne (par exemple le standard **OpenFeature**) pour ne pas coupler le domaine métier à un outil tiers.
- Tester en CI les deux états : fonctionnalité activée **et** désactivée.
- Supprimer les flags temporaires une fois le déploiement généralisé, afin d'alléger le code.

## Les pièges à éviter
- S'appuyer sur un flag côté navigateur pour protéger une fonctionnalité payante ou restreinte (le contrôle d'accès doit rester côté serveur).
- Accumuler d'anciens flags périmés dans des conditions imbriquées.

> **Preuve attendue :** tests automatisés couvrant les états activé/désactivé et tâche planifiée de nettoyage du flag.""",
    ),
    (
        "07",
        "database",
        "Migrations de base versionnées",
        "Data",
        "Faire évoluer les schémas SQL de manière reproductible, sûre et sans coupure.",
        ["data", "java-spring", "cicd"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Modifier une table en production sans précaution peut verrouiller les écritures pendant plusieurs minutes ou provoquer des erreurs sur l'ancienne version de l'application encore active durant un déploiement.

## Les bons réflexes
- Versionner chaque évolution SQL dans Git via **Flyway** ou **Liquibase** ; ne jamais modifier un script déjà exécuté sur un environnement partagé.
- Appliquer la démarche en trois temps (**Expand → Migrate → Contract**) pour tout changement incompatible (renommage de colonne, contrainte `NOT NULL`), afin que les versions N et N+1 cohabitent.
- Évaluer la durée et les verrous sur une volumétrie représentative avant la mise en production.
- Prévoir une correction en avant (*roll-forward*) lorsqu'un retour arrière risquerait de détruire des données récentes.

## Les pièges à éviter
- Laisser l'ORM (*Object-Relational Mapping*, ex. Hibernate `ddl-auto: update`) modifier automatiquement les tables en production.
- Exécuter une migration lourde simultanément depuis plusieurs instances au démarrage.

> **Preuve attendue :** migration testée depuis la version précédente sur un volume représentatif et procédure de sauvegarde vérifiée.""",
    ),
    (
        "08",
        "logs",
        "Logs structurés et utiles",
        "Run",
        "Produire des journaux exploitables par machine et corrélables d'un service à l'autre.",
        ["observability", "security", "java-spring"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Lors d'un incident en production, analyser des lignes de texte brut dispersées ralentit considérablement le diagnostic. Des journaux structurés en JSON dotés d'un identifiant de suivi (`trace_id`) permettent de reconstituer instantanément le parcours complet d'une requête.

## Les bons réflexes
- Émettre des logs JSON incluant : horodatage UTC, niveau (`INFO`, `WARN`, `ERROR`), nom du service, événement clair et `trace_id`.
- Propager le contexte de trace (standard **W3C Trace Context**) entre appels HTTP et messages asynchrones.
- Journaliser une exception une seule fois à la frontière où elle est traitée, afin d'éviter la duplication sur toute la pile d'appels.
- Exclure ou masquer systématiquement mots de passe, jetons, données bancaires et informations personnelles identifiables (**PII**, *Personally Identifiable Information*).

## Les pièges à éviter
- Utiliser `System.out.println` ou journaliser l'intégralité des corps de requêtes au niveau `INFO`.
- Émettre un niveau `ERROR` pour des refus métier attendus (ex. ressource introuvable 404).

> **Preuve attendue :** démonstration de suivi d'un flux complet via son `trace_id`, sans aucune donnée sensible exposée.""",
    ),
    (
        "09",
        "java",
        "Backend Java maîtrisé",
        "Code",
        "Préserver la logique métier de tout couplage excessif au framework et au stockage.",
        ["java-spring", "clean-architecture", "clean-code"],
        ["java-spring-kafka-dev-kit", "java-springboot-pom-parent"],
        """## Pourquoi cette règle
Lorsque les règles métier sont mêlées aux contrôleurs HTTP et aux annotations JPA (*Jakarta Persistence*), chaque test unitaire exige de démarrer tout le contexte Spring et une base de données.

## Les bons réflexes
- Limiter le contrôleur à la validation des entrées, à l'appel du cas d'usage et à la traduction HTTP.
- Injecter les dépendances par **constructeur** (avec des champs `final`) et garantir l'absence d'état mutable dans les beans singleton.
- Définir les frontières `@Transactional` autour des cas d'usage sur une durée courte, sans jamais inclure d'appels HTTP externes à l'intérieur.
- Encadrer chaque client externe par des délais maximaux (*timeouts*) et des tests de contrat.

## Les pièges à éviter
- Appeler une méthode `@Transactional` au sein de la même classe via `this.maMethode()` : le proxy Spring est contourné et la transaction ne s'ouvre pas.
- Exposer directement les entités `@Entity` comme payloads de réponse REST.

> **Preuve attendue :** tests unitaires métier exécutés sans contexte Spring (en moins d'une seconde) et tests d'intégration réels sur les adaptateurs.""",
    ),
    (
        "10",
        "angular",
        "Frontend Angular maintenable",
        "Code",
        "Concevoir des interfaces rapides, modulaires, accessibles au clavier et sécurisées par le serveur.",
        ["frontend", "api-design", "digital-quality"],
        ["learning-arena"],
        """## Pourquoi cette règle
Une application frontend devient difficile à maintenir lorsque l'état global est opaque, que les écrans négligent les cas d'erreur et que la taille des bundles ralentit l'affichage.

## Les bons réflexes
- Organiser le code par domaine fonctionnel (`features/orders`) avec des composants ciblés, TypeScript en mode `strict`, la détection `OnPush` et les *Signals*.
- Utiliser le chargement différé des routes (*lazy loading*), surveiller les budgets de taille en CI et optimiser les médias.
- Prévoir systématiquement les quatre états de toute vue : chargement, vide, erreur explicite et succès, tout en prévenant les doubles soumissions.
- Assurer la navigation complète au clavier, un contraste suffisant et des balises HTML sémantiques.

## Les pièges à éviter
- Placer une clé secrète dans `environment.ts` : tout code envoyé au navigateur est public.
- Oublier de libérer les abonnements RxJS (`takeUntilDestroyed`) ou d'annuler les requêtes obsolètes (`switchMap`).

> **Preuve attendue :** build respectant les budgets de bundle, tests des parcours critiques et validation au clavier.""",
    ),
    (
        "11",
        "graphql",
        "Passerelles d’API et GraphQL responsables",
        "API",
        "Composer les données pour un canal client sans dupliquer les règles métier.",
        ["graphql-bff", "api-design", "security"],
        [],
        """## Pourquoi cette règle
Un **BFF** (*Backend for Frontend*, une passerelle dédiée à une interface Web ou Mobile) ou GraphQL évite au client de multiplier les appels réseau. Sans garde-fous, une requête imbriquée peut toutefois surcharger les bases de données.

## Les bons réflexes
- Conserver les règles métier et validations critiques dans les services propriétaires ; limiter le BFF à l'agrégation et à l'adaptation de format.
- Plafonner la profondeur et le coût des requêtes GraphQL pour bloquer les requêtes abusives.
- Regrouper les chargements liés grâce à **DataLoader** afin d'éviter le problème **N+1** (une requête pour N commandes suivie de N requêtes individuelles).
- Contrôler les autorisations au niveau des champs sensibles et gérer les réponses mixtes contenant simultanément `data` et `errors`.

## Les pièges à éviter
- Déployer une fédération GraphQL distribuée pour un simple besoin d'agrégation entre deux API REST.
- Supprimer un champ existant sans passer par l'annotation `@deprecated` et le suivi des usages.

> **Preuve attendue :** limitation de profondeur activée, tests d'autorisation par champ et contrôle de non-régression du schéma en CI.""",
    ),
    (
        "12",
        "simplicity",
        "Simplicité et cohésion",
        "Code",
        "Privilégier la solution la plus lisible qui répond au besoin réel avant d'abstraire.",
        ["clean-code", "patterns", "clean-architecture"],
        ["tech-debt-agent-kit"],
        """## Pourquoi cette règle
Une sur-ingénierie prématurée et des couches d'abstraction vides ralentissent la compréhension et compliquent chaque évolution. Le meilleur code est celui qu'un pair comprend immédiatement à la lecture.

## Les bons réflexes
- Appliquer **KISS** (*Keep It Simple, Stupid* — rester simple) et **YAGNI** (*You Aren't Gonna Need It* — ne coder que le besoin avéré). Attendre trois cas concrets similaires avant de généraliser une abstraction.
- Regrouper ce qui évolue pour une même raison (forte cohésion) et découpler ce qui est indépendant (faible couplage).
- Nommer classes, fonctions et variables selon le vocabulaire exact du domaine métier.
- Préférer la composition à des hiérarchies d'héritage profondes.

## Les pièges à éviter
- Créer systématiquement une paire `Interface` + `Impl` pour une classe qui n'aura qu'une seule implémentation.
- Découper un service en microservices ou introduire un broker de messages lorsque de simples modules internes suffisent.

> **Preuve attendue :** revue de code confirmant un flux lisible, localisé et dépourvu d'indirections superflues.""",
    ),
    (
        "13",
        "testing",
        "Tests orientés risques",
        "Qualité",
        "Vérifier les comportements critiques et les scénarios d'échec plutôt qu'un simple taux de couverture.",
        ["testing", "nfr", "algorithms-structures"],
        ["java-spring-kafka-dev-kit"],
        """## Pourquoi cette règle
Une suite de tests lente, instable ou reposant sur des mocks excessifs finit ignorée par l'équipe et laisse passer les régressions aux frontières techniques (requêtes SQL, sérialisation, droits).

## Les bons réflexes
- Investir en priorité sur des tests d'intégration réalistes (par exemple avec **Testcontainers** et une vraie base SQL), complétés par des tests unitaires rapides et quelques parcours de bout en bout (**E2E**, *End-to-End*) critiques.
- Structurer les scénarios selon *Étant donné / Quand / Alors* (*Given / When / Then*) pour couvrir cas nominaux, bornes, refus métier, concurrence et erreurs réseau.
- Utiliser des jeux de données déterministes et corriger immédiatement tout test instable (*flaky*).
- Évaluer la pertinence des assertions sur le cœur métier avec du *mutation testing* (ex. PIT).

## Les pièges à éviter
- Mocker la couche d'accès aux données au point de valider un test alors que la requête SQL réelle est erronée.
- Déplacer vers des tests E2E lents des règles qu'un test unitaire vérifie en quelques millisecondes.

> **Preuve attendue :** stratégie de test corrélée aux risques du produit, zéro test instable et exécution reproductible en CI.""",
    ),
    (
        "14",
        "resilience",
        "Résilience explicite",
        "Architecture",
        "Concevoir chaque intégration en supposant que le réseau ou une dépendance finira par faillir.",
        ["system-design", "networking-web", "observability"],
        [],
        """## Pourquoi cette règle
Un appel réseau dépourvu de délai maximal (*timeout*) vers un service ralenti bloque les fils d'exécution un à un, jusqu'à provoquer une panne en cascade sur toute la plateforme.

## Les bons réflexes
- Fixer un **timeout** explicite sur chaque appel HTTP, SQL ou cache.
- N'autoriser les nouvelles tentatives (**retry**) que sur des erreurs transitoires et des opérations sûres ou idempotentes, avec attente croissante et délai aléatoire (*exponential backoff + jitter*).
- Mettre en place un **Circuit Breaker** (analogue à un disjoncteur électrique : après plusieurs échecs consécutifs, les appels sont coupés brièvement pour laisser le service voisin récupérer).
- Isoler les ressources par **Bulkhead** (analogue aux compartiments étanches d'un navire : la saturation d'un partenaire n'affecte pas les autres flux).

## Les pièges à éviter
- Conserver les timeouts infinis ou par défaut très élevés d'un client HTTP.
- Multiplier les retries à chaque étage d'appel (3 × 3 × 3 = 27 fois la charge sur un service déjà dégradé).

> **Preuve attendue :** timeouts et politiques de retry audités, et tests validant le comportement dégradé en cas de panne.""",
    ),
    (
        "15",
        "delivery",
        "Un seul artefact de la recette à la production",
        "Delivery",
        "Construire un artefact unique et immuable, puis promouvoir exactement le même jusqu'en production.",
        ["cicd", "conventions", "security"],
        ["java-springboot-pom-parent", "engineering-atlas"],
        """## Pourquoi cette règle
Recompiler le code pour la qualification puis à nouveau pour la production expose à des divergences de dépendances ou de configuration : l'artefact déployé n'est plus exactement celui qui a été testé.

## Les bons réflexes
- Générer un artefact unique (image conteneur ou JAR) identifié par son empreinte `sha256`, et promouvoir ce même artefact d'un environnement à l'autre.
- Externaliser 100 % de la configuration par environnement via des variables injectées au démarrage.
- Protéger la branche `main`, appliquer le moindre privilège sur les pipelines et épingler les actions tierces sur leur hash de commit.
- Préparer une procédure de retour arrière (*rollback*) compatible avec le schéma de base de données.

## Les pièges à éviter
- Relancer un téléchargement non verrouillé de dépendances à chaque étape de déploiement.
- Exposer les secrets de production aux *Pull Requests* provenant de forks externes.

> **Preuve attendue :** traçabilité complète du commit au digest déployé en production et procédure de retour arrière testée.""",
    ),
    (
        "16",
        "nfr",
        "Exigences non fonctionnelles mesurables",
        "Qualité",
        "Traduire les objectifs de rapidité et de disponibilité en seuils chiffrés et vérifiables.",
        ["nfr", "testing", "observability"],
        [],
        """## Pourquoi cette règle
Formuler qu'un service doit être « rapide et toujours disponible » ne permet ni de dimensionner l'architecture, ni de vérifier objectivement sa conformité avant la mise en service.

## Les bons réflexes
- Préciser pour chaque **NFR** (*Non-Functional Requirement*, exigence non fonctionnelle) : le parcours concerné, la charge attendue, le seuil cible et la méthode de mesure.
- Suivre les percentiles **p95 et p99** (les 5 % ou 1 % de requêtes les plus lentes) plutôt que la moyenne seule, qui masque les pics de latence.
- Distinguer **SLI** (*Service Level Indicator*, la mesure réelle), **SLO** (*Objective*, la cible interne) et **SLA** (*Agreement*, l'engagement contractuel).
- Valider ces objectifs conjointement avec le produit et les équipes d'exploitation.

## Les pièges à éviter
- Fixer un objectif de 99,999 % sans évaluer le coût d'une architecture active-active multi-régions ni l'astreinte associée.
- Mesurer les temps de réponse uniquement sur un poste local avec quelques lignes en base.

> **Preuve attendue :** catalogue NFR chiffré, tableaux de bord SLI/SLO en place et rapport de test de charge représentatif.""",
    ),
    (
        "17",
        "decisions",
        "Décisions techniques traçables",
        "Leadership",
        "Documenter le contexte et les compromis d'un choix structurant plutôt que sa seule conclusion.",
        ["project-framing", "leadership", "clean-architecture"],
        ["engineering-atlas"],
        """## Pourquoi cette règle
Six mois après une décision d'architecture, l'équipe oublie souvent les contraintes qui l'ont motivée. Sans trace écrite concise, les mêmes débats ressurgissent ou des invariants critiques sont remis en cause par mégarde.

## Les bons réflexes
- Rédiger un **ADR** (*Architecture Decision Record*) court dans le dépôt Git pour chaque choix structurant : contexte, options étudiées, décision retenue et conséquences assumées.
- Compléter si besoin par des schémas **C4** ou de séquence pour clarifier les flux entre composants.
- Faire relire par les pairs concernés et conserver l'historique des anciens ADR en indiquant simplement leur remplacement.

## Les pièges à éviter
- Rédiger des spécifications de plusieurs dizaines de pages jamais mises à jour après le premier mois.
- Prendre une décision engageante uniquement à l'oral ou dans une discussion éphémère.

> **Preuve attendue :** ADR synthétique versionné dans Git, relu par l'équipe et compréhensible par un nouvel arrivant.""",
    ),
    (
        "18",
        "dependencies",
        "Dépendances et chaîne logicielle",
        "Sécurité",
        "Considérer chaque bibliothèque tierce comme un engagement de maintenance et une surface d'exposition.",
        ["security", "cicd", "code-review"],
        ["java-springboot-pom-parent"],
        """## Pourquoi cette règle
Importer une dépendance est rapide, mais une bibliothèque abandonnée ou compromise expose votre application à des failles de sécurité et bloque les montées de version du langage ou du framework.

## Les bons réflexes
- Évaluer avant tout ajout : utilité réelle, activité des mainteneurs, licence compatible et volume de dépendances transitives.
- Figer les versions exactes (lockfiles ou Maven **BOM**, *Bill of Materials*) et produire un inventaire logiciel (**SBOM**, *Software Bill of Materials*).
- Automatiser les mises à jour via Dependabot ou Renovate, validées par la suite de tests.
- Prioriser les correctifs de vulnérabilités (**CVE**, *Common Vulnerabilities and Exposures*) selon l'exposition et l'exploitabilité réelles.

## Les pièges à éviter
- Importer une bibliothèque volumineuse pour une fonction utilitaire triviale.
- Accumuler plusieurs versions majeures de retard jusqu'à rendre toute migration périlleuse.

> **Preuve attendue :** lockfile ou BOM à jour, SBOM générée en CI et cycle régulier de mises à jour testées.""",
    ),
    (
        "19",
        "privacy",
        "Données et confidentialité",
        "Data",
        "Limiter la collecte au strict nécessaire et encadrer le cycle de vie des données personnelles.",
        ["data", "security", "digital-quality"],
        [],
        """## Pourquoi cette règle
Conserver des données personnelles sans finalité précise ni durée de purge accroît les risques réglementaires, l'impact d'une fuite éventuelle et les coûts de stockage.

## Les bons réflexes
- Classifier les données dès la conception : publiques, internes ou personnelles/sensibles.
- Minimiser les champs collectés, définir une durée de rétention et automatiser la suppression ou l'anonymisation.
- Ne **jamais** copier une base de production non anonymisée vers un environnement de test ou un poste local.
- Vérifier que l'effacement d'un compte se propage également aux caches et index de recherche associés.

## Les pièges à éviter
- Conserver durablement dans les journaux ou tables des adresses email et IP sans nécessité métier.
- Reproduire une anomalie à l'aide d'un export brut de données réelles de production.

> **Preuve attendue :** cartographie des données avec durées de conservation et jeux de test entièrement synthétiques.""",
    ),
    (
        "20",
        "accessibility",
        "Accessibilité et sobriété",
        "Qualité",
        "Concevoir des interfaces utilisables par tous et légères en ressources réseau et calcul.",
        ["frontend", "digital-quality", "nfr"],
        ["engineering-atlas"],
        """## Pourquoi cette règle
L'accessibilité permet aux personnes en situation de handicap d'utiliser le produit (clavier, lecteur d'écran) tout en améliorant l'ergonomie générale ; la sobriété garantit une expérience fluide même sur réseau mobile contraint ou appareil modeste.

## Les bons réflexes
- Privilégier les balises HTML sémantiques natives (`<button>`, `<nav>`, `<label>`) avant les attributs ARIA, assurer des contrastes conformes **WCAG AA** et maintenir un focus clavier visible.
- Compléter les audits automatiques (Lighthouse, axe) par des tests manuels de parcours au clavier.
- Compresser les images, différer le chargement des ressources secondaires et supprimer les scripts tiers superflus.

## Les pièges à éviter
- Simuler des boutons cliquables avec des balises `<div>` inaccessibles au clavier.
- Considérer un score Lighthouse élevé comme une garantie suffisante d'accessibilité réelle.

> **Preuve attendue :** parcours critiques vérifiés au clavier, zéro erreur d'accessibilité bloquante et budget de poids respecté.""",
    ),
    (
        "21",
        "ownership",
        "Responsabilité jusqu’à l’exploitation",
        "Leadership",
        "L'équipe qui conçoit et développe le service assume également son bon fonctionnement en production.",
        ["observability", "leadership", "project-framing"],
        [],
        """## Pourquoi cette règle
Selon le principe *« You build it, you run it »*, responsabiliser l'équipe jusqu'à la production incite naturellement à concevoir des journaux clairs, des alertes pertinentes et des déploiements sûrs.

## Les bons réflexes
- Vérifier avant l'ouverture en production : responsable identifié, tableaux de bord, alertes ciblées et **runbook** (procédure opérationnelle de diagnostic et de reprise).
- Déclencher des alertes uniquement sur des symptômes impactant l'utilisateur (erreurs, latence SLO), et non sur des variations techniques sans conséquence.
- Conduire après chaque incident un **post-mortem sans blâme**, focalisé sur le renforcement des garde-fous techniques.

## Les pièges à éviter
- Mettre en service une application sans procédure documentée de diagnostic ni de retour arrière.
- Générer un flux continu d'alertes non exploitables conduisant à les ignorer (*alert fatigue*).

> **Preuve attendue :** runbook validé, alertes reliées aux SLO et revue de mise en service approuvée.""",
    ),
    (
        "22",
        "ai",
        "IA et agents sous contrôle",
        "Leadership",
        "Utiliser l'IA comme un accélérateur sous supervision humaine et preuves vérifiées.",
        ["agentic", "code-review", "security"],
        ["tech-debt-agent-kit", "mcp-server"],
        """## Pourquoi cette règle
Un assistant ou un agent de code accélère l'exploration et la rédaction, mais peut introduire des hallucinations subtiles, des failles de sécurité ou une complexité superflue. L'ingénieur demeure responsable du résultat livré.

## Les bons réflexes
- Encadrer les agents par des instructions versionnées dans le dépôt (conventions, commandes de validation, règles de sécurité).
- Appliquer le moindre privilège : aucun accès non contrôlé aux secrets ni aux environnements de production.
- Traiter tout contenu externe lu par un agent (tickets, pages web, journaux) comme non fiable face au risque d'injection d'instructions (*prompt injection*).
- Exiger des preuves concrètes pour toute modification : diff relu ligne à ligne et suite de tests réellement exécutée.

## Les pièges à éviter
- Fusionner une contribution générée par IA sans en maîtriser le fonctionnement ni les cas limites.
- Transmettre des données clients ou des clés secrètes dans un outil non approuvé.

> **Preuve attendue :** instructions versionnées, tests exécutés sur les changements produits et validation humaine explicite.""",
    ),
]

# (slug, category, title, summary, diagram, related_rules, related_guides, related_repos, body)
GUIDES = [
    (
        "algorithms-structures",
        "Fundamentals",
        "Algorithmique & structures de données",
        "Choisir la bonne structure de données et anticiper les coûts temps et mémoire à grande échelle.",
        "algorithms-structures",
        ["12", "13"],
        ["system-design", "data", "java-spring"],
        [],
        """## Anticiper la montée en charge avec Big-O
Un traitement instantané sur 50 éléments en test peut saturer un serveur face à 50 000 éléments en production. La notation **Big-O** décrit comment le nombre d'opérations évolue lorsque la taille d'entrée (`n`) augmente.

| Complexité | Signification | Pour `n = 10 000` | Exemple courant |
|---|---|---|---|
| `O(1)` | Temps constant | 1 op | Accès par index dans un tableau ou une `HashMap` |
| `O(log n)` | Division par deux à chaque étape | ~14 ops | Recherche binaire, index SQL B-Tree |
| `O(n)` | Parcours linéaire | 10 000 ops | Parcours simple d'une liste du début à la fin |
| `O(n log n)` | Tri efficace | ~133 000 ops | `Arrays.sort()` / tri standard |
| `O(n²)` | Quadratique | 100 000 000 ops | Boucles imbriquées — **risque critique sur gros volumes** |

> **Piège courant :** appeler `list.contains(x)` à l'intérieur d'une boucle sur une autre liste crée une complexité cachée en `O(n × m)`. Pré-indexer les identifiants dans un `Set` ramène le coût total à `O(n + m)`.

## Choisir la structure adaptée
| Structure | Atout principal | Limite à connaître | Cas d'usage type |
|---|---|---|---|
| `ArrayList` / Tableau | Mémoire contiguë très favorable au cache CPU | Insertion au milieu en `O(n)` | Listes standards, parcours séquentiels |
| `HashMap` / `HashSet` | Recherche et ajout en `O(1)` en moyenne | Pas d'ordre garanti, surcoût mémoire | Déduplication, comptages, jointures en mémoire |
| `TreeMap` / B-Tree | Clés maintenues triées (`O(log n)`) | Plus lent qu'une table de hachage | Classements, requêtes par intervalle |
| Tas (`PriorityQueue`) | Accès immédiat au min/max (`O(1)`) | Pas de recherche arbitraire | Extraction Top-K, files prioritaires |
| File (`ArrayDeque`) | Ajout/retrait aux extrémités en `O(1)` | Taille à borner explicitement | Tampons bornés, parcours en largeur (BFS) |
| Graphe | Modélise des relations libres (N-N) | Gérer les cycles lors des parcours | Dépendances, routage, hiérarchies |

## Cinq techniques à fort impact
- **Indexation préalable** : remplacer les recherches répétées dans une liste par une consultation `Map` ou `Set`.
- **Deux pointeurs et fenêtre glissante** : traiter une série ordonnée ou un sous-tableau en un seul passage `O(n)` et `O(1)` mémoire.
- **Recherche binaire (dichotomie)** : diviser l'espace de recherche par deux dès que les données sont triées ou monotones.
- **BFS vs DFS** : parcours en largeur (**BFS**, *Breadth-First Search*) pour le plus court chemin ; parcours en profondeur (**DFS**, *Depth-First Search*) pour explorer un arbre ou détecter un cycle.
- **Mémoïsation** : mettre en cache les résultats de sous-problèmes déjà résolus afin d'éviter les recalculs redondants.

## Exemple : joindre deux collections en O(n + m)
```java
// Évite O(n * m) via list.stream().anyMatch(...) dans une boucle
Set<CustomerId> activeIds = activeCustomers.stream()
    .map(Customer::id)
    .collect(Collectors.toSet());

List<Order> eligibleOrders = orders.stream()
    .filter(order -> activeIds.contains(order.customerId()))
    .toList();
```

## Mémoire et localité du cache processeur
Un `ArrayList` stocke ses références en bloc continu, ce qui permet au processeur de précharger les données efficacement, contrairement à une `LinkedList` dont les nœuds sont dispersés en mémoire. Sur de très grands ensembles, privilégier le traitement par flux (*streaming*) et la pagination par curseur plutôt que le chargement intégral en mémoire vive.

> **À retenir :** borner systématiquement la taille des caches et des files en mémoire, puis mesurer sur des jeux de données réalistes avant toute micro-optimisation.""",
    ),
    (
        "networking-web",
        "Fundamentals",
        "Réseau, protocoles web & HTTP",
        "Maîtriser chaque étape du trajet d'une requête entre le navigateur et le serveur.",
        "networking-web",
        ["02", "03", "14"],
        ["system-design", "api-design", "security"],
        [],
        """## Le parcours d'une requête HTTPS
Avant même d'exécuter une ligne de code applicatif, une requête HTTP franchit quatre étapes réseau :

1. **DNS** (*Domain Name System*) : traduit le nom de domaine en adresse IP, puis conserve le résultat en cache pendant la durée du **TTL** (*Time To Live*).
2. **TCP (poignée de main en 3 temps)** : échange `SYN → SYN-ACK → ACK` pour ouvrir la connexion (1 aller-retour réseau). Réutiliser les connexions via **Keep-Alive** évite de payer ce délai à chaque appel.
3. **TLS 1.3** (*Transport Layer Security*) : valide le certificat du serveur et négocie le chiffrement en 1 seul aller-retour réseau.
4. **HTTP** : transmet la requête, négocie la compression (`br` / `gzip`) et exploite les règles de cache.

## HTTP/1.1 vs HTTP/2 vs HTTP/3
| Protocole | Transport | Apport principal | Point de vigilance |
|---|---|---|---|
| **HTTP/1.1** | TCP | Simple et universel | Traitement séquentiel par connexion ; limite à ~6 connexions par domaine |
| **HTTP/2** | TCP | Multiplexage de plusieurs requêtes sur une seule connexion | Un paquet TCP perdu ralentit l'ensemble du flux (*Head-of-Line blocking*) |
| **HTTP/3** | QUIC (UDP) | Flux indépendants et reconnexion rapide sur réseau mobile | Certains pare-feux d'entreprise restreignent encore le trafic UDP |

## Configurer efficacement le cache HTTP
Le cache le plus performant est celui qui évite d'interroger votre serveur d'origine :
```http
Cache-Control: public, max-age=31536000, immutable
```
- **Ressources statiques versionnées par hash** (`app.8f1c2.js`) : cache d'un an avec `immutable`. Toute mise à jour modifie le nom du fichier.
- **Réponses publiques peu volatiles** : `max-age=60, stale-while-revalidate=300`, ou validation conditionnelle via `ETag` (`304 Not Modified`).
- **Données privées ou sensibles** : `Cache-Control: no-store` afin d'interdire tout stockage intermédiaire sur un proxy ou **CDN** (*Content Delivery Network*).

## Load Balancer, Reverse Proxy et CORS
- **Load Balancer L4 vs L7** : le niveau 4 (L4) répartit le trafic par adresse IP et port TCP avec une latence minimale ; le niveau 7 (L7) inspecte le protocole HTTP (chemin, en-têtes) pour router, limiter le débit ou déployer en canary.
- **Reverse proxy (Nginx, Envoy)** : protège les serveurs applicatifs contre les clients très lents, termine le chiffrement TLS et gère la compression.
- **CORS** (*Cross-Origin Resource Sharing*) : mécanisme de sécurité **appliqué par le navigateur** pour encadrer les appels entre domaines distincts. Ne jamais associer `Access-Control-Allow-Origin: *` avec `Access-Control-Allow-Credentials: true`.

> **Piège courant :** omettre de définir des délais maximaux de lecture et d'écriture sur le reverse proxy ou les clients HTTP : une connexion mobile interrompue peut alors immobiliser des ressources serveur inutilement.""",
    ),
    (
        "concurrency",
        "Fundamentals",
        "Concurrence, parallélisme & asynchrone",
        "Orchestrer des traitements simultanés sans race conditions, deadlocks ni saturation mémoire.",
        "concurrency",
        ["09", "14"],
        ["system-design", "java-spring", "data"],
        ["java-spring-kafka-dev-kit"],
        """## Concurrence vs Parallélisme
- **Concurrence** : organiser plusieurs tâches qui progressent de manière entrelacée (comme un chef cuisinier qui lance une cuisson, prépare un ingrédient pendant l'attente, puis passe au dressage).
- **Parallélisme** : exécuter physiquement plusieurs tâches au même instant sur plusieurs cœurs processeur (plusieurs cuisiniers travaillant côte à côte).

Les services web passent la majeure partie de leur temps à attendre des entrées/sorties (**I/O** : requêtes SQL, appels HTTP). Le choix du modèle d'exécution conditionne directement la tenue sous charge.

## Comparatif des modèles d'exécution
| Modèle | Principe | Point fort | Vigilance |
|---|---|---|---|
| **Thread par requête** | 1 requête = 1 thread du système (~1 Mo RAM) | Modèle impératif simple à déboguer | Saturation mémoire rapide si les appels I/O sont lents |
| **Event Loop** (Node, WebFlux) | 1 thread non-bloquant traite les événements | Supporte des milliers de connexions I/O simultanées | Un calcul CPU lourd bloque tous les utilisateurs |
| **Virtual Threads** (Java 21+) | Milliers de threads légers portés par peu de threads OS | Code impératif lisible et forte capacité I/O | Risque de saturer la base SQL en aval sans garde-fou (`Semaphore`) |

## Quatre défauts classiques et leurs parades
- **Race condition (situation de compétition)** : deux threads lisent un solde de 100 €, retirent chacun 20 € et écrivent 80 € au lieu de 60 €. *Parade* : privilégier les objets immuables ou les mises à jour atomiques en base (`UPDATE ... WHERE version = ?`).
- **Deadlock (interblocage)** : le thread A détient le verrou 1 et attend le verrou 2, tandis que B détient le verrou 2 et attend le verrou 1. *Parade* : toujours acquérir les verrous dans un ordre fixe, avec un délai maximal (`tryLock`).
- **Famine de threads (*starvation*)** : des tâches appelantes et appelées se partagent un même pool réduit et s'attendent mutuellement. *Parade* : isoler les pools par dépendance (pattern **Bulkhead**).
- **Pool déséquilibré** : configurer 1 000 threads Web face à un pool PostgreSQL limité à 20 connexions ne fait qu'accumuler des requêtes en attente.

## Backpressure : réguler quand la charge dépasse la capacité
Empiler des tâches sans limite dans une file en mémoire conduit inévitablement à un dépassement mémoire (`OutOfMemoryError`).
```java
// File bornée : au-delà de 200 tâches en attente, on rejette rapidement
ExecutorService workers = new ThreadPoolExecutor(
    4, 8, 60L, TimeUnit.SECONDS,
    new ArrayBlockingQueue<>(200),
    new ThreadPoolExecutor.AbortPolicy()
);
```
- Utiliser des **files bornées** et renvoyer rapidement un code `429` ou `503` (*Backpressure*, contre-pression) plutôt que laisser toutes les requêtes expirer après 30 secondes.
- Propager explicitement l'annulation et le contexte de trace (`trace_id`) aux sous-tâches parallèles.

> **À retenir :** réduire au maximum l'état partagé modifiable entre threads constitue la meilleure protection contre les anomalies intermittentes.""",
    ),
    (
        "system-design",
        "Fundamentals",
        "Conception système & montée en charge",
        "Dimensionner, mettre à l'échelle et fiabiliser une architecture répartie sur plusieurs machines.",
        "system-design",
        ["04", "14", "16"],
        ["algorithms-structures", "networking-web", "data", "nfr"],
        ["java-spring-kafka-dev-kit"],
        """## Ordres de grandeur à connaître
Disposer de quelques repères chiffrés permet d'identifier immédiatement les goulots d'étranglement dès la phase de conception.

| Opération | Latence typique |
|---|---|
| Lecture en mémoire vive (RAM) | ~100 nanosecondes |
| Lecture cache Redis (même zone) | ~0,5 à 2 ms |
| Requête SQL simple indexée | ~2 à 15 ms |
| Appel HTTP interne (même région) | ~5 à 30 ms |
| Aller-retour réseau intercontinental | ~80 à 180 ms |

*Repère rapide :* 1 million de requêtes par jour représente en moyenne **12 requêtes/seconde** (souvent 50 à 100 req/s lors des pics d'activité).

## Démarche de conception en trois étapes
1. **Clarifier le besoin** : débit en pic, proportion lectures/écritures et tolérance éventuelle à une donnée légèrement différée.
2. **Définir les contrats et le stockage** : base relationnelle SQL pour les invariants stricts (**ACID**, *Atomicité, Cohérence, Isolation, Durabilité*), ou NoSQL pour des schémas simples à très forte volumétrie.
3. **Rester simple au départ** : un service sans état associé à une base relationnelle bien indexée absorbe déjà une charge importante avant d'introduire cache ou files asynchrones.

## Les briques de scalabilité
- **Services sans état (*stateless*)** : ne conserver aucune session utilisateur en mémoire locale, afin d'ajouter ou de remplacer des instances à chaud derrière un répartiteur de charge.
- **Cache multi-niveaux** : **CDN** pour les ressources statiques, puis Redis en mode *cache-aside* devant la base. Prévenir le *cache stampede* (afflux simultané sur la base lors de l'expiration d'une clé clé) par verrou court ou TTL aléatoire.
- **Séparation lecture / écriture** : diriger les écritures vers la base primaire et les consultations tolérant un léger décalage (*replication lag*) vers des réplicas de lecture.
- **Files de messages (Kafka, RabbitMQ, SQS)** : absorber les pics de charge (notifications, facturation) sans bloquer l'utilisateur, avec une **DLQ** (*Dead Letter Queue*, file d'erreurs isolée) pour les messages en échec persistant.
- **Rate Limiting** : limiter le nombre de requêtes par client à l'entrée pour protéger la plateforme contre les abus ou boucles de clients défaillants.

## Théorème CAP et PACELC
En cas de coupure réseau entre deux nœuds (**P**, partition réseau — inévitable à grande échelle), un système distribué doit choisir entre :
- **CP (Cohérence d'abord)** : refuser l'opération plutôt que servir une donnée potentiellement obsolète (ex. solde bancaire, dernière place disponible).
- **AP (Disponibilité d'abord)** : continuer de répondre en acceptant un court délai de synchronisation (ex. compteur de vues, fil d'actualité).

En fonctionnement normal sans coupure (**PACELC**), le compromis permanent oppose **Latence** (répondre vite) et **Cohérence** (synchroniser tous les nœuds).

| Cas d'usage | Choix adapté | Justification |
|---|---|---|
| Paiement, gestion de stock critique | Transactions ACID (CP) | Empêcher tout double débit ou vente en double |
| Compteurs, statistiques, flux sociaux | Cohérence éventuelle (AP) | La disponibilité et la fluidité priment |
| Traitements différés après validation | File de messages + Outbox | Réponse immédiate au client et fiabilité asynchrone |

> **Réflexe Tech Lead :** commencer par un **monolithe modulaire** bien structuré avant d'envisager des microservices. La distribution répond à des enjeux d'équipes nombreuses ou de charge ciblée, mais multiplie la latence réseau et la complexité opérationnelle.""",
    ),
    (
        "clean-architecture",
        "Architecture",
        "Architecture propre & hexagonale",
        "Placer les règles métier au cœur du système et isoler les choix techniques aux frontières.",
        "clean-architecture",
        ["09", "12", "17"],
        ["patterns", "java-spring", "data"],
        ["java-springboot-pom-parent"],
        """## La règle de dépendance
Par analogie avec un ordinateur et un périphérique USB, le cœur de l'application définit le connecteur standard (**le port**), et chaque outil technique vient s'y brancher via un **adaptateur**. Ainsi, le domaine métier définit les interfaces dont il a besoin (par exemple sauvegarder une commande), tandis que Spring, REST ou SQL restent à l'extérieur et dépendent du cœur — jamais l'inverse.

## Organisation Java recommandée
```text
src/main/java/com/example/orders/
  configuration/          # Assemblage Spring Boot et sécurité
  core/
    domain/               # Entités métier, objets-valeurs et règles pures
    usecase/              # Cas d'usage applicatifs (PlaceOrder, CancelOrder)
    boundary/
      entrypoint/         # Ports entrants (interfaces exposées)
      dataprovider/       # Ports sortants (OrderRepository, PaymentGateway)
  infrastructure/
    web/                  # Contrôleurs REST, DTO JSON, mappers
    persistence/          # Entités JPA, repositories SQL
    client/               # Adaptateurs vers les API externes
```

## Exemple : créer une commande sans dépendre de Spring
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
Pour tester `PlaceOrder`, il suffit d'injecter une fausse implémentation en mémoire (`Map`). L'exécution prend quelques millisecondes sans démarrer le framework, et **ArchUnit** permet de vérifier automatiquement en CI qu'aucune dépendance technique ne pénètre dans `core/`.

## Notions clés du Domain-Driven Design (DDD)
- **Bounded Context (contexte délimité)** : un même terme peut recouvrir des réalités distinctes selon le métier (un « Client » côté Facturation n'a pas les mêmes attributs que côté Livraison). Séparer ces modèles évite les objets fourre-tout.
- **Aggregate (agrégat)** : grappe d'objets formant une unité transactionnelle cohérente (ex. une `Commande` et ses `Lignes`).
- **Value Object (objet-valeur)** : objet immuable défini uniquement par sa valeur (`Money`, `Email`), garantissant sa validité dès l'instanciation.
- **Anti-Corruption Layer (ACL)** : couche de traduction protégeant votre modèle interne contre les conventions d'un système legacy ou tiers.

## Adapter la structure au besoin réel
| Contexte | Architecture recommandée |
|---|---|
| Écran de gestion simple (CRUD) | Architecture en couches classique (`Controller → Service → Repository`) |
| Métier complexe, multiples canaux | Architecture hexagonale complète (Ports & Adaptateurs) |
| Remplacement progressif d'un existant | *Strangler Fig* + couche *Anti-Corruption* devant l'ancien cœur |

> **Piège courant :** imposer quatre couches de modèles copiés-collés (`DTO → Command → Domain → Entity`) pour un simple formulaire de paramétrage crée de la lourdeur sans bénéfice.""",
    ),
    (
        "patterns",
        "Architecture",
        "Patrons de conception & architectures distribuées",
        "Connaître les patrons de conception classiques (« Gang of Four ») et distribués pour choisir le bon outil au bon moment.",
        "patterns",
        ["12", "14"],
        ["clean-architecture", "clean-code", "system-design"],
        [],
        """## Le problème avant le patron de conception
En ingénierie logicielle, les 23 patrons historiques décrits dans l'ouvrage de référence de 1994 — surnommé le **Gang of Four (GoF)** — fournissent un vocabulaire commun pour résoudre des problèmes récurrents de couplage. Chaque patron ajoute toutefois une indirection : si une fonction directe ou un `switch` clair suffit, privilégiez la simplicité.

## Les 23 patrons GoF (Gang of Four)
### Création (maîtriser l'instanciation)
| Patron | Problème résolu | Point de vigilance |
|---|---|---|
| **Factory Method** | Déléguer l'instanciation à une fabrique spécialisée | Éviter les hiérarchies injustifiées |
| **Abstract Factory** | Créer une famille cohérente d'objets compatibles | Lourd si de nouvelles variantes s'ajoutent souvent |
| **Builder** | Construire étape par étape un objet complexe | Superflu pour un objet comportant peu de champs |
| **Prototype** | Dupliquer un objet déjà initialisé à coût élevé | Attention aux copies profondes et à l'identité |
| **Singleton** | Garantir une instance unique partagée | **Risque d'état global mutable** — déléguer au conteneur d'injection |

### Structure (assembler les composants)
| Patron | Problème résolu | Point de vigilance |
|---|---|---|
| **Adapter** | Convertir une interface externe vers un port interne | Éviter la fuite des types tiers dans le domaine |
| **Bridge** | Faire évoluer deux dimensions indépendamment | Complexité excessive si une seule dimension varie |
| **Composite** | Manipuler uniformément un élément et une arborescence | Garantir les invariants sur l'ensemble de l'arbre |
| **Decorator** | Enrichir dynamiquement un comportement (logs, cache) | Maîtriser l'ordre d'empilement |
| **Facade** | Simplifier l'accès à un sous-système complexe | Éviter qu'elle ne devienne une classe omnisciente |
| **Flyweight** | Partager un état intrinsèque fixe en mémoire | Réservé aux volumes massifs d'objets similaires |
| **Proxy** | Contrôler l'accès à un objet (droits, `@Transactional`) | Les appels internes (`this.`) contournent le proxy |

### Comportement (orchestrer les échanges)
| Patron | Problème résolu | Point de vigilance |
|---|---|---|
| **Chain of Responsibility** | Enchaîner filtres ou validations successives | Garantir l'ordre et la condition d'arrêt |
| **Command** | Encapsuler une action (file, annulation, audit) | Prévoir l'idempotence en cas de rejeu |
| **Interpreter** | Évaluer une grammaire ou règle simple | Préférer un analyseur dédié si la grammaire grandit |
| **Iterator** | Parcourir une collection sans exposer sa structure interne | Gérer la cohérence en cas de modification concurrente |
| **Mediator** | Centraliser les interactions entre composants | Éviter un médiateur surchargé |
| **Memento** | Sauvegarder un état pour le restaurer (annulation) | Maîtriser la consommation mémoire |
| **Observer** | Notifier des abonnés lors d'un événement | Penser au désabonnement pour éviter les fuites mémoire |
| **State** | Adapter le comportement d'un objet selon son statut | Interdire explicitement les transitions invalides |
| **Strategy** | Rendre une règle métier ou un algorithme interchangeable | Un simple `switch` convient pour deux cas stables |
| **Template Method** | Fixer le squelette d'un algorithme avec étapes personnalisables | Préférer la composition par lambdas à l'héritage |
| **Visitor** | Ajouter des opérations sur une hiérarchie de types stable | Coûteux si de nouveaux types apparaissent fréquemment |

## Exemple Java : Strategy via une interface fonctionnelle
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

## Patrons d'architecture distribuée
| Patron | Quand l'utiliser | Risque à maîtriser |
|---|---|---|
| **Circuit Breaker** | Un service distant devient indisponible | Définir un comportement dégradé cohérent |
| **Bulkhead** | Isoler les pools de ressources par dépendance | Éviter de fragmenter à l'excès |
| **Retry + Jitter** | Micro-coupures réseau transitoires | Réessayer uniquement les appels sûrs ou idempotents |
| **Cache-aside** | Réduire la charge de lectures répétitives en base | Stratégie d'invalidation et d'expiration |
| **Transactional Outbox** | Garantir l'atomicité entre écriture SQL et événement | Gérer la déduplication côté consommateur |
| **Saga** | Processus réparti sur plusieurs services sans verrou global | Concevoir les actions de compensation en cas d'échec |
| **CQRS** (*Command Query Responsibility Segregation*) | Séparer les modèles d'écriture et de lecture optimisés | Gérer le délai de projection (*cohérence éventuelle*) |
| **Strangler Fig** | Remplacer un système existant étape par étape | Exploiter temporairement les deux systèmes en parallèle |
| **BFF** (*Backend for Frontend*) | Adapter les données à un canal client précis | Ne pas y déplacer les règles métier |
| **Anti-Corruption Layer** | Isoler votre cœur métier d'un modèle externe hétérogène | Coût continu du mapping |

> **Réflexe Tech Lead :** formuler clairement le problème et ses contraintes avant d'introduire un patron de conception.""",
    ),
    (
        "api-design",
        "Architecture",
        "Conception d’API REST & contrats",
        "Concevoir des interfaces HTTP stables, idempotentes et cohérentes pour leurs consommateurs.",
        "api-design",
        ["03", "04"],
        ["networking-web", "graphql-bff", "security"],
        [],
        """## Modéliser par ressources métier
Une API REST expose des **ressources métier** stables (`/orders`, `/orders/{id}/cancellations`), plutôt que le miroir des tables SQL ou des verbes d'action (`/createOrderV2`).

| Méthode | Usage | Sûre (lecture seule) | Idempotente (rejouer = même effet) | Codes courants |
|---|---|---|---|---|
| `GET` | Lire une ressource ou collection | Oui | Oui | `200`, `304`, `404` |
| `POST` | Créer ou déclencher un traitement | Non | Non (sauf clé dédiée) | `201` + `Location`, `202`, `400`, `409` |
| `PUT` | Remplacer intégralement une ressource | Non | Oui | `200`, `204`, `404`, `412` |
| `PATCH` | Modifier partiellement | Non | Selon contrat | `200`, `204`, `409`, `422` |
| `DELETE` | Supprimer une ressource | Non | Oui | `204`, `404` |

## Standardiser les erreurs (RFC 9457)
Utiliser un format d'erreur uniforme sur toute l'API simplifie l'intégration côté client et évite d'exposer des détails internes. L'identifiant `traceId` facilite la corrélation avec les journaux serveur.
```json
{
  "type": "https://api.example.com/problems/order-already-shipped",
  "title": "Modification refusée",
  "status": 409,
  "detail": "La commande 123 est déjà expédiée et ne peut plus être annulée.",
  "instance": "/v1/orders/123",
  "traceId": "4bf92f3577b34da6a3ce929d0e0e4736"
}
```

## Concurrence, idempotence et pagination
- **Idempotence des créations (`POST`)** : si le réseau coupe juste après un paiement, le client risque de réessayer. L'en-tête `Idempotency-Key` (un UUID fourni par le client) permet de reconnaître le rejeu et de renvoyer la réponse initiale sans doubler l'opération.
- **Verrouillage optimiste HTTP** : renvoyer un `ETag` en lecture et exiger `If-Match` lors de la mise à jour ; retourner `412 Precondition Failed` si la ressource a changé entre-temps.
- **Pagination par curseur** (`?cursor=...&limit=50`) : sur des listes fréquemment modifiées, le curseur évite les doublons ou omissions entre deux pages, contrairement aux décalages `OFFSET`.

## Évoluer sans rupture
| Modification | Impact client | Recommandation |
|---|---|---|
| Ajouter un champ optionnel en réponse | Compatible | Pratique recommandée |
| Ajouter un champ **obligatoire** en entrée | **Rupture** | Rendre optionnel avec valeur par défaut ou créer `/v2` |
| Supprimer ou renommer un champ | **Rupture** | Déprécier (`Sunset`), mesurer le trafic, puis retirer |
| Ajouter une valeur dans un `enum` | **Risque de rupture** | Prévoir un traitement par défaut côté client |

> **Références :** [OpenAPI 3.1](https://spec.openapis.org/), [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457).""",
    ),
    (
        "data",
        "Architecture",
        "Données, SQL & événements",
        "Protéger l'intégrité des données, optimiser les requêtes SQL et fiabiliser les flux Kafka.",
        "data",
        ["07", "19"],
        ["system-design", "concurrency", "java-spring"],
        ["java-spring-kafka-dev-kit"],
        """## La base de données comme dernier garant
Une erreur applicative ou une intervention manuelle finit toujours par survenir. Les contraintes clés doivent donc vivre directement dans le schéma SQL : clés primaires, clés étrangères, `UNIQUE` et `NOT NULL`.

- **Indexer d'après les requêtes réelles** : analyser le plan d'exécution (`EXPLAIN (ANALYZE, BUFFERS)`) au lieu de poser des index au hasard. Dans un index composite, placer les colonnes filtrées par égalité (`=`) avant celles de tri ou d'intervalle (`>` / `<`).
- **Maîtriser le coût d'écriture** : chaque index accélère certaines lectures mais ralentit les `INSERT` et `UPDATE` ; supprimer les index inutilisés.
- **Projections ciblées** : ne charger que les colonnes nécessaires à l'écran plutôt que `SELECT *` ou des graphes d'entités complets.

## Migrations sans interruption (Expand → Migrate → Contract)
1. **Expand** : ajouter la nouvelle colonne en acceptant `NULL`. La version N continue de fonctionner normalement ; la version N+1 écrit aux deux emplacements.
2. **Migrate** : alimenter les données historiques par lots bornés afin de ne pas saturer les entrées/sorties ni bloquer les tables.
3. **Contract** : une fois la bascule complète vérifiée, appliquer la contrainte `NOT NULL` et supprimer l'ancienne colonne.

## Transactions et niveaux d'isolation
| Niveau d'isolation | Lecture non validée | Lecture non répétable | Fantômes / conflit d'écriture | Usage recommandé |
|---|---|---|---|---|
| `READ COMMITTED` | Non | Oui | Oui | Défaut PostgreSQL ; adapté avec verrou optimiste |
| `REPEATABLE READ` | Non | Non | Possible selon moteur | Rapports cohérents sur plusieurs requêtes |
| `SERIALIZABLE` | Non | Non | Non | Invariants critiques (prévoir un retry sur conflit) |

Pour éviter les écrasements concurrents, le **verrou optimiste** reste le plus léger : une colonne `version` vérifiée à la mise à jour (`UPDATE ... WHERE id = ? AND version = ?`).

## Événements et Kafka sans perte ni doublon
- **Transactional Outbox** : enregistrer l'état métier et l'événement à publier dans une table `outbox` **au sein de la même transaction SQL**. Un processus relais publie ensuite vers Kafka.
- **Clé de partition** : utiliser l'identifiant de l'entité (ex. `orderId`) pour garantir l'ordre des événements d'une même commande.
- **Consommateur idempotent** : Kafka offrant une garantie *at-least-once* (au moins une livraison), un message peut être reçu deux fois. Enregistrer les `event_id` traités avec contrainte `UNIQUE` permet d'ignorer proprement les doublons.
- **Retry & DLQ** (*Dead Letter Queue*) : réessayer les pannes temporaires et orienter les messages durablement invalides vers une file dédiée avec alerte.

> **Piège courant :** appeler `kafkaTemplate.send()` juste après `repository.save()` hors transaction crée une faille de double écriture : si Kafka échoue après le commit, l'événement est perdu ; si la base annule après l'envoi, un événement fantôme est diffusé.""",
    ),
    (
        "clean-code",
        "Craft",
        "Code propre, principes SOLID & dette technique",
        "Écrire un code clair, cohésif et économique à faire évoluer dans la durée.",
        "clean-code",
        ["01", "12"],
        ["patterns", "code-review", "clean-architecture"],
        ["tech-debt-agent-kit"],
        """## Cinq principes essentiels
- **KISS** (*Keep It Simple, Stupid*) : choisir la conception directe la plus simple qui satisfait le besoin.
- **YAGNI** (*You Aren't Gonna Need It*) : ne pas implémenter d'extensibilité spéculative sans besoin démontré.
- **DRY** (*Don't Repeat Yourself*) : éviter de dupliquer une même **connaissance métier** en plusieurs endroits, sans fusionner artificiellement deux fragments qui se ressemblent par coïncidence.
- **Tell, don't ask** : confier la règle à l'objet qui porte les données (`order.confirm()`) plutôt que d'extraire ses attributs pour décider à l'extérieur.
- **Fail fast** : rejeter immédiatement les données invalides aux frontières plutôt que laisser circuler des états incohérents.

## Les principes SOLID appliqués avec pragmatisme
| Principe | Intention | Signal d'alerte |
|---|---|---|
| **SRP** (*Single Responsibility*) | Une seule raison cohérente de changer | Classe volumineuse mêlant calcul métier, HTTP et SQL |
| **OCP** (*Open/Closed*) | Étendre sans modifier tout l'existant | Condition multiple dupliquée dans plusieurs services |
| **LSP** (*Liskov Substitution*) | Respecter le contrat du type parent | Sous-type levant `UnsupportedOperationException` |
| **ISP** (*Interface Segregation*) | Des interfaces fines et ciblées | Implémentations contenant des méthodes vides |
| **DIP** (*Dependency Inversion*) | Le métier dépend d'abstractions, non d'outils techniques | Cas d'usage important directement JPA ou un client HTTP |

## Avant / Après : clarifier le flux et les invariants
```java
// Avant : conditions imbriquées et logique dispersée
if (order != null && order.getStatus() == Status.CREATED
        && !order.getItems().isEmpty()) {
    if (customer.isActive() && !customer.isBlocked()) {
        order.setStatus(Status.CONFIRMED);
        order.setConfirmedAt(Instant.now());
    }
}

// Après : gardes précoces et encapsulation dans Order
public void confirmFor(Customer customer, Clock clock) {
    if (items.isEmpty())
        throw new EmptyOrderException(id);
    if (!customer.canOrder())
        throw new CustomerBlockedException(customer.id());
    if (status != Status.CREATED)
        throw new InvalidTransitionException(status);
    this.status = Status.CONFIRMED;
    this.confirmedAt = clock.instant();
}
```

## Lisibilité et gestion des erreurs
- **Retours précoces (*guard clauses*)** : traiter les cas d'erreur en début de méthode pour éviter les imbrications profondes.
- **Immutabilité par défaut** : `final`, `record` et collections non modifiables réduisent les effets de bord involontaires.
- **Exceptions explicites** : ne jamais ignorer une exception dans un bloc `catch` vide.
- **Commenter le pourquoi** : le code décrit *ce* qu'il fait ; le commentaire éclaire une contrainte externe ou une règle non évidente.

## Prioriser la dette technique
Toute dette n'exige pas une correction immédiate. Concentrer l'effort de refactoring sur les modules **fréquemment modifiés** qui freinent l'équipe ou présentent un risque opérationnel élevé.""",
    ),
    (
        "conventions",
        "Craft",
        "Conventions, Git & documentation vivante",
        "Automatiser le style, maintenir un historique Git lisible et documenter ce qui reste utile.",
        "conventions",
        ["15", "17"],
        ["code-review", "cicd"],
        ["engineering-atlas"],
        """## Automatiser le formatage pour libérer les revues
Débattre de l'emplacement des accolades ou des espaces lors d'une revue de code fait perdre un temps précieux. Un formateur exécuté en CI règle définitivement le sujet.

| Périmètre | Convention exemple | Outil |
|---|---|---|
| Tout le dépôt | UTF-8, fins de ligne LF, saut de ligne final | `.editorconfig` |
| Java | 4 espaces, 120 colonnes max, imports ordonnés | Spotless / Checkstyle |
| TypeScript / Angular | 2 espaces, mode `strict`, pas de `any` implicite | ESLint + Prettier |
| SQL | Mots-clés uniformes, migrations versionnées | SQLFluff + Flyway/Liquibase |
| Maven XML | Ordre déterministe des dépendances | SortPom |

## Hygiène Git et Conventional Commits
- **Branches courtes (< 2 à 3 jours)** : intégrer fréquemment sur `main` réduit les conflits de fusion, avec l'appui des tests automatisés et des *feature flags*.
- **Messages structurés (*Conventional Commits*)** :
  - `feat(orders): add idempotency key support`
  - `fix(auth): reject expired refresh token`
  - `refactor(pricing): simplify discount policy`
  - `feat(api)!: remove legacy v1 xml endpoint` (`!` indique un changement incompatible)
- Distinguer le format des messages de commit (lisibilité de l'historique) du versionnement **SemVer** de l'artefact (`MAJEUR.MINEUR.CORRECTIF`).

## Documentation minimale à haute valeur
| Document | Emplacement | Rôle |
|---|---|---|
| `README.md` | Racine du dépôt | Prérequis, démarrage local, tests et variables attendues |
| `ADR-XXXX.md` | `docs/adr/` | Contexte et justification des choix d'architecture |
| Contrat d'API | `openapi.yaml` | Routes, schémas, exemples et erreurs |
| `RUNBOOK.md` | `docs/runbook.md` | Diagnostic des alertes et procédures d'exploitation |

> **À retenir :** une documentation stockée hors du dépôt finit par devenir obsolète. Versionnez-la au plus près du code et mettez-la à jour dans la même Pull Request.""",
    ),
    (
        "java-spring",
        "Stack",
        "Java & Spring Boot en production",
        "Éviter les écueils classiques de Spring, JPA et des transactions sur la JVM.",
        "java-spring",
        ["05", "07", "09"],
        ["clean-architecture", "concurrency", "data", "observability"],
        ["java-spring-kafka-dev-kit", "java-springboot-pom-parent"],
        """## Séparation nette des responsabilités
- **Contrôleur (`@RestController`)** : valide la requête (`@Valid`), délègue au cas d'usage et renvoie le statut HTTP adapté. Aucune logique métier ni accès direct au repository.
- **Cas d'usage / Service** : pose la frontière transactionnelle (`@Transactional`) et orchestre le traitement.
- **Domaine** : Java pur (`record`, classes immuables), testable unitairement sans contexte Spring.
- **Injection par constructeur** : préférée à `@Autowired` sur les champs ; elle permet l'usage de `final`, rend le couplage visible et facilite les tests.

## Cinq points de vigilance Spring / JPA
- **Auto-invocation de `@Transactional`** : un appel interne `this.methodeTx()` contourne le proxy AOP (*Aspect-Oriented Programming*) de Spring et n'ouvre aucune transaction. Extraire dans un bean distinct ou utiliser `TransactionTemplate`.
- **Transactions courtes** : ne jamais réaliser d'appel HTTP externe à l'intérieur d'une transaction SQL ouverte, sous peine d'épuiser le pool de connexions **HikariCP**.
- **`@Transactional(readOnly = true)` sur les lectures** : réduit le suivi d'état inutile côté Hibernate.
- **Désactiver `spring.jpa.open-in-view=false`** : évite les requêtes SQL imprévues lors de la sérialisation JSON dans les contrôleurs.
- **Prévenir les requêtes N+1** : charger N commandes qui déclenchent chacune une requête pour leurs lignes produit N+1 allers-retours SQL. Utiliser `JOIN FETCH` ciblé ou des projections DTO.

## Java moderne & Virtual Threads (Java 21+)
```java
// Record + sealed interface : le compilateur garantit l'exhaustivité du switch
public sealed interface PaymentResult permits PaymentSucceeded, PaymentRejected {}
public record PaymentSucceeded(String transactionId) implements PaymentResult {}
public record PaymentRejected(String reasonCode) implements PaymentResult {}

String message = switch (result) {
    case PaymentSucceeded(var txId) -> "Paid: " + txId;
    case PaymentRejected(var code) -> "Rejected: " + code;
};
```
L'option `spring.threads.virtual.enabled=true` permet de gérer un grand nombre d'appels I/O concurrents en code impératif simple, tout en continuant de borner l'accès aux ressources aval (pool SQL, `Semaphore`).

## Batch, build et exploitation
- **Spring Batch** : découper les volumes importants par lots (*chunks* : `reader → processor → writer`) avec reprise sur erreur et seuils de tolérance maîtrisés.
- **Build reproductible** : `./mvnw` (Maven Wrapper) et **BOM** (*Bill of Materials*) officielle Spring Boot pour garantir la cohérence des versions.
- **Exploitation** : Actuator et Micrometer pour les métriques, OpenTelemetry pour les traces et timeouts explicites sur `RestClient` / `WebClient`.

> **Références :** [Spring Boot Docs](https://docs.spring.io/spring-boot/), [Spring Batch](https://docs.spring.io/spring-batch/), [MapStruct](https://mapstruct.org/).""",
    ),
    (
        "frontend",
        "Stack",
        "Angular & qualité frontend",
        "Développer des interfaces réactives, accessibles au clavier et maîtrisées en taille.",
        "frontend",
        ["10", "20"],
        ["networking-web", "api-design", "digital-quality"],
        ["learning-arena"],
        """## Structurer par fonctionnalité métier
Organiser le code par domaine fonctionnel (`features/orders`, `features/catalog`) plutôt que par dossiers techniques volumineux (`components/`, `services/`).
- Séparer les **composants conteneurs** (orchestration et appels aux façades d'API) des **composants de présentation** (entrées/sorties pures avec `ChangeDetectionStrategy.OnPush`).
- Adapter la gestion d'état au besoin réel : *Signals* pour l'état local d'interface, RxJS pour les flux asynchrones complexes (`switchMap`, debounce), et store global uniquement pour l'état transversal partagé.

## Indicateurs de performance perçue (Core Web Vitals)
| Métrique | Définition | Cible | Leviers principaux |
|---|---|---|---|
| **LCP** (*Largest Contentful Paint*) | Délai d'affichage du contenu principal | ≤ 2,5 s | Chargement différé des routes, images WebP/AVIF dimensionnées, `NgOptimizedImage` |
| **INP** (*Interaction to Next Paint*) | Réactivité après clic ou saisie | ≤ 200 ms | `OnPush` + *Signals*, virtualisation des longues listes, thread principal dégagé |
| **CLS** (*Cumulative Layout Shift*) | Stabilité visuelle sans décalage | ≤ 0,1 | Dimensions `width`/`height` réservées, *skeletons* fixes, `font-display: swap` |

Définir des **budgets de bundle** dans `angular.json` afin que la CI alerte en cas de croissance injustifiée du JavaScript livré.

## États d'interface et accessibilité
- **Gérer quatre états systématiques** : chargement, succès, état vide explicite et erreur accompagnée d'une action de reprise.
- **Prévenir les doubles soumissions** : désactiver l'action pendant l'appel réseau ou annuler la requête précédente.
- **Accessibilité (WCAG AA)** : privilégier les balises HTML natives (`<button>`, `<label for>`), assurer un focus visible, piéger le focus dans les fenêtres modales et annoncer les messages dynamiques via `aria-live`.

## Sécurité côté navigateur
Tout code envoyé au navigateur est inspectable par l'utilisateur :
- **Aucun secret** embarqué dans le bundle (`environment.ts` est public).
- Privilégier un **BFF avec cookie `HttpOnly; Secure; SameSite=Lax`**, ou le flux OIDC + PKCE (*Proof Key for Code Exchange*) en évitant d'exposer des jetons sensibles à d'éventuelles failles XSS (*Cross-Site Scripting*).
- Appliquer une **CSP** (*Content Security Policy*) stricte et éviter `bypassSecurityTrustHtml`.

> **Référence :** [Angular Style Guide](https://angular.dev/style-guide) & [web.dev Core Web Vitals](https://web.dev/vitals/).""",
    ),
    (
        "graphql-bff",
        "Stack",
        "Passerelles d’API, GraphQL & fédération",
        "Composer les données pour chaque canal client tout en maîtrisant sécurité et performances.",
        "graphql-bff",
        ["03", "11"],
        ["api-design", "security", "system-design"],
        [],
        """## Choisir entre REST, BFF et GraphQL
| Contexte | Approche adaptée | Justification |
|---|---|---|
| API publique simple, fort usage du cache HTTP/CDN | **REST** | Sémantique HTTP directe et cache par URL très efficace |
| Interface web ou mobile agrégeant plusieurs services | **BFF** (*Backend for Frontend*) | Adapte le format côté serveur et masque la complexité interne |
| Clients hétérogènes demandant des projections variées | **GraphQL** | Sélection exacte des champs nécessaires et schéma typé |
| Plusieurs équipes autonomes sur un graphe unifié | **GraphQL Federation** | Propriété distribuée des sous-graphes (coût d'exploitation plus élevé) |

> **Arbitrage :** un BFF adapte et orchestre les données pour un canal donné ; il ne doit jamais dupliquer les calculs critiques ni les invariants métier des services propriétaires.

## Concevoir un schéma durable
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
- Adopter la pagination par curseur sur les collections évolutives.
- Faire évoluer le schéma par ajouts ; utiliser `@deprecated` et suivre les usages avant tout retrait.

## Éliminer le problème N+1 avec DataLoader
Sans regroupement, récupérer 50 commandes puis le client associé à chacune déclenche 1 + 50 appels vers le service Clients. **DataLoader** collecte ces 50 identifiants sur un même cycle d'exécution et déclenche un seul appel groupé (`GET /customers?ids=1,2,...`). Son cache interne doit impérativement être **limité à la durée d'une requête HTTP** afin d'éviter toute fuite de données entre utilisateurs.

## Sécuriser un serveur GraphQL
- **Plafonner profondeur et coût** : rejeter en amont les requêtes circulaires ou trop profondes avant qu'elles n'atteignent les bases de données.
- **Autoriser au niveau des champs** : vérifier les droits sur les objets et attributs sensibles, pas uniquement à l'entrée `/graphql`.
- **Gérer les réponses partielles** : GraphQL peut retourner un statut HTTP `200` accompagné à la fois de données partielles (`data`) et d'une liste d'erreurs (`errors`).

> **Références :** [GraphQL Best Practices](https://graphql.org/learn/best-practices/), [Apollo Federation](https://www.apollographql.com/docs/federation/).""",
    ),
    (
        "testing",
        "Quality",
        "Qualité logicielle & stratégie de test",
        "Investir sur les bons niveaux de test pour livrer avec confiance et sans fragilité.",
        "testing",
        ["01", "13"],
        ["nfr", "code-review", "cicd"],
        ["java-spring-kafka-dev-kit", "java-springboot-pom-parent"],
        """## Le Testing Trophy : concentrer l'effort où se trouvent les risques
Une pyramide composée majoritairement de tests unitaires très mockés laisse souvent échapper les erreurs situées aux frontières (requêtes SQL, transactions, sérialisation JSON). Le **Testing Trophy** met l'accent sur des tests d'intégration réalistes, encadrés par un socle statique/unitaire rapide et quelques parcours **E2E** (*End-to-End*) critiques.

| Niveau | Ce qu'il prouve | Outils courants | Vitesse |
|---|---|---|---|
| **Analyse statique** | Typage, conventions, règles d'architecture | TypeScript, Checkstyle, ArchUnit | Instantanée |
| **Unitaire** | Règles métier pures, calculs, automates | JUnit 5, AssertJ, Vitest | Millisecondes |
| **Intégration** | Vraies requêtes SQL, transactions, migrations, HTTP | Testcontainers, SpringBootTest | Secondes |
| **Contrat** | Compatibilité entre producteur et consommateur | Pact, OpenAPI Diff, WireMock | Rapide |
| **E2E critique** | Parcours complets dans un navigateur réel | Playwright | Minutes |
| **Charge** | Tenue en débit et latence sous trafic élevé | k6, Gatling | Planifiée |

## Doublures de test : Fake, Stub ou Mock ?
- **Fake** (implémentation simplifiée en mémoire, telle qu'une `Map` remplaçant une base) : **option à privilégier** pour tester les cas d'usage de façon réaliste.
- **Stub** : renvoie une réponse prédéfinie pour simuler un scénario précis (ex. carte bancaire refusée).
- **Mock** : vérifie qu'une interaction externe précise a eu lieu (utile pour contrôler un appel d'audit, mais fragile s'il sert à figer les détails internes d'implémentation).

## Fiabilité et mutation testing
- Rédiger des scénarios lisibles (*Given / When / Then* ou *Arrange / Act / Assert*) ciblant un comportement précis.
- Injecter l'horloge (`Clock`) plutôt que d'appeler `Instant.now()` et isoler les données de chaque test pour éliminer les tests instables (*flaky*).
- Appliquer le **mutation testing** (PIT / Stryker) sur les modules critiques : l'outil modifie volontairement des conditions (`>` en `>=`) et vérifie que vos tests détectent bien l'anomalie.

```gherkin
Feature: Annulation d'une commande
  Scenario: Une commande déjà expédiée ne peut plus être annulée
    Given une commande au statut SHIPPED
    When le client demande l'annulation
    Then la demande est refusée avec un conflit métier
```

> **Piège courant :** imposer 90 % de couverture de code globale incite à tester des accesseurs triviaux tout en négligeant les scénarios d'erreur et de sécurité.""",
    ),
    (
        "nfr",
        "Quality",
        "Exigences de performance & disponibilité",
        "Transformer les attentes de disponibilité et de rapidité en critères chiffrés et mesurables.",
        "nfr",
        ["16", "21"],
        ["system-design", "observability", "digital-quality"],
        [],
        """## Spécifier des critères vérifiables
Une **NFR** (*Non-Functional Requirement*, exigence non fonctionnelle) exploitable précise : le parcours concerné, la charge attendue, le seuil cible, la fenêtre d'observation et la méthode de mesure.

## L'échelle des « neufs » de disponibilité
| Disponibilité (SLO) | Indisponibilité tolérée / mois | Indisponibilité tolérée / an | Implication technique |
|---|---|---|---|
| **99 %** (2 neufs) | 7 h 18 min | 3 j 15 h | Architecture simple avec sauvegarde planifiée |
| **99,9 %** (3 neufs) | **43 min 12 s** | 8 h 46 min | Multi-zones, déploiement sans coupure, supervision active |
| **99,95 %** | 21 min 36 s | 4 h 23 min | Bascule automatique et astreinte réactive |
| **99,99 %** (4 neufs) | **4 min 23 s** | 52 min 36 s | Redondance active-active sans intervention manuelle |

> **Arbitrage :** chaque « neuf » supplémentaire accroît fortement le coût d'infrastructure et la charge d'exploitation. Le niveau retenu doit refléter le coût réel d'une interruption pour l'activité.

## Latence : privilégier p95 et p99 sur la moyenne
Si 95 % des requêtes répondent en 40 ms mais que 5 % subissent 4 secondes d'attente, la moyenne paraît acceptable (~238 ms) tout en masquant une dégradation sévère. On mesure donc :
- **p50 (médiane)** : 50 % des requêtes sont plus rapides que ce seuil.
- **p95 / p99** : 95 % (ou 99 %) des requêtes passent sous ce seuil.

| Criticité du parcours | Lecture cible (p95 / p99) | Écriture cible (p95 / p99) |
|---|---|---|
| Critique (authentification, paiement) | 50 ms / 100 ms | 100 ms / 200 ms |
| Standard (consultation, recherche) | 250 ms / 500 ms | 600 ms / 1 200 ms |
| Asynchrone (export volumineux) | Acquittement < 300 ms | Traitement borné par délai file |

## SLI, SLO, SLA et budget d'erreur
- **SLI** (*Service Level Indicator*) : indicateur réel mesuré au point d'entrée (taux de succès, latence).
- **SLO** (*Service Level Objective*) : cible interne de fiabilité que se fixe l'équipe (ex. `99,9 %` sur 30 jours).
- **SLA** (*Service Level Agreement*) : engagement contractuel externe, toujours légèrement moins strict que le SLO pour préserver une marge de sécurité.
- **Budget d'erreur (*Error Budget*)** : marge d'indisponibilité autorisée (`100 % − SLO`, soit 43 minutes par mois à 99,9 %). Tant que le budget est disponible, l'équipe livre rapidement ; s'il s'épuise trop vite, la priorité bascule vers la stabilisation.

## Reprise d'activité : RTO et RPO
- **RTO** (*Recovery Time Objective*) : durée maximale tolérée pour rétablir le service après sinistre.
- **RPO** (*Recovery Point Objective*) : perte maximale de données admissible (ex. 5 minutes → réplication ou journaux fréquents).

> **Pour l’évaluation transverse UX/Perf/A11y :** voir le guide dédié [Évaluation de la qualité numérique](guide-digital-quality.html).""",
    ),
    (
        "code-review",
        "Quality",
        "Revue de code & Pull Requests",
        "Détecter tôt les défauts structurels et partager les bonnes pratiques en équipe.",
        "code-review",
        ["01", "12", "22"],
        ["clean-code", "conventions", "testing"],
        ["tech-debt-agent-kit"],
        """## Préparer une Pull Request lisible
La qualité d'une revue dépend d'abord de la préparation effectuée par l'auteur :
- Privilégier des **PR ciblées** (idéalement sous 300 à 400 lignes modifiées) : au-delà, l'attention chute et les défauts subtils échappent à la relecture.
- Relire son propre diff, s'assurer que la CI est verte et résumer brièvement l'intention, le périmètre, la preuve de test et les risques (migrations, flags).

## Relire en trois passes structurées
| Passe | Question clé | Points inspectés |
|---|---|---|
| **1. Intention et conception** | Résout-on le bon problème au bon endroit ? | Contrats, compatibilité, simplicité, besoin éventuel d'un ADR |
| **2. Exactitude et risques** | Que peut-il survenir en production ? | Cas limites, concurrence, transactions SQL, requêtes N+1, contrôles d'accès |
| **3. Maintenabilité** | L'équipe pourra-t-elle faire évoluer ce code ? | Nommage, couverture de tests, absence de PII dans les logs, documentation |

## Clarifier ses retours (Conventional Comments)
Identifier l'intention de chaque remarque évite les incompréhensions et fluidifie les échanges :
- `blocking:` anomalie avérée, faille de sécurité, rupture de contrat ou absence de test sur un invariant critique.
- `suggestion:` alternative plus simple ou plus robuste, idéalement illustrée par un exemple concret.
- `question:` demande de précision sur un choix ou une hypothèse métier.
- `nitpick:` détail mineur de forme (non bloquant pour la fusion).
- `praise:` mise en valeur d'une simplification réussie ou d'un test pertinent.

> **Exemple de retour constructif :** `blocking: si le réseau coupe après cet appel de paiement, le client risque de réessayer et de provoquer un double débit. Peux-tu ajouter une clé d'idempotence ou une contrainte unique avec un test dédié ?`

## Complémentarité avec les outils et l'IA
Les linters et assistants IA repèrent efficacement les erreurs de syntaxe et motifs courants, libérant le temps humain pour juger la cohérence métier, la sécurité et l'architecture. Maintenir un délai de revue court reste essentiel pour préserver le rythme de livraison.""",
    ),
    (
        "digital-quality",
        "Quality",
        "Évaluation de la qualité numérique",
        "Évaluer un parcours utilisateur complet sur six axes complémentaires et non compensables.",
        "digital-quality",
        ["10", "19", "20"],
        ["frontend", "nfr", "security"],
        ["engineering-atlas"],
        """## Une vision globale du parcours utilisateur
Une page rapide à charger mais inutilisable au clavier, ou collectant des données sans consentement clair, ne constitue pas un produit de qualité. Cette grille examine l'expérience complète sur six dimensions.

| Dimension | Points examinés | Preuves attendues |
|---|---|---|
| **UX / UI** (*Expérience / Interface*) | Clarté du flux, cohérence visuelle, états d'erreur et vides explicites | Tests utilisateurs, revues de maquettes |
| **Performance Frontend** | Temps d'affichage (LCP, INP, CLS), poids initial, cache, sobriété | Rapports Lighthouse + mesures terrain (**RUM**, *Real User Monitoring*) |
| **Architecture & Résilience** | Comportement si une dépendance tombe, délais maximaux, reprise | Schéma HLD, tests dégradés, runbook |
| **Cybersécurité** | Contrôles d'accès serveur, protection des données, scans CI | Rapports SAST/SCA, tests de refus 401/403 |
| **Data & Confidentialité** | Consentement explicite, minimisation des données, durées de purge | Plan de marquage, registre données |
| **Accessibilité** | Navigation clavier, lecteur d'écran, contrastes et sémantique | Audit manuel **WCAG AA** + outils automatiques |

## Notation pondérée et critères bloquants
1. Noter chaque critère applicable de **0 à 5** sur la base de preuves constatées.
2. Définir la pondération en amont et documenter les critères non applicables.
3. Appliquer des **seuils bloquants non compensables** : une vulnérabilité critique ou un parcours bloqué au clavier interdit l'accès aux classes A ou B, quelle que soit la moyenne calculée.

| Classe | Score indicatif | Interprétation |
|---|---|---|
| **A** | ≥ 4,7 (et 0 critère bloquant) | Maturité complète vérifiée |
| **B** | 3,9 à 4,69 | Socle solide, améliorations ciblées à prévoir |
| **C** | 2,9 à 3,89 | Dette notable à résorber prochainement |
| **D** | 1,9 à 2,89 | Risques opérationnels ou de conformité exposés |
| **E** | < 1,9 | Parcours fragile — remédiation prioritaire |

## Questions clés lors d'un audit
- Le parcours complet fonctionne-t-il uniquement au clavier (`Tab`, `Entrée`, `Échap`) ?
- Une indisponibilité ou lenteur d'API tierce est-elle gérée proprement sans écran figé ?
- Chaque script tiers et chaque donnée collectée disposent-ils d'une finalité justifiée ?

> **À retenir :** la note n'a de valeur que si elle débouche sur un plan d'actions daté et mesuré avant/après.""",
    ),
    (
        "cicd",
        "Delivery",
        "Intégration continue, déploiement & sécurité",
        "Automatiser la vérification dès chaque Pull Request et déployer sans interruption.",
        "cicd",
        ["06", "15", "18"],
        ["conventions", "security", "testing"],
        ["engineering-atlas", "java-springboot-pom-parent"],
        """## De la Pull Request à la production
L'intégration continue (**CI**) compile et vérifie chaque modification dès l'ouverture d'une PR afin de détecter les anomalies immédiatement. La livraison continue (**CD**) maintient la branche principale déployable à tout instant à partir d'un artefact unique et vérifié, avec des contrôles de sécurité intégrés à chaque étape (**DevSecOps**).

## Contrôles par étape du pipeline
| Étape | Objectif | Vérifications automatisées |
|---|---|---|
| **Pull Request** | Feedback rapide (< 10 min) | Formatage, lint, compilation, tests unitaires, SAST, SCA, secrets, diff OpenAPI |
| **Fusion sur `main`** | Produire l'artefact de référence | Build reproductible (`sha256`), tests d'intégration, SBOM, scan image (Trivy), signature |
| **Qualification** | Valider le système assemblé | Déploiement du même artefact, migrations SQL, E2E critiques, charge |
| **Production** | Réduire le rayon d'impact | Déploiement progressif (Canary / Blue-Green), *smoke tests*, suivi SLO |

## Sécuriser le pipeline lui-même
- **Principe du moindre privilège** : les jobs de validation sur PR disposent uniquement des droits de lecture ; seul le job de publication sur `main` possède les droits de déploiement (via **OIDC**, *OpenID Connect*, sans clé statique durable).
- **Épinglage strict** : référencer les actions tierces par leur empreinte de commit (SHA) plutôt que par un tag mutable.
- **Isolation** : ne jamais exposer de secrets sensibles aux PR issues de forks externes.

## Stratégies de déploiement sans coupure
| Stratégie | Mécanisme | Point de vigilance |
|---|---|---|
| **Rolling Update** | Remplacement progressif des instances | Les versions N et N+1 coexistent brièvement : API et schéma SQL doivent être rétrocompatibles |
| **Blue / Green** | Préparation d'un second environnement complet puis bascule | Double capacité temporaire et gestion des connexions actives |
| **Canary + Feature Flag** | Ouverture à 5 % du trafic, observation des SLO, puis généralisation | Exige des métriques d'erreur et de latence fiables |

## Mesurer le flux avec les 4 métriques DORA
Les métriques **DORA** (*DevOps Research and Assessment*) éclairent la performance du système de livraison — jamais celle des individus :
- **Lead Time** (délai du commit à la production), **fréquence de déploiement**, **taux d'échec des changements** et **MTTR** (*Mean Time To Recovery*, temps moyen de rétablissement).

> **Exemple concret :** ce dépôt exécute un workflow GitHub Actions séparant la validation sur Pull Request du déploiement sécurisé vers GitHub Pages sur `main`.""",
    ),
    (
        "security",
        "Delivery",
        "Sécurité applicative & chaîne logicielle",
        "Protéger code, accès, données et chaîne de fabrication logicielle par défense en profondeur.",
        "security",
        ["02", "18"],
        ["api-design", "networking-web", "cicd"],
        ["engineering-atlas"],
        """## Modéliser les menaces avant d'implémenter (Threat Modeling)
Avant tout développement sensible, l'équipe gagne à répondre à quatre questions : *Que construit-on ? Quels abus sont possibles ? Quelles protections mettons-nous en place ? Comment vérifions-nous leur efficacité ?*

Le modèle **STRIDE** aide à couvrir six catégories de risques : usurpation d'identité (*Spoofing*), altération (*Tampering*), répudiation (*Repudiation*), divulgation d'information (*Information Disclosure*), déni de service (*Denial of Service*) et élévation de privilèges (*Elevation of Privilege*).

## Contrôles essentiels (OWASP)
| Risque courant | Contre-mesure attendue |
|---|---|
| **Contrôle d'accès défaillant (IDOR / BOLA)** | Vérifier côté serveur que l'utilisateur authentifié détient bien les droits sur la ressource demandée |
| **Injections (SQL, commande, LDAP)** | Utiliser exclusivement des requêtes paramétrées et des API sans invocation de shell |
| **XSS & CSRF** (*Cross-Site Scripting / Request Forgery*) | Encodage contextuel automatique, CSP stricte (`script-src 'self'`), cookies `SameSite` et jetons anti-CSRF si requis |
| **SSRF** (*Server-Side Request Forgery*) | Pour toute URL fournie par un client et appelée par le serveur, appliquer une liste blanche d'hôtes et bloquer les adresses privées |
| **Secrets exposés** | Coffre-fort (Vault / KMS), rotation périodique, scan pré-commit et CI, zéro secret dans les images Docker ou le bundle frontend |
| **Authentification faible** | **OIDC / OAuth 2.1 + PKCE**, authentification multifacteur (MFA) sur comptes sensibles, hachage Argon2id, limitation du débit sur la connexion |

## Sécurité de la chaîne logicielle (Supply Chain)
- **Lockfiles et SBOM** : figer les versions résolues et générer une nomenclature logicielle (CycloneDX / SPDX).
- **Priorisation des CVE** : traiter en priorité les vulnérabilités exposées sur le réseau et effectivement atteignables dans votre code.
- **Hygiène des conteneurs** : images minimalistes (*distroless* / *slim*), exécution avec utilisateur non-root et scan d'image bloquant en CI.

## Surveillance et réponse en production
Conserver des journaux d'audit protégés pour les actions sensibles (connexions, changements de rôles, exports) et disposer d'une procédure rodée pour révoquer rapidement un secret compromis.

> **Références :** [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [OWASP API Security Top 10](https://owasp.org/www-project-api-security/), [SLSA Framework](https://slsa.dev/).""",
    ),
    (
        "observability",
        "Run",
        "Observabilité, fiabilité & gestion d’incidents",
        "Comprendre l'état interne du système en production grâce à trois signaux corrélés.",
        "observability",
        ["05", "08", "21"],
        ["nfr", "system-design", "java-spring"],
        ["java-spring-kafka-dev-kit"],
        """## Les trois signaux de l'observabilité
| Signal | Question à laquelle il répond | Règle d'or |
|---|---|---|
| **Métriques** | *« Y a-t-il une anomalie et quelle est son ampleur ? »* | Séries numériques agrégées à **cardinalité bornée** (aucun identifiant unique en label) |
| **Traces** | *« Quelle étape du parcours consomme du temps ou échoue ? »* | Propagation de l'en-tête W3C `traceparent` sur HTTP et Kafka |
| **Logs** | *« Que s'est-il passé exactement sur cette requête ? »* | Format JSON structuré en UTC avec `trace_id`, sans PII ni secrets |

```json
{"ts":"2026-06-15T09:42:11.124Z","level":"WARN","service":"orders-api","env":"prod","event":"payment_timeout","trace_id":"4bf92f3577b34da6a3ce929d0e0e4736","duration_ms":250,"attempt":1}
```

## Méthodes RED et USE pour les tableaux de bord
- **RED** (pour les services orientés requêtes) : **R**ate (débit), **E**rrors (taux d'échecs 5xx), **D**uration (p50, p95, p99).
- **USE** (pour les ressources d'infrastructure : CPU, RAM, pool SQL) : **U**tilization (taux d'usage), **S**aturation (files d'attente), **E**rrors.
- Compléter par quelques **indicateurs métier** (commandes finalisées, retard des consommateurs Kafka) afin de détecter les pannes silencieuses alors même que le HTTP répond `200 OK`.

## Alerting ciblé et gestion d'incident (SRE)
- **Alerter sur l'impact utilisateur** : déclencher une astreinte sur une dégradation du SLO ou une hausse du taux d'erreur, jamais sur un symptôme technique isolé sans conséquence. Chaque alerte doit renvoyer directement vers son **runbook**.
- **Conduite d'incident** :
  1. Rétablir le service en priorité (rollback, désactivation d'un feature flag) avant d'investiguer en profondeur.
  2. Communiquer régulièrement l'état d'avancement aux parties prenantes.
  3. À froid, mener un **post-mortem sans blâme** débouchant sur des actions concrètes et datées.

> **Références :** [OpenTelemetry Docs](https://opentelemetry.io/docs/), [Google SRE Book](https://sre.google/books/).""",
    ),
    (
        "project-framing",
        "Leadership",
        "Cadrage projet & conception technique",
        "Aligner valeur produit, risques techniques et architecture avant de démarrer les développements.",
        "project-framing",
        ["16", "17", "21"],
        ["system-design", "leadership", "nfr"],
        [],
        """## Cadrer avec justesse, sans lourdeur administrative
Cadrer un projet consiste à lever les incertitudes coûteuses avant d'écrire du code : objectifs métier, exclusions explicites, dépendances externes, exigences NFR, sécurité et coût récurrent d'exploitation (**RUN**).

| Livrable léger | Rôle | Moment pertinent |
|---|---|---|
| **Note de cadrage** | Aligner objectif, périmètre, hors-périmètre et jalons | Lancement d'une initiative |
| **Conception HLD (*High-Level Design*)** | Diagrammes C4, flux principaux, données et cas dégradés | Nouveau service ou flux structurant |
| **ADR** (*Architecture Decision Record*) | Tracer les options étudiées et la décision retenue | Tout choix difficilement réversible |
| **Registre des risques** | Identifier les blocages potentiels et leurs parades | Dépendances tierces, charge, conformité |

## Modéliser avec C4 selon le public
Comme une carte géographique, le modèle **C4** propose quatre niveaux de zoom adaptés à chaque interlocuteur :
1. **Niveau 1 — Contexte** : utilisateurs et systèmes externes autour du produit (lisible par le métier).
2. **Niveau 2 — Conteneurs** : applications déployables (SPA, API, base SQL, broker Kafka) et protocoles d'échange.
3. **Niveau 3 — Composants** : modules internes d'un conteneur (ports, cas d'usage, adaptateurs).
4. **Niveau 4 — Code** : structure détaillée des classes, générée directement depuis le code si utile.

## DoR et DoD : structurer le dialogue
- **DoR (*Definition of Ready*)** : besoin compris, critères d'acceptation testables, dépendances identifiées, contrats ou maquettes disponibles et NFR connus.
- **DoD (*Definition of Done*)** : code relu, tests et contrôles sécurité validés, observabilité en place et documentation actualisée.

## Questions clés en Design Review
- **Nouvel appel HTTP** : contrat versionné, authentification, timeout, gestion d'erreur et mode dégradé ?
- **Nouvelle donnée** : classification de confidentialité, durée de rétention, indexation et migration sans coupure ?
- **Nouvel événement Kafka** : clé d'ordre, idempotence du consommateur et gestion des rejets (DLQ) ?
- **Nouveau microservice** : pourquoi un module bien isolé dans le service existant ne suffit-il pas ?

> **À retenir :** conserver ADR, schémas C4 et notes de conception courts et versionnés dans le dépôt Git pour qu'ils restent alignés avec le code.""",
    ),
    (
        "leadership",
        "Leadership",
        "Posture Tech Lead & arbitrages",
        "Transformer la complexité technique en décisions lisibles et développer l'autonomie de l'équipe.",
        "leadership",
        ["17", "21", "22"],
        ["project-framing", "clean-code", "code-review"],
        ["tech-debt-agent-kit"],
        """## Le rôle du Tech Lead
Un Tech Lead n'est ni l'unique décideur ni un point de passage obligé ralentissant chaque Pull Request. Sa responsabilité consiste à aligner les choix techniques avec les enjeux produit, rendre les risques explicites, accompagner les développeurs par le mentorat et préparer la pérennité du système.

## Arbitrer selon la réversibilité des décisions
| Type de décision | Exemples | Posture adaptée |
|---|---|---|
| **Réversible (porte battante)** | Choix d'une bibliothèque isolée, découpage interne d'un composant, test sous feature flag | Décider rapidement en équipe, expérimenter et ajuster d'après les mesures |
| **Coûteuse à défaire (porte à sens unique)** | Modèle de données central, contrat d'API public, protocole d'authentification, découpage en services | Comparer plusieurs options, rédiger un ADR, organiser une revue collégiale et réaliser un prototype si nécessaire |

## Traduire la dette technique en impact produit
Plutôt que d'invoquer des arguments purement esthétiques, appuyez vos demandes de refactoring sur des faits mesurables :
- *« Toute évolution sur le tunnel de commande prend quatre jours au lieu d'un à cause de ce module fortement couplé, qui concentre la majorité des incidents récents. »*
Planifier ensuite le remboursement par petits lots incrémentaux et sécurisés par des tests.

## Rituels techniques à fort effet de levier
- **Design Review courte (30 min)** *en amont* du développement sur les sujets structurants.
- **Pair programming ciblé** sur les zones complexes ou pour accompagner la montée en compétence d'un pair.
- **Sessions de partage interne** (20 min sur un retour d'incident, un outil ou un patron de conception).
- **Post-mortems constructifs** transformant chaque incident en amélioration collective des garde-fous.

> **Piège courant :** endosser le rôle du « pompier héroïque » qui résout seul toutes les urgences : cela dépanne à court terme mais fragilise l'autonomie de l'équipe à long terme.""",
    ),
    (
        "agentic",
        "Leadership",
        "Ingénierie assistée par IA & agents",
        "Intégrer assistants et agents autonomes dans un processus d'ingénierie rigoureux et vérifiable.",
        "agentic",
        ["01", "13", "22"],
        ["code-review", "security", "testing"],
        ["tech-debt-agent-kit", "mcp-server"],
        """## Encadrer l'agent comme un équipier très rapide
Un assistant ou agent de code (GitHub Copilot, agent IDE/CLI) produit des modifications à grande vitesse, mais ne possède ni votre compréhension du contexte métier ni la responsabilité de la mise en production. Il doit être encadré avec méthode : consignes précises, périmètre borné et validation systématique.

## Préparer un dépôt adapté aux agents
- **Instructions versionnées** (`AGENTS.md`, `.github/copilot-instructions.md`) : documenter l'architecture, les conventions, les commandes exactes de build et de test, ainsi que les interdits (aucun secret, aucun contournement de tests).
- **Skills et workflows spécialisés** : procédures réutilisables dédiées (audit de dette, rédaction de tests de contrat, vérification de migrations).
- **Moindre privilège** : l'agent propose un diff et exécute des vérifications locales ; toute publication ou action critique reste soumise à validation humaine.

## Boucle de travail recommandée
1. **Cadrer** : identifier les fichiers exacts, contraintes et critères d'acceptation.
2. **Découper** : avancer par lots restreints et vérifiables indépendamment.
3. **Prouver** : exiger l'exécution réelle de la compilation, du linter et de la suite de tests sur le diff produit.
4. **Relire en humain** : contrôler la simplicité, la sécurité, les cas limites et l'absence de code superflu ou de dépendances inventées.

## Sécurité et évaluation pragmatique
- **Prompt injection indirecte** : considérer tout texte externe lu par un agent (tickets, pages web, journaux) comme une donnée non fiable, jamais comme une instruction à exécuter.
- **Confidentialité** : ne transmettre ni secrets ni données personnelles clients vers des modèles non autorisés.
- **Mesure nette** : évaluer le gain sur le cycle complet (génération, revue et corrections incluses) plutôt que sur le volume brut de lignes générées.

> **Référence :** [Documentation GitHub Copilot](https://docs.github.com/copilot), [tech-debt-agent-kit](https://github.com/soleanos/tech-debt-agent-kit) et [mcp-server](https://github.com/soleanos/mcp-server).""",
    ),
]
