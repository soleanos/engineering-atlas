"""24 schémas SVG sur-mesure et visuellement distincts (1 accueil + 23 guides).

Chaque schéma utilise uniquement des attributs SVG et variables CSS (aucun style inline),
avec des identifiants <defs> préfixés pour garantir l'unicité stricte sur tout le site.
"""

from __future__ import annotations


def _svg(
    diagram_id: str,
    viewbox: str,
    title: str,
    desc: str,
    body: str,
) -> str:
    t_id = f"diag-{diagram_id}-title"
    d_id = f"diag-{diagram_id}-desc"
    return (
        f'<svg viewBox="{viewbox}" role="img" aria-labelledby="{t_id} {d_id}">'
        f'<title id="{t_id}">{title}</title>'
        f'<desc id="{d_id}">{desc}</desc>'
        f"{body}</svg>"
    )


DIAGRAMS: dict[str, dict[str, str]] = {
    "home": {
        "id": "home",
        "eyebrow": "ENGINEERING ATLAS / CARTE SYSTÈME",
        "title": "Carte des pratiques d'ingénierie logicielle",
        "caption": "FONDAMENTAUX · CONCEPTION · CODE · QUALITÉ · LIVRAISON · EXPLOITATION",
        "svg": _svg(
            "home",
            "0 0 640 440",
            "Carte systémique des pratiques d'ingénierie logicielle",
            "Le cœur logiciel au centre, relié aux six pôles : Fondamentaux, Architecture, Code & stacks, Qualité, Livraison et Exploitation.",
            """<defs>
<pattern id="home-dots" width="22" height="22" patternUnits="userSpaceOnUse">
  <circle cx="1.5" cy="1.5" r="1" fill="var(--dim)" opacity="0.22"/>
</pattern>
<radialGradient id="home-glow" cx="50%" cy="50%" r="50%">
  <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.22"/>
  <stop offset="100%" stop-color="var(--accent)" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="640" height="440" fill="url(#home-dots)"/>
<circle class="map-halo" cx="320" cy="220" r="130" fill="url(#home-glow)"/>
<g fill="none" stroke="var(--line-strong)" stroke-width="1">
  <circle class="map-orbit" cx="320" cy="220" r="160" stroke-dasharray="3 9" opacity="0.8"/>
  <circle class="map-orbit map-orbit-rev" cx="320" cy="220" r="118" stroke-dasharray="1 7" opacity="0.9"/>
</g>
<g class="map-flow" fill="none" stroke="var(--accent)" stroke-width="1.6" stroke-linecap="round" opacity="0.8">
  <line x1="320" y1="84" x2="320" y2="142"/>
  <line x1="430" y1="160" x2="388" y2="186"/>
  <line x1="430" y1="280" x2="388" y2="254"/>
  <line x1="320" y1="356" x2="320" y2="298"/>
  <line x1="210" y1="280" x2="252" y2="254"/>
  <line x1="210" y1="160" x2="252" y2="186"/>
</g>
<g class="map-node map-node-1">
  <rect x="216" y="20" width="208" height="64" rx="12" fill="var(--panel)" stroke="var(--line-strong)" stroke-width="1.2"/>
  <rect x="216" y="36" width="3" height="32" rx="1.5" fill="var(--cat-fundamentals)"/>
  <text x="320" y="48" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="15" font-weight="700" fill="var(--text)"><tspan font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="var(--cat-fundamentals)">01</tspan>  Fondamentaux</text>
  <text x="320" y="68" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="var(--dim)">Algorithmes · Réseau · Concurrence</text>
</g>
<g class="map-node map-node-2">
  <rect x="426" y="108" width="208" height="64" rx="12" fill="var(--panel)" stroke="var(--line-strong)" stroke-width="1.2"/>
  <rect x="426" y="124" width="3" height="32" rx="1.5" fill="var(--cat-architecture)"/>
  <text x="530" y="136" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="15" font-weight="700" fill="var(--text)"><tspan font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="var(--cat-architecture)">02</tspan>  Architecture</text>
  <text x="530" y="156" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="var(--dim)">Hexagonale · API · Données</text>
</g>
<g class="map-node map-node-3">
  <rect x="426" y="268" width="208" height="64" rx="12" fill="var(--panel)" stroke="var(--line-strong)" stroke-width="1.2"/>
  <rect x="426" y="284" width="3" height="32" rx="1.5" fill="var(--cat-craft)"/>
  <text x="530" y="296" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="15" font-weight="700" fill="var(--text)"><tspan font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="var(--cat-craft)">03</tspan>  Code &amp; stacks</text>
  <text x="530" y="316" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="var(--dim)">Code propre · Java · Angular</text>
</g>
<g class="map-node map-node-4">
  <rect x="216" y="356" width="208" height="64" rx="12" fill="var(--panel)" stroke="var(--line-strong)" stroke-width="1.2"/>
  <rect x="216" y="372" width="3" height="32" rx="1.5" fill="var(--cat-quality)"/>
  <text x="320" y="384" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="15" font-weight="700" fill="var(--text)"><tspan font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="var(--cat-quality)">04</tspan>  Qualité</text>
  <text x="320" y="404" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="var(--dim)">Tests · Performance · Revues</text>
</g>
<g class="map-node map-node-5">
  <rect x="6" y="268" width="208" height="64" rx="12" fill="var(--panel)" stroke="var(--line-strong)" stroke-width="1.2"/>
  <rect x="6" y="284" width="3" height="32" rx="1.5" fill="var(--cat-delivery)"/>
  <text x="110" y="296" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="15" font-weight="700" fill="var(--text)"><tspan font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="var(--cat-delivery)">05</tspan>  Livraison</text>
  <text x="110" y="316" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="var(--dim)">CI/CD · Sécurité · Dépendances</text>
</g>
<g class="map-node map-node-6">
  <rect x="6" y="108" width="208" height="64" rx="12" fill="var(--panel)" stroke="var(--line-strong)" stroke-width="1.2"/>
  <rect x="6" y="124" width="3" height="32" rx="1.5" fill="var(--cat-run)"/>
  <text x="110" y="136" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="15" font-weight="700" fill="var(--text)"><tspan font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="var(--cat-run)">06</tspan>  Exploitation</text>
  <text x="110" y="156" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="var(--dim)">Traces · Fiabilité · Pilotage</text>
</g>
<g class="map-core">
  <polygon points="320,140 389,180 389,260 320,300 251,260 251,180" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.8"/>
  <polygon points="320,152 379,186 379,254 320,288 261,254 261,186" fill="none" stroke="var(--accent)" stroke-width="1" stroke-dasharray="2 4" opacity="0.55"/>
  <text x="320" y="214" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="18" font-weight="800" fill="var(--text)">Cœur</text>
  <text x="320" y="236" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="18" font-weight="800" fill="var(--accent)">logiciel</text>
  <text x="320" y="257" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" fill="var(--dim)">valeur &amp; invariants</text>
</g>""",
        ),
    },
    "algorithms-structures": {
        "id": "algorithms-structures",
        "eyebrow": "COMPLEXITÉ ASYMPTOTIQUE / BIG-O",
        "title": "Croissance des temps d'exécution selon n",
        "caption": "COURBES O(1) À O(n²) · ZONES DE COÛT ET CHOIX DE STRUCTURES",
        "svg": _svg(
            "algorithms-structures",
            "0 0 640 300",
            "Courbes de complexité algorithmique Big-O",
            "Comparaison de la croissance des opérations selon la taille d'entrée n pour O(1), O(log n), O(n), O(n log n) et O(n²).",
            """<rect width="640" height="300" fill="var(--bg)" opacity="0.35"/>
<path d="M70 250 L70 30 L470 30 L470 250 Z" fill="var(--panel2)" opacity="0.4"/>
<path d="M70 250 L70 155 Q200 168 470 185 L470 250 Z" fill="var(--accent)" opacity="0.08"/>
<path d="M70 30 L240 30 Q165 120 70 250 Z" fill="var(--warn)" opacity="0.09"/>
<g stroke="var(--line)" stroke-width="1">
  <line x1="70" y1="250" x2="480" y2="250"/>
  <line x1="70" y1="30" x2="70" y2="250"/>
  <line x1="70" y1="195" x2="470" y2="195" stroke-dasharray="3 4" opacity="0.5"/>
  <line x1="70" y1="140" x2="470" y2="140" stroke-dasharray="3 4" opacity="0.5"/>
  <line x1="70" y1="85" x2="470" y2="85" stroke-dasharray="3 4" opacity="0.5"/>
</g>
<g fill="none" stroke-width="2.5" stroke-linecap="round">
  <path d="M70 238 L470 238" stroke="var(--accent)"/>
  <path d="M70 238 Q145 205 470 198" stroke="var(--accent2)"/>
  <path d="M70 250 L470 128" stroke="var(--text)" opacity="0.85"/>
  <path d="M70 250 Q260 175 405 32" stroke="var(--warn)"/>
  <path d="M70 250 Q132 190 175 32" stroke="var(--danger)"/>
</g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="10.5">
  <text x="482" y="241" fill="var(--accent)" font-weight="700">O(1) Hash / Index</text>
  <text x="482" y="201" fill="var(--accent2)" font-weight="700">O(log n) B-Tree</text>
  <text x="482" y="131" fill="var(--text)" font-weight="700">O(n) Scan linéaire</text>
  <text x="414" y="45" fill="var(--warn)" font-weight="700">O(n log n) Tri</text>
  <text x="184" y="45" fill="var(--danger)" font-weight="700">O(n²) Imbriqué</text>
  <text x="270" y="280" text-anchor="middle" fill="var(--dim)">Taille d'entrée (n) →</text>
  <text x="28" y="140" text-anchor="middle" transform="rotate(-90 28 140)" fill="var(--dim)">Opérations / Latence →</text>
</g>
<g transform="translate(245,212)" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="10">
  <rect width="212" height="28" rx="6" fill="var(--panel)" stroke="var(--line)"/>
  <text x="106" y="18" text-anchor="middle" fill="var(--muted)">n = 10⁶ → log₂(n) ≈ 20 ops</text>
</g>""",
        ),
    },
    "networking-web": {
        "id": "networking-web",
        "eyebrow": "CYCLE DE REQUÊTE / HTTP & TLS",
        "title": "Anatomie d'une requête HTTPS moderne",
        "caption": "DNS · HANDSHAKE TCP/TLS 1.3 · MULTIPLEXAGE HTTP/2 · CACHE",
        "svg": _svg(
            "networking-web",
            "0 0 640 310",
            "Diagramme de séquence DNS, TCP, TLS 1.3 et HTTP",
            "Échanges chronologiques entre Client, Résolveur DNS, Edge/CDN et Serveur Origin.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="11" text-anchor="middle">
  <rect x="30" y="16" width="110" height="34" rx="8" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="85" y="37" fill="var(--text)" font-weight="700">Navigateur</text>
  <rect x="200" y="16" width="110" height="34" rx="8" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="255" y="37" fill="var(--text)" font-weight="700">DNS</text>
  <rect x="365" y="16" width="110" height="34" rx="8" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="420" y="37" fill="var(--text)" font-weight="700">Edge / CDN</text>
  <rect x="520" y="16" width="100" height="34" rx="8" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="570" y="37" fill="var(--text)" font-weight="700">Origin API</text>
</g>
<g stroke="var(--line)" stroke-width="1.2" stroke-dasharray="4 4">
  <line x1="85" y1="50" x2="85" y2="290"/>
  <line x1="255" y1="50" x2="255" y2="290"/>
  <line x1="420" y1="50" x2="420" y2="290"/>
  <line x1="570" y1="50" x2="570" y2="290"/>
</g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="10">
  <path d="M85 82 H250" stroke="var(--accent)" stroke-width="1.6"/>
  <polygon points="250,78 258,82 250,86" fill="var(--accent)"/>
  <text x="170" y="75" text-anchor="middle" fill="var(--muted)">1. DNS Lookup (TTL / AAAA)</text>
  <path d="M255 104 H93" stroke="var(--dim)" stroke-width="1.4" stroke-dasharray="3 3"/>
  <polygon points="93,100 85,104 93,108" fill="var(--dim)"/>
  <text x="170" y="99" text-anchor="middle" fill="var(--dim)">IP Edge</text>

  <path d="M85 136 H412" stroke="var(--accent2)" stroke-width="1.6"/>
  <polygon points="412,132 420,136 412,140" fill="var(--accent2)"/>
  <text x="252" y="129" text-anchor="middle" fill="var(--accent2)">2. TCP SYN → SYN-ACK / ACK (1 RTT)</text>

  <path d="M85 170 H412" stroke="var(--accent)" stroke-width="1.6"/>
  <polygon points="412,166 420,170 412,174" fill="var(--accent)"/>
  <text x="252" y="163" text-anchor="middle" fill="var(--accent)">3. TLS 1.3 ClientHello + KeyShare (1 RTT)</text>

  <path d="M85 208 H412" stroke="var(--text)" stroke-width="1.8"/>
  <polygon points="412,204 420,208 412,212" fill="var(--text)"/>
  <text x="252" y="201" text-anchor="middle" fill="var(--text)">4. HTTP/2 Multiplexing · ETag / Cache-Control</text>

  <rect x="372" y="220" width="96" height="22" rx="5" fill="var(--panel)" stroke="var(--accent)"/>
  <text x="420" y="235" text-anchor="middle" fill="var(--accent)">Cache HIT / MISS</text>

  <path d="M420 256 H562" stroke="var(--warn)" stroke-width="1.6"/>
  <polygon points="562,252 570,256 562,260" fill="var(--warn)"/>
  <text x="495" y="249" text-anchor="middle" fill="var(--muted)">Si MISS</text>

  <path d="M570 278 H93" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="4 3"/>
  <polygon points="93,274 85,278 93,282" fill="var(--accent)"/>
  <text x="330" y="272" text-anchor="middle" fill="var(--accent)">200 OK · Brotli · Keep-Alive réutilisé</text>
</g>""",
        ),
    },
    "concurrency": {
        "id": "concurrency",
        "eyebrow": "MODÈLES D'EXÉCUTION / CONCURRENCE",
        "title": "Threads OS vs Event Loop vs Virtual Threads",
        "caption": "ISOLATION DES POOLS · NON-BLOQUANT · BACKPRESSURE",
        "svg": _svg(
            "concurrency",
            "0 0 640 295",
            "Comparaison de trois modèles de concurrence",
            "Comparaison entre Thread-per-request, Event Loop mono-thread et Virtual Threads avec montage sur threads porteurs.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="18" y="18" width="190" height="258" rx="12" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="113" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">1. THREAD-PER-REQ</text>
  <text x="113" y="58" text-anchor="middle" font-size="9.5" fill="var(--dim)">1 requête = 1 thread OS (~1 Mo)</text>
  <g fill="var(--panel)" stroke="var(--line)">
    <rect x="34" y="74" width="158" height="32" rx="6"/>
    <rect x="34" y="114" width="158" height="32" rx="6"/>
    <rect x="34" y="154" width="158" height="32" rx="6"/>
  </g>
  <rect x="100" y="81" width="60" height="18" rx="4" fill="var(--warn)" opacity="0.25"/>
  <rect x="85" y="121" width="85" height="18" rx="4" fill="var(--warn)" opacity="0.25"/>
  <rect x="110" y="161" width="55" height="18" rx="4" fill="var(--warn)" opacity="0.25"/>
  <text x="44" y="94" font-size="10" fill="var(--text)">T1</text>
  <text x="130" y="94" font-size="9" text-anchor="middle" fill="var(--warn)">Bloqué I/O</text>
  <text x="44" y="134" font-size="10" fill="var(--text)">T2</text>
  <text x="128" y="134" font-size="9" text-anchor="middle" fill="var(--warn)">Bloqué DB</text>
  <text x="44" y="174" font-size="10" fill="var(--text)">T3</text>
  <text x="137" y="174" font-size="9" text-anchor="middle" fill="var(--warn)">Attente</text>
  <text x="113" y="216" text-anchor="middle" font-size="10" fill="var(--muted)">Simple à déboguer</text>
  <text x="113" y="234" text-anchor="middle" font-size="10" fill="var(--danger)">Saturé si I/O lent</text>
  <text x="113" y="256" text-anchor="middle" font-size="9.5" fill="var(--dim)">Garde : Pool borné</text>

  <rect x="225" y="18" width="190" height="258" rx="12" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="320" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">2. EVENT LOOP</text>
  <text x="320" y="58" text-anchor="middle" font-size="9.5" fill="var(--dim)">1 thread non-bloquant + I/O async</text>
  <circle cx="320" cy="118" r="38" fill="var(--panel)" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="18 5"/>
  <polygon points="354,102 362,115 347,114" fill="var(--accent2)"/>
  <text x="320" y="115" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Event</text>
  <text x="320" y="129" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">Loop</text>
  <rect x="245" y="172" width="150" height="24" rx="6" fill="var(--panel)" stroke="var(--line)"/>
  <text x="320" y="188" text-anchor="middle" font-size="9.5" fill="var(--muted)">File callbacks / Promises</text>
  <text x="320" y="218" text-anchor="middle" font-size="10" fill="var(--accent)">Très haute densité I/O</text>
  <text x="320" y="236" text-anchor="middle" font-size="10" fill="var(--danger)">1 calcul CPU bloque tout</text>
  <text x="320" y="256" text-anchor="middle" font-size="9.5" fill="var(--dim)">Garde : Worker pool CPU</text>

  <rect x="432" y="18" width="190" height="258" rx="12" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="527" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">3. VIRTUAL THREADS</text>
  <text x="527" y="58" text-anchor="middle" font-size="9.5" fill="var(--dim)">M tâches → N carrier threads</text>
  <g fill="var(--panel)" stroke="var(--accent)" stroke-width="1.2">
    <rect x="448" y="74" width="46" height="24" rx="5"/><rect x="504" y="74" width="46" height="24" rx="5"/><rect x="560" y="74" width="46" height="24" rx="5"/>
    <rect x="448" y="106" width="46" height="24" rx="5"/><rect x="504" y="106" width="46" height="24" rx="5"/><rect x="560" y="106" width="46" height="24" rx="5"/>
  </g>
  <g font-size="9.5" text-anchor="middle" fill="var(--text)">
    <text x="471" y="90">VT-1</text><text x="527" y="90">VT-2</text><text x="583" y="90">VT-3</text>
    <text x="471" y="122">VT-4</text><text x="527" y="122">VT-5</text><text x="583" y="122">VT-N</text>
  </g>
  <path d="M527 136 V154" stroke="var(--accent)" stroke-width="1.6"/>
  <polygon points="523,152 527,160 531,152" fill="var(--accent)"/>
  <rect x="448" y="164" width="158" height="32" rx="7" fill="var(--panel)" stroke="var(--accent2)"/>
  <text x="527" y="184" text-anchor="middle" font-size="10" fill="var(--text)">Carrier Pool (N = CPU)</text>
  <text x="527" y="218" text-anchor="middle" font-size="10" fill="var(--accent)">Code impératif + scalable</text>
  <text x="527" y="236" text-anchor="middle" font-size="10" fill="var(--warn)">Attention au pinning / pools</text>
  <text x="527" y="256" text-anchor="middle" font-size="9.5" fill="var(--dim)">Garde : Semaphore / Bulkhead</text>
</g>""",
        ),
    },
    "system-design": {
        "id": "system-design",
        "eyebrow": "ARCHITECTURE DISTRIBUÉE / TOPOLOGIE",
        "title": "Chaîne complète d'un système scalable et résilient",
        "caption": "EDGE · LOAD BALANCER · STATELESS · CACHE · PRIMARY/REPLICA · ASYNC QUEUE",
        "svg": _svg(
            "system-design",
            "0 0 640 310",
            "Topologie d'architecture système distribuée",
            "Flux du client vers CDN, Load Balancer, services stateless, cache distribué, base primaire/réplica et file asynchrone.",
            """<g fill="none" stroke="var(--line)" stroke-width="1.4">
  <path d="M88 110 H126 M206 110 H244 M336 110 H376"/>
  <path d="M376 110 C395 110 395 62 422 62"/>
  <path d="M376 110 H422"/>
  <path d="M376 110 C395 110 395 205 422 205"/>
  <path d="M510 110 H538"/>
  <path d="M510 205 H538"/>
</g>
<g fill="var(--accent)">
  <polygon points="122,106 130,110 122,114"/>
  <polygon points="240,106 248,110 240,114"/>
  <polygon points="372,106 380,110 372,114"/>
  <polygon points="418,58 426,62 418,66"/>
  <polygon points="418,106 426,110 418,114"/>
  <polygon points="418,201 426,205 418,209"/>
</g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" text-anchor="middle">
  <rect x="14" y="84" width="74" height="52" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="51" y="107" font-size="11" font-weight="700" fill="var(--text)">Client</text>
  <text x="51" y="123" font-size="9" fill="var(--dim)">Web / Mobile</text>

  <rect x="130" y="84" width="76" height="52" rx="10" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="168" y="107" font-size="11" font-weight="700" fill="var(--accent2)">CDN</text>
  <text x="168" y="123" font-size="9" fill="var(--dim)">DNS / WAF</text>

  <rect x="248" y="76" width="88" height="68" rx="10" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="292" y="104" font-size="11" font-weight="700" fill="var(--accent)">LB + GW</text>
  <text x="292" y="120" font-size="9" fill="var(--muted)">Rate Limit</text>
  <text x="292" y="133" font-size="9" fill="var(--dim)">Stateless</text>

  <rect x="424" y="34" width="88" height="52" rx="10" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="468" y="57" font-size="11" font-weight="700" fill="var(--accent)">Cache</text>
  <text x="468" y="73" font-size="9" fill="var(--dim)">Redis TTL</text>

  <rect x="424" y="96" width="88" height="62" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="468" y="118" font-size="11" font-weight="700" fill="var(--text)">DB Primary</text>
  <text x="468" y="134" font-size="9" fill="var(--muted)">Écritures ACID</text>
  <text x="468" y="147" font-size="9" fill="var(--dim)">Sharding / Pool</text>

  <rect x="538" y="96" width="88" height="62" rx="10" fill="var(--panel2)" stroke="var(--line)" stroke-dasharray="4 3"/>
  <text x="582" y="118" font-size="11" font-weight="700" fill="var(--muted)">Replica</text>
  <text x="582" y="134" font-size="9" fill="var(--dim)">Lectures</text>
  <text x="582" y="147" font-size="9" fill="var(--dim)">Lag borné</text>

  <rect x="424" y="180" width="88" height="52" rx="10" fill="var(--panel2)" stroke="var(--warn)"/>
  <text x="468" y="203" font-size="11" font-weight="700" fill="var(--warn)">Broker</text>
  <text x="468" y="219" font-size="9" fill="var(--dim)">Queue / DLQ</text>

  <rect x="538" y="180" width="88" height="52" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="582" y="203" font-size="11" font-weight="700" fill="var(--text)">Workers</text>
  <text x="582" y="219" font-size="9" fill="var(--dim)">Idempotents</text>

  <rect x="18" y="252" width="608" height="40" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="322" y="276" font-size="10.5" fill="var(--muted)">Garde-fous transverses : Timeouts · Retries + Jitter · Circuit Breaker · Backpressure · SLO</text>
</g>""",
        ),
    },
    "clean-architecture": {
        "id": "clean-architecture",
        "eyebrow": "RÈGLE DE DÉPENDANCE / HEXAGONAL",
        "title": "Le domaine isolé des détails d'infrastructure",
        "caption": "ADAPTATEURS ENTRANTS → PORTS → CAS D'USAGE → DOMAINE ← PORTS SORTANTS",
        "svg": _svg(
            "clean-architecture",
            "0 0 640 310",
            "Architecture hexagonale et règle de dépendance",
            "Trois zones concentriques : adaptateurs externes, ports/cas d'usage et cœur métier, toutes les dépendances pointant vers le centre.",
            """<g fill="none">
  <polygon points="320,18 520,76 520,234 320,292 120,234 120,76" fill="var(--panel2)" stroke="var(--line)" stroke-width="1.5"/>
  <polygon points="320,56 465,98 465,212 320,254 175,212 175,98" fill="var(--panel)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 4"/>
  <polygon points="320,98 402,124 402,186 320,212 238,186 238,124" fill="var(--panel2)" stroke="var(--accent)" stroke-width="2.2"/>
</g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" text-anchor="middle">
  <text x="320" y="42" font-size="10.5" font-weight="700" fill="var(--dim)">INFRASTRUCTURE &amp; FRAMEWORKS</text>
  <text x="320" y="82" font-size="10" font-weight="700" fill="var(--accent2)">PORTS &amp; USE CASES</text>
  <text x="320" y="150" font-size="12" font-weight="700" fill="var(--accent)">DOMAINE MÉTIER</text>
  <text x="320" y="168" font-size="9.5" fill="var(--text)">Entités · Value Objects</text>
  <text x="320" y="182" font-size="9.5" fill="var(--muted)">Invariants purs</text>

  <rect x="18" y="82" width="124" height="44" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="80" y="101" font-size="10" font-weight="700" fill="var(--text)">REST / CLI</text>
  <text x="80" y="116" font-size="9" fill="var(--dim)">Adaptateur entrant</text>

  <rect x="18" y="184" width="124" height="44" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="80" y="203" font-size="10" font-weight="700" fill="var(--text)">Events / Queue</text>
  <text x="80" y="218" font-size="9" fill="var(--dim)">Adaptateur entrant</text>

  <rect x="498" y="82" width="124" height="44" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="560" y="101" font-size="10" font-weight="700" fill="var(--text)">SQL / JPA</text>
  <text x="560" y="116" font-size="9" fill="var(--dim)">Adaptateur sortant</text>

  <rect x="498" y="184" width="124" height="44" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="560" y="203" font-size="10" font-weight="700" fill="var(--text)">API Externe</text>
  <text x="560" y="218" font-size="9" fill="var(--dim)">Anti-Corruption</text>
</g>
<g stroke="var(--accent)" stroke-width="1.8">
  <line x1="142" y1="104" x2="228" y2="140"/>
  <line x1="142" y1="206" x2="228" y2="170"/>
  <line x1="498" y1="104" x2="412" y2="140"/>
  <line x1="498" y1="206" x2="412" y2="170"/>
</g>
<text x="320" y="280" text-anchor="middle" font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="10" fill="var(--accent)">← Toutes les dépendances pointent vers le centre →</text>""",
        ),
    },
    "patterns": {
        "id": "patterns",
        "eyebrow": "ARBRE DE DÉCISION / DESIGN PATTERNS",
        "title": "Choisir le bon pattern sans sur-abstraire",
        "caption": "PROBLÈME RÉEL → CRÉATION / STRUCTURE / COMPORTEMENT / DISTRIBUÉ",
        "svg": _svg(
            "patterns",
            "0 0 640 300",
            "Arbre de décision pour choisir un design pattern",
            "Arbre orientant d'abord vers la simplicité puis vers les quatre familles : création, structure, comportement et distribué.",
            """<g stroke="var(--line)" stroke-width="1.5" fill="none">
  <path d="M118 150 H164"/>
  <path d="M250 132 V52 H298"/>
  <path d="M250 150 H298"/>
  <path d="M250 168 V248 H298"/>
  <path d="M406 52 H444 M406 118 H444 M406 184 H444 M406 248 H444"/>
  <path d="M250 150 V118 H292"/>
  <path d="M250 150 V184 H292"/>
</g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="14" y="122" width="106" height="56" rx="10" fill="var(--panel2)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="67" y="147" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">Variation</text>
  <text x="67" y="163" text-anchor="middle" font-size="10" fill="var(--text)">avérée ?</text>

  <rect x="164" y="122" width="88" height="56" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <text x="208" y="146" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Non → Code</text>
  <text x="208" y="162" text-anchor="middle" font-size="9.5" fill="var(--muted)">direct (KISS)</text>

  <rect x="292" y="28" width="114" height="46" rx="8" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="349" y="48" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">CRÉATION</text>
  <text x="349" y="63" text-anchor="middle" font-size="9" fill="var(--muted)">Instancier sans coupler</text>

  <rect x="292" y="95" width="114" height="46" rx="8" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="349" y="115" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">STRUCTURE</text>
  <text x="349" y="130" text-anchor="middle" font-size="9" fill="var(--muted)">Assembler / Adapter</text>

  <rect x="292" y="161" width="114" height="46" rx="8" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="349" y="181" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">COMPORTEMENT</text>
  <text x="349" y="196" text-anchor="middle" font-size="9" fill="var(--muted)">Flux &amp; algorithmes</text>

  <rect x="292" y="225" width="114" height="46" rx="8" fill="var(--panel2)" stroke="var(--warn)"/>
  <text x="349" y="245" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">DISTRIBUÉ</text>
  <text x="349" y="260" text-anchor="middle" font-size="9" fill="var(--muted)">Pannes &amp; consistance</text>

  <rect x="444" y="28" width="182" height="46" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="535" y="48" text-anchor="middle" font-size="9.5" fill="var(--text)">Factory · Builder</text>
  <text x="535" y="63" text-anchor="middle" font-size="8.5" fill="var(--dim)">Abstract Factory · Prototype</text>

  <rect x="444" y="95" width="182" height="46" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="535" y="115" text-anchor="middle" font-size="9.5" fill="var(--text)">Adapter · Decorator</text>
  <text x="535" y="130" text-anchor="middle" font-size="8.5" fill="var(--dim)">Facade · Proxy · Composite</text>

  <rect x="444" y="161" width="182" height="46" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="535" y="181" text-anchor="middle" font-size="9.5" fill="var(--text)">Strategy · State · Command</text>
  <text x="535" y="196" text-anchor="middle" font-size="8.5" fill="var(--dim)">Observer · Chain · Visitor</text>

  <rect x="444" y="225" width="182" height="46" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="535" y="245" text-anchor="middle" font-size="9.5" fill="var(--text)">Outbox · Saga · Breaker</text>
  <text x="535" y="260" text-anchor="middle" font-size="8.5" fill="var(--dim)">CQRS · Strangler Fig · ACL</text>
</g>""",
        ),
    },
    "api-design": {
        "id": "api-design",
        "eyebrow": "CYCLE DE VIE / CONTRACT FIRST",
        "title": "De la spécification OpenAPI à l'évolution sans rupture",
        "caption": "OPENAPI SPEC → MOCK PARALLÈLE → TESTS DE CONTRAT → DIFF & VERSIONING",
        "svg": _svg(
            "api-design",
            "0 0 640 285",
            "Cycle de vie Contract First d'une API REST",
            "Pipeline en cinq étapes d'OpenAPI vers le mock, les tests de contrat, le diff de compatibilité et la dépréciation maîtrisée.",
            """<g stroke="var(--accent)" stroke-width="1.6" fill="none">
  <path d="M126 78 H154 M262 78 H290 M398 78 H426 M534 78 H562"/>
  <path d="M562 110 V146 H74 V178" stroke="var(--line)" stroke-dasharray="4 4"/>
</g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" text-anchor="middle">
  <rect x="18" y="42" width="108" height="72" rx="10" fill="var(--panel2)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="72" y="67" font-size="10" font-weight="700" fill="var(--accent)">01 SPEC</text>
  <text x="72" y="84" font-size="10.5" fill="var(--text)">OpenAPI 3.1</text>
  <text x="72" y="100" font-size="9" fill="var(--dim)">Revue clients</text>

  <rect x="154" y="42" width="108" height="72" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="208" y="67" font-size="10" font-weight="700" fill="var(--accent2)">02 MOCK</text>
  <text x="208" y="84" font-size="10.5" fill="var(--text)">Dev parallèle</text>
  <text x="208" y="100" font-size="9" fill="var(--dim)">Exemples réels</text>

  <rect x="290" y="42" width="108" height="72" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="344" y="67" font-size="10" font-weight="700" fill="var(--accent2)">03 CODE</text>
  <text x="344" y="84" font-size="10.5" fill="var(--text)">Implémentation</text>
  <text x="344" y="100" font-size="9" fill="var(--dim)">DTO isolés</text>

  <rect x="426" y="42" width="108" height="72" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="480" y="67" font-size="10" font-weight="700" fill="var(--accent)">04 DIFF CI</text>
  <text x="480" y="84" font-size="10.5" fill="var(--text)">Anti-rupture</text>
  <text x="480" y="100" font-size="9" fill="var(--dim)">Tests contrat</text>

  <rect x="562" y="42" width="64" height="72" rx="10" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="594" y="72" font-size="10" font-weight="700" fill="var(--accent)">05</text>
  <text x="594" y="90" font-size="10" fill="var(--text)">PROD</text>
</g>
<g transform="translate(18,176)" font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect width="292" height="90" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <text x="16" y="24" font-size="10.5" font-weight="700" fill="var(--accent)">Idempotence &amp; Concurrence</text>
  <text x="16" y="44" font-size="10" fill="var(--muted)">• Idempotency-Key + hash du payload</text>
  <text x="16" y="61" font-size="10" fill="var(--muted)">• ETag / If-Match → 412 Precondition</text>
  <text x="16" y="78" font-size="10" fill="var(--muted)">• Cursor pagination sur listes vivantes</text>

  <rect x="312" y="0" width="296" height="90" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <text x="328" y="24" font-size="10.5" font-weight="700" fill="var(--accent2)">Erreurs RFC 9457 (Problem Details)</text>
  <text x="328" y="44" font-size="10" fill="var(--muted)">• type, title, status, detail, instance</text>
  <text x="328" y="61" font-size="10" fill="var(--muted)">• trace_id corrélé sans stack trace</text>
  <text x="328" y="78" font-size="10" fill="var(--muted)">• Changements additifs avant /v2</text>
</g>""",
        ),
    },
    "data": {
        "id": "data",
        "eyebrow": "ÉVOLUTION ZÉRO-DOWNTIME / DATA & EVENTS",
        "title": "Migrations Expand-Migrate-Contract & Transactional Outbox",
        "caption": "COMPATIBILITÉ SCHÉMA · ÉCRITURE ATOMIQUE · PUBLICATION FIABLE",
        "svg": _svg(
            "data",
            "0 0 640 300",
            "Stratégie Expand Migrate Contract et pattern Outbox",
            "Trois phases de migration sans interruption suivies du flux atomique Base, Outbox, Relay et Consommateur idempotent.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="18" y="18" width="188" height="106" rx="10" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="34" y="40" font-size="10.5" font-weight="700" fill="var(--accent)">1. EXPAND</text>
  <text x="34" y="60" font-size="10" fill="var(--text)">Ajouter colonne nullable</text>
  <text x="34" y="77" font-size="10" fill="var(--muted)">Double écriture V1 + V2</text>
  <text x="34" y="94" font-size="9.5" fill="var(--dim)">Ancien code compatible</text>

  <rect x="226" y="18" width="188" height="106" rx="10" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="242" y="40" font-size="10.5" font-weight="700" fill="var(--accent2)">2. MIGRATE</text>
  <text x="242" y="60" font-size="10" fill="var(--text)">Backfill par lots bornés</text>
  <text x="242" y="77" font-size="10" fill="var(--muted)">Bascule lectures vers V2</text>
  <text x="242" y="94" font-size="9.5" fill="var(--dim)">Vérifier parité données</text>

  <rect x="434" y="18" width="188" height="106" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="450" y="40" font-size="10.5" font-weight="700" fill="var(--text)">3. CONTRACT</text>
  <text x="450" y="60" font-size="10" fill="var(--text)">Poser NOT NULL / contraintes</text>
  <text x="450" y="77" font-size="10" fill="var(--muted)">Supprimer ancienne colonne</text>
  <text x="450" y="94" font-size="9.5" fill="var(--dim)">Après fin clients V1</text>

  <path d="M206 71 H224 M414 71 H432" stroke="var(--accent)" stroke-width="2"/>

  <rect x="18" y="148" width="604" height="134" rx="12" fill="var(--panel)" stroke="var(--line)"/>
  <text x="34" y="172" font-size="10.5" font-weight="700" fill="var(--accent)">TRANSACTIONAL OUTBOX (Cohérence SQL ↔ Kafka)</text>
  <rect x="34" y="188" width="132" height="72" rx="8" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="100" y="212" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">1 Transaction</text>
  <text x="100" y="230" text-anchor="middle" font-size="9.5" fill="var(--muted)">INSERT Order</text>
  <text x="100" y="245" text-anchor="middle" font-size="9.5" fill="var(--accent)">+ INSERT Outbox</text>

  <path d="M166 224 H208" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="208" y="196" width="122" height="56" rx="8" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="269" y="220" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">CDC / Relay</text>
  <text x="269" y="236" text-anchor="middle" font-size="9.5" fill="var(--dim)">Debezium / Poll</text>

  <path d="M330 224 H372" stroke="var(--accent2)" stroke-width="1.8"/>
  <rect x="372" y="196" width="108" height="56" rx="8" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="426" y="220" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">Topic Kafka</text>
  <text x="426" y="236" text-anchor="middle" font-size="9.5" fill="var(--dim)">Clé = AggregateId</text>

  <path d="M480 224 H514" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="514" y="196" width="94" height="56" rx="8" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="561" y="220" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Consumer</text>
  <text x="561" y="236" text-anchor="middle" font-size="9.5" fill="var(--accent)">Idempotent + DLQ</text>
</g>""",
        ),
    },
    "clean-code": {
        "id": "clean-code",
        "eyebrow": "MATRICE STRUCTURELLE / COHÉSION & COUPLAGE",
        "title": "Trouver l'équilibre entre spaghetti et sur-abstraction",
        "caption": "FORTE COHÉSION + FAIBLE COUPLAGE = COÛT DE CHANGEMENT MINIMAL",
        "svg": _svg(
            "clean-code",
            "0 0 640 300",
            "Matrice Couplage versus Cohésion",
            "Quatre quadrants montrant la zone cible de forte cohésion et faible couplage face au code spaghetti, à l'émiettement et au monolithe fragile.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="96" y="26" width="244" height="114" rx="10" fill="var(--panel2)" stroke="var(--accent)" stroke-width="2"/>
  <rect x="352" y="26" width="244" height="114" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <rect x="96" y="152" width="244" height="114" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <rect x="352" y="152" width="244" height="114" rx="10" fill="var(--panel)" stroke="var(--danger)" stroke-opacity="0.6"/>

  <text x="218" y="54" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">ZONE CIBLE : MODULAIRE</text>
  <text x="218" y="76" text-anchor="middle" font-size="10" fill="var(--text)">Modules autonomes, invariants clairs</text>
  <text x="218" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">SRP · Tell, don't ask · Tests rapides</text>
  <rect x="150" y="108" width="136" height="20" rx="5" fill="var(--accent)" opacity="0.16"/>
  <text x="218" y="122" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">Évolution localisée</text>

  <text x="474" y="54" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">MONOLITHE FRAGILE</text>
  <text x="474" y="78" text-anchor="middle" font-size="10" fill="var(--muted)">Logique groupée mais</text>
  <text x="474" y="95" text-anchor="middle" font-size="10" fill="var(--muted)">dépendances croisées partout</text>
  <text x="474" y="118" text-anchor="middle" font-size="9.5" fill="var(--dim)">Effets de bord en cascade</text>

  <text x="218" y="180" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">SUR-ABSTRACTION</text>
  <text x="218" y="204" text-anchor="middle" font-size="10" fill="var(--muted)">Micro-fonctions et interfaces</text>
  <text x="218" y="221" text-anchor="middle" font-size="10" fill="var(--muted)">fragmentant une règle simple</text>
  <text x="218" y="244" text-anchor="middle" font-size="9.5" fill="var(--dim)">DRY prématuré (Rule of Three)</text>

  <text x="474" y="180" text-anchor="middle" font-size="11" font-weight="700" fill="var(--danger)">BIG BALL OF MUD</text>
  <text x="474" y="204" text-anchor="middle" font-size="10" fill="var(--muted)">Code spaghetti, état mutable</text>
  <text x="474" y="221" text-anchor="middle" font-size="10" fill="var(--muted)">global et logique dispersée</text>
  <text x="474" y="244" text-anchor="middle" font-size="9.5" fill="var(--danger)">Dette critique bloquante</text>

  <text x="346" y="288" text-anchor="middle" font-size="10.5" fill="var(--muted)">Couplage externe : Faible ← —————————— → Fort</text>
  <text x="42" y="146" text-anchor="middle" transform="rotate(-90 42 146)" font-size="10.5" fill="var(--muted)">Cohésion interne : Faible → Forte</text>
</g>""",
        ),
    },
    "conventions": {
        "id": "conventions",
        "eyebrow": "WORKFLOW GIT / TRUNK & SEMVER",
        "title": "Branches courtes, Conventional Commits et releases lisibles",
        "caption": "MAIN PROTÉGÉE · AUTOMATISATION FORMATAGE · HISTORIQUE EXPLOITABLE",
        "svg": _svg(
            "conventions",
            "0 0 640 270",
            "Flux Git Trunk-Based avec Conventional Commits et SemVer",
            "Graphe Git montrant la branche main protégée, deux branches courtes de feature et fix, les commits normalisés et les tags de version.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <line x1="48" y1="125" x2="592" y2="125" stroke="var(--accent)" stroke-width="3"/>
  <path d="M108 125 C124 125 130 62 152 62 H256 C278 62 284 125 300 125" fill="none" stroke="var(--accent2)" stroke-width="2"/>
  <path d="M350 125 C366 125 372 192 394 192 H472 C494 192 500 125 516 125" fill="none" stroke="var(--warn)" stroke-width="2"/>

  <g fill="var(--panel)" stroke-width="2.5">
    <circle cx="72" cy="125" r="8" stroke="var(--accent)"/>
    <circle cx="108" cy="125" r="8" stroke="var(--accent)"/>
    <circle cx="176" cy="62" r="7" stroke="var(--accent2)"/>
    <circle cx="234" cy="62" r="7" stroke="var(--accent2)"/>
    <circle cx="300" cy="125" r="9" stroke="var(--accent)" fill="var(--accent)"/>
    <circle cx="350" cy="125" r="8" stroke="var(--accent)"/>
    <circle cx="416" cy="192" r="7" stroke="var(--warn)"/>
    <circle cx="516" cy="125" r="9" stroke="var(--accent)" fill="var(--accent)"/>
    <circle cx="576" cy="125" r="9" stroke="var(--accent2)"/>
  </g>

  <rect x="44" y="144" width="66" height="22" rx="5" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="77" y="159" text-anchor="middle" font-size="10" fill="var(--text)">v1.1.0</text>

  <rect x="134" y="20" width="152" height="26" rx="6" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="210" y="37" text-anchor="middle" font-size="9.5" fill="var(--accent2)">feat(api): add search</text>

  <rect x="262" y="144" width="76" height="22" rx="5" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="300" y="159" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">v1.2.0</text>

  <rect x="358" y="210" width="144" height="26" rx="6" fill="var(--panel2)" stroke="var(--warn)"/>
  <text x="430" y="227" text-anchor="middle" font-size="9.5" fill="var(--warn)">fix(auth): token exp</text>

  <rect x="478" y="144" width="76" height="22" rx="5" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="516" y="159" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">v1.2.1</text>

  <rect x="540" y="72" width="84" height="32" rx="6" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="582" y="86" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">feat!: v2.0.0</text>
  <text x="582" y="98" text-anchor="middle" font-size="8.5" fill="var(--dim)">Breaking</text>

  <text x="320" y="256" text-anchor="middle" font-size="10" fill="var(--muted)">Formatters en CI (Spotless · Prettier · ESLint · EditorConfig) = 0 débat de style en PR</text>
</g>""",
        ),
    },
    "java-spring": {
        "id": "java-spring",
        "eyebrow": "EXECUTION PIPELINE / SPRING BOOT",
        "title": "Traversée d'une requête et frontière @Transactional",
        "caption": "PROXY TRANSACTIONNEL · AUTO-INVOCATION · ISOLATION DES PORTS",
        "svg": _svg(
            "java-spring",
            "0 0 640 295",
            "Pipeline d'exécution Spring Boot et proxy transactionnel",
            "Chemin d'une requête HTTP à travers les filtres, le contrôleur, le proxy Spring Transaction, le cas d'usage et le repository SQL.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <g stroke="var(--accent)" stroke-width="1.6" fill="none">
    <path d="M104 92 H132 M224 92 H252 M348 92 H376 M476 92 H504"/>
  </g>
  <rect x="16" y="58" width="88" height="68" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="60" y="86" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Filter</text>
  <text x="60" y="103" text-anchor="middle" font-size="9" fill="var(--dim)">Auth / Trace</text>

  <rect x="132" y="58" width="92" height="68" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="178" y="86" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Controller</text>
  <text x="178" y="103" text-anchor="middle" font-size="9" fill="var(--dim)">DTO &amp; HTTP</text>

  <rect x="252" y="42" width="96" height="100" rx="10" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="300" y="68" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">AOP Proxy</text>
  <text x="300" y="86" text-anchor="middle" font-size="9.5" fill="var(--text)">BEGIN /</text>
  <text x="300" y="101" text-anchor="middle" font-size="9.5" fill="var(--text)">COMMIT</text>
  <text x="300" y="126" text-anchor="middle" font-size="8.5" fill="var(--dim)">@Transactional</text>

  <rect x="376" y="58" width="100" height="68" rx="9" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="426" y="86" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">Use Case</text>
  <text x="426" y="103" text-anchor="middle" font-size="9" fill="var(--dim)">Sans état</text>

  <rect x="504" y="58" width="120" height="68" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="564" y="86" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Repository</text>
  <text x="564" y="103" text-anchor="middle" font-size="9" fill="var(--dim)">HikariCP → SQL</text>

  <rect x="16" y="168" width="296" height="106" rx="10" fill="var(--panel)" stroke="var(--danger)" stroke-opacity="0.7"/>
  <text x="32" y="192" font-size="10.5" font-weight="700" fill="var(--danger)">PIÈGE : Auto-invocation</text>
  <text x="32" y="213" font-size="10" fill="var(--muted)">this.methodeTx() contourne le proxy</text>
  <text x="32" y="231" font-size="10" fill="var(--muted)">→ Pas de rollback / Pas d'isolation</text>
  <text x="32" y="252" font-size="9.5" fill="var(--dim)">Fix : séparer en beans ou TransactionTemplate</text>

  <rect x="328" y="168" width="296" height="106" rx="10" fill="var(--panel)" stroke="var(--accent)"/>
  <text x="344" y="192" font-size="10.5" font-weight="700" fill="var(--accent)">RÈGLE D'OR BACKEND</text>
  <text x="344" y="213" font-size="10" fill="var(--muted)">• Jamais d'appel HTTP dans une TX SQL</text>
  <text x="344" y="231" font-size="10" fill="var(--muted)">• readOnly = true sur lectures pures</text>
  <text x="344" y="252" font-size="9.5" fill="var(--dim)">• Injection constructeur uniquement</text>
</g>""",
        ),
    },
    "frontend": {
        "id": "frontend",
        "eyebrow": "RENDERING PIPELINE / CORE WEB VITALS",
        "title": "Critical Rendering Path et budget de performance",
        "caption": "LCP ≤ 2,5 s · INP ≤ 200 ms · CLS ≤ 0,1 · ACCESSIBILITÉ NATIF",
        "svg": _svg(
            "frontend",
            "0 0 640 285",
            "Critical Rendering Path et métriques Core Web Vitals",
            "Pipeline de rendu du navigateur de HTML/CSS/JS jusqu'au composite GPU associé aux trois seuils Core Web Vitals.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <g stroke="var(--accent)" stroke-width="1.6" fill="none">
    <path d="M116 80 H140 M236 80 H260 M356 80 H380 M476 80 H500"/>
  </g>
  <rect x="18" y="48" width="98" height="64" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="67" y="75" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">HTML / CSS</text>
  <text x="67" y="93" text-anchor="middle" font-size="9" fill="var(--dim)">DOM + CSSOM</text>

  <rect x="140" y="48" width="96" height="64" rx="9" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="188" y="75" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">Render Tree</text>
  <text x="188" y="93" text-anchor="middle" font-size="9" fill="var(--dim)">Signals / État</text>

  <rect x="260" y="48" width="96" height="64" rx="9" fill="var(--panel2)" stroke="var(--warn)"/>
  <text x="308" y="75" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">Layout</text>
  <text x="308" y="93" text-anchor="middle" font-size="9" fill="var(--dim)">Éviter reflow</text>

  <rect x="380" y="48" width="96" height="64" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="428" y="75" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Paint</text>
  <text x="428" y="93" text-anchor="middle" font-size="9" fill="var(--dim)">Pixels &amp; polices</text>

  <rect x="500" y="48" width="122" height="64" rx="9" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="561" y="75" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">Composite</text>
  <text x="561" y="93" text-anchor="middle" font-size="9" fill="var(--dim)">GPU transform</text>

  <rect x="18" y="148" width="192" height="114" rx="10" fill="var(--panel)" stroke="var(--accent)"/>
  <text x="34" y="174" font-size="11" font-weight="700" fill="var(--accent)">LCP ≤ 2,5 s</text>
  <text x="34" y="195" font-size="10" fill="var(--text)">Chargement perçu</text>
  <text x="34" y="216" font-size="9.5" fill="var(--muted)">Lazy routes, images</text>
  <text x="34" y="233" font-size="9.5" fill="var(--muted)">optimisées, preload</text>

  <rect x="224" y="148" width="192" height="114" rx="10" fill="var(--panel)" stroke="var(--accent2)"/>
  <text x="240" y="174" font-size="11" font-weight="700" fill="var(--accent2)">INP ≤ 200 ms</text>
  <text x="240" y="195" font-size="10" fill="var(--text)">Réactivité saisie</text>
  <text x="240" y="216" font-size="9.5" fill="var(--muted)">Main thread libre,</text>
  <text x="240" y="233" font-size="9.5" fill="var(--muted)">Signals, OnPush</text>

  <rect x="430" y="148" width="192" height="114" rx="10" fill="var(--panel)" stroke="var(--warn)"/>
  <text x="446" y="174" font-size="11" font-weight="700" fill="var(--warn)">CLS ≤ 0,1</text>
  <text x="446" y="195" font-size="10" fill="var(--text)">Stabilité visuelle</text>
  <text x="446" y="216" font-size="9.5" fill="var(--muted)">Dimensions réservées,</text>
  <text x="446" y="233" font-size="9.5" fill="var(--muted)">font-display swap</text>
</g>""",
        ),
    },
    "graphql-bff": {
        "id": "graphql-bff",
        "eyebrow": "COMPOSITION DE DONNÉES / BFF & GRAPHQL",
        "title": "Fédération des schémas et prévention du N+1",
        "caption": "CLIENTS → BFF / ROUTER → SOUS-GRAPHES DOMAINES + DATALOADER BATCHING",
        "svg": _svg(
            "graphql-bff",
            "0 0 640 290",
            "Architecture BFF et GraphQL Federation avec DataLoader",
            "Les clients Web et Mobile interrogent un routeur GraphQL qui agrège les sous-graphes Orders, Catalog et Identity en groupant les requêtes via DataLoader.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <g stroke="var(--line)" stroke-width="1.5" fill="none">
    <path d="M126 78 L206 132"/>
    <path d="M126 208 L206 154"/>
    <path d="M342 132 L428 66" stroke="var(--accent)"/>
    <path d="M342 143 H428" stroke="var(--accent)"/>
    <path d="M342 154 L428 220" stroke="var(--accent2)"/>
  </g>
  <rect x="18" y="46" width="108" height="62" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="72" y="73" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Web App</text>
  <text x="72" y="90" text-anchor="middle" font-size="9" fill="var(--dim)">Query ciblée</text>

  <rect x="18" y="178" width="108" height="62" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="72" y="205" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Mobile</text>
  <text x="72" y="222" text-anchor="middle" font-size="9" fill="var(--dim)">Payload réduit</text>

  <rect x="206" y="94" width="136" height="98" rx="12" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="274" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">BFF / Router</text>
  <text x="274" y="142" text-anchor="middle" font-size="9.5" fill="var(--text)">Depth &amp; Cost Limit</text>
  <text x="274" y="159" text-anchor="middle" font-size="9.5" fill="var(--muted)">Auth + DataLoader</text>
  <text x="274" y="176" text-anchor="middle" font-size="8.5" fill="var(--dim)">Anti-N+1 par requête</text>

  <rect x="428" y="34" width="194" height="58" rx="9" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="525" y="58" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">Subgraph Orders</text>
  <text x="525" y="76" text-anchor="middle" font-size="9" fill="var(--muted)">WHERE id IN (...) · 1 appel</text>

  <rect x="428" y="114" width="194" height="58" rx="9" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="525" y="138" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Subgraph Catalog</text>
  <text x="525" y="156" text-anchor="middle" font-size="9" fill="var(--muted)">@key(fields: "sku")</text>

  <rect x="428" y="194" width="194" height="58" rx="9" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="525" y="218" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">Service Identity</text>
  <text x="525" y="236" text-anchor="middle" font-size="9" fill="var(--muted)">Contrôle champ/objet</text>
</g>""",
        ),
    },
    "testing": {
        "id": "testing",
        "eyebrow": "TESTING TROPHY / STRATÉGIE PAR RISQUE",
        "title": "Équilibrer vitesse d'exécution et niveau de preuve",
        "caption": "STATIQUE → UNITAIRE → INTÉGRATION (COEUR) → CONTRAT → E2E CRITIQUE",
        "svg": _svg(
            "testing",
            "0 0 640 295",
            "Trophée des tests logiciels",
            "Représentation en trophée des cinq couches de tests : statique, unitaire, intégration majoritaire, contrat et E2E ciblés.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <polygon points="150,24 390,24 352,66 188,66" fill="var(--panel2)" stroke="var(--warn)" stroke-width="1.5"/>
  <polygon points="188,72 352,72 396,120 144,120" fill="var(--panel2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <polygon points="122,126 418,126 392,196 148,196" fill="var(--panel)" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="164,202 376,202 356,242 184,242" fill="var(--panel2)" stroke="var(--line)" stroke-width="1.5"/>
  <rect x="148" y="248" width="244" height="30" rx="6" fill="var(--panel2)" stroke="var(--line)"/>

  <text x="270" y="49" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">E2E CRITIQUE (Playwright)</text>
  <text x="270" y="100" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">CONTRATS (OpenAPI / Pact)</text>
  <text x="270" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">INTÉGRATION &amp; COMPOSANT</text>
  <text x="270" y="176" text-anchor="middle" font-size="9.5" fill="var(--muted)">Testcontainers · SQL · Transactions</text>
  <text x="270" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">UNITAIRE &amp; MUTATION (PIT)</text>
  <text x="270" y="267" text-anchor="middle" font-size="10" fill="var(--dim)">ANALYSE STATIQUE · TYPAGE · LINT</text>

  <line x1="452" y1="265" x2="452" y2="35" stroke="var(--accent)" stroke-width="1.8"/>
  <polygon points="448,38 452,28 456,38" fill="var(--accent)"/>
  <text x="466" y="48" font-size="10" font-weight="700" fill="var(--accent)">Réalisme ↑</text>
  <text x="466" y="65" font-size="9.5" fill="var(--muted)">Coût &amp; latence ↑</text>

  <line x1="92" y1="35" x2="92" y2="265" stroke="var(--accent2)" stroke-width="1.8"/>
  <polygon points="88,262 92,272 96,262" fill="var(--accent2)"/>
  <text x="54" y="150" text-anchor="middle" transform="rotate(-90 54 150)" font-size="10" font-weight="700" fill="var(--accent2)">Vitesse &amp; isolation ↑</text>

  <rect x="464" y="128" width="160" height="72" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="544" y="150" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Règle clé</text>
  <text x="544" y="168" text-anchor="middle" font-size="9" fill="var(--muted)">Zéro flake toléré.</text>
  <text x="544" y="184" text-anchor="middle" font-size="9" fill="var(--muted)">Mocks aux frontières.</text>
</g>""",
        ),
    },
    "nfr": {
        "id": "nfr",
        "eyebrow": "LATENCE & ERROR BUDGET / SLO",
        "title": "Pourquoi la moyenne trompe et comment piloter le budget d'erreur",
        "caption": "DISTRIBUTION LONGUE TRAÎNE (P50 / P95 / P99) · BUDGET 43 MIN / MOIS À 99,9 %",
        "svg": _svg(
            "nfr",
            "0 0 640 290",
            "Courbe de distribution de latence et barre de budget d'erreur SLO",
            "Courbe asymétrique montrant la moyenne inférieure au p95 et au p99, accompagnée d'une barre de consommation du budget d'erreur.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <path d="M50 186 L50 170 C95 162 120 38 168 38 C218 38 245 142 340 164 C420 178 510 182 590 184 L590 186 Z" fill="var(--accent)" opacity="0.14"/>
  <path d="M50 170 C95 162 120 38 168 38 C218 38 245 142 340 164 C420 178 510 182 590 184" fill="none" stroke="var(--accent)" stroke-width="2.5"/>
  <line x1="42" y1="186" x2="600" y2="186" stroke="var(--line)" stroke-width="1.4"/>

  <line x1="168" y1="34" x2="168" y2="194" stroke="var(--text)" stroke-dasharray="3 3"/>
  <text x="168" y="24" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">p50 = 45ms</text>

  <line x1="226" y1="68" x2="226" y2="194" stroke="var(--dim)" stroke-dasharray="3 3"/>
  <text x="234" y="76" font-size="9.5" fill="var(--dim)">Moyenne (piège)</text>

  <line x1="360" y1="142" x2="360" y2="194" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="360" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">p95 = 240ms</text>

  <line x1="505" y1="164" x2="505" y2="194" stroke="var(--danger)" stroke-width="1.6"/>
  <text x="505" y="154" text-anchor="middle" font-size="10" font-weight="700" fill="var(--danger)">p99 = 890ms</text>

  <rect x="42" y="218" width="556" height="54" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="58" y="238" font-size="10" font-weight="700" fill="var(--text)">ERROR BUDGET SLO 99,9 % (30 jours = 43 min 12 s autorisées)</text>
  <rect x="58" y="248" width="522" height="12" rx="6" fill="var(--panel)" stroke="var(--line)"/>
  <rect x="58" y="248" width="350" height="12" rx="6" fill="var(--accent)"/>
  <rect x="408" y="248" width="90" height="12" fill="var(--warn)" opacity="0.8"/>
  <text x="580" y="238" text-anchor="end" font-size="9.5" fill="var(--warn)">Burn rate &gt; 2x → geler features</text>
</g>""",
        ),
    },
    "code-review": {
        "id": "code-review",
        "eyebrow": "REVUE EN 3 PASSES / CONVENTIONAL COMMENTS",
        "title": "Détecter les risques structurels avant le style",
        "caption": "CI AUTOMATIQUE → PASSE 1 ARCHITECTURE → PASSE 2 SÛRETÉ → PASSE 3 LISIBILITÉ",
        "svg": _svg(
            "code-review",
            "0 0 640 285",
            "Entonnoir de revue de code en trois passes",
            "Processus séquentiel filtrant d'abord par CI automatique puis en trois passes humaines : intention, exactitude/risques et maintenabilité.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="18" y="34" width="114" height="162" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="75" y="64" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--dim)">PR GATE</text>
  <text x="75" y="88" text-anchor="middle" font-size="9.5" fill="var(--muted)">Build vert</text>
  <text x="75" y="106" text-anchor="middle" font-size="9.5" fill="var(--muted)">Lint / Format</text>
  <text x="75" y="124" text-anchor="middle" font-size="9.5" fill="var(--muted)">Tests + SCA</text>
  <text x="75" y="156" text-anchor="middle" font-size="9" fill="var(--accent)">&lt; 400 lignes</text>
  <text x="75" y="172" text-anchor="middle" font-size="9" fill="var(--accent)">ciblées</text>

  <path d="M132 115 H158 M282 115 H308 M432 115 H458" stroke="var(--accent)" stroke-width="1.8"/>

  <rect x="158" y="46" width="124" height="138" rx="10" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="220" y="72" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">PASSE 1</text>
  <text x="220" y="92" text-anchor="middle" font-size="10" fill="var(--text)">Intention</text>
  <text x="220" y="114" text-anchor="middle" font-size="9" fill="var(--muted)">Besoin · Contrats</text>
  <text x="220" y="131" text-anchor="middle" font-size="9" fill="var(--muted)">Compatibilité</text>
  <text x="220" y="148" text-anchor="middle" font-size="9" fill="var(--muted)">Périmètre juste</text>

  <rect x="308" y="58" width="124" height="114" rx="10" fill="var(--panel)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="370" y="82" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">PASSE 2</text>
  <text x="370" y="101" text-anchor="middle" font-size="10" fill="var(--text)">Exactitude</text>
  <text x="370" y="121" text-anchor="middle" font-size="9" fill="var(--muted)">Invariants · SQL</text>
  <text x="370" y="138" text-anchor="middle" font-size="9" fill="var(--muted)">Concurrence · Auth</text>
  <text x="370" y="155" text-anchor="middle" font-size="9" fill="var(--muted)">Cas limites</text>

  <rect x="458" y="70" width="164" height="90" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="540" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">PASSE 3</text>
  <text x="540" y="113" text-anchor="middle" font-size="10" fill="var(--muted)">Maintenabilité</text>
  <text x="540" y="132" text-anchor="middle" font-size="9" fill="var(--dim)">Nommage · Logs · Docs</text>
  <text x="540" y="148" text-anchor="middle" font-size="9" fill="var(--accent)">Merge prêt ✓</text>

  <rect x="18" y="216" width="604" height="48" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="320" y="236" text-anchor="middle" font-size="10" fill="var(--text)">Conventional Comments : [blocking] · [suggestion] · [question] · [nitpick] · [praise]</text>
  <text x="320" y="253" text-anchor="middle" font-size="9.5" fill="var(--muted)">Toujours expliquer le risque ou le pourquoi, jamais imposer une préférence personnelle.</text>
</g>""",
        ),
    },
    "digital-quality": {
        "id": "digital-quality",
        "eyebrow": "MATURITÉ TRANSVERSE / RADAR 6 AXES",
        "title": "Évaluer un parcours sur six dimensions non compensables",
        "caption": "UX/UI · PERF FRONT · ARCHITECTURE · CYBERSÉCURITÉ · DATA · ACCESSIBILITÉ",
        "svg": _svg(
            "digital-quality",
            "0 0 640 300",
            "Diagramme radar à six dimensions de qualité numérique",
            "Radar hexagonal mesurant UX/UI, Frontend, Architecture, Cybersécurité, Data et Accessibilité avec grille de score et seuils bloquants.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <g transform="translate(195,150)" fill="none" stroke="var(--line)">
    <polygon points="0,-105 91,-52 91,52 0,105 -91,52 -91,-52" stroke-width="1"/>
    <polygon points="0,-70 61,-35 61,35 0,70 -61,35 -61,-35" stroke-width="1" stroke-dasharray="3 3"/>
    <polygon points="0,-35 30,-17 30,17 0,35 -30,17 -30,-17" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="0" y1="-105" x2="0" y2="105"/><line x1="-91" y1="-52" x2="91" y2="52"/><line x1="-91" y1="52" x2="91" y2="-52"/>
    <polygon points="0,-84 74,-42 64,37 0,90 -78,45 -68,-39" fill="var(--accent)" fill-opacity="0.2" stroke="var(--accent)" stroke-width="2.2"/>
    <text x="0" y="-116" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">UX / UI</text>
    <text x="102" y="-52" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Perf Front</text>
    <text x="102" y="56" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Architecture</text>
    <text x="0" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">Cybersécurité</text>
    <text x="-102" y="56" text-anchor="end" font-size="10.5" font-weight="700" fill="var(--text)">Data / RGPD</text>
    <text x="-102" y="-52" text-anchor="end" font-size="10.5" font-weight="700" fill="var(--text)">Accessibilité</text>
  </g>
  <rect x="392" y="34" width="228" height="232" rx="12" fill="var(--panel)" stroke="var(--line)"/>
  <text x="410" y="62" font-size="11" font-weight="700" fill="var(--accent)">ÉCHELLE INDICATIVE / 5</text>
  <text x="410" y="88" font-size="10.5" fill="var(--accent)">Classe A : ≥ 4,7</text>
  <text x="410" y="110" font-size="10.5" fill="var(--text)">Classe B : 3,9 – 4,6</text>
  <text x="410" y="132" font-size="10.5" fill="var(--muted)">Classe C : 2,9 – 3,8</text>
  <text x="410" y="154" font-size="10.5" fill="var(--warn)">Classe D : 1,9 – 2,8</text>
  <text x="410" y="176" font-size="10.5" fill="var(--danger)">Classe E : &lt; 1,9</text>
  <line x1="410" y1="194" x2="602" y2="194" stroke="var(--line)"/>
  <text x="410" y="216" font-size="10" font-weight="700" fill="var(--danger)">Critère non compensable :</text>
  <text x="410" y="234" font-size="9.5" fill="var(--muted)">1 faille critique ou 0/5 en</text>
  <text x="410" y="250" text-anchor="start" font-size="9.5" fill="var(--muted)">accessibilité bloque la note.</text>
</g>""",
        ),
    },
    "cicd": {
        "id": "cicd",
        "eyebrow": "SUPPLY CHAIN / BUILD ONCE, PROMOTE MANY",
        "title": "Promotion d'artefact immuable de la PR à la production",
        "caption": "QUALITÉ & SÉCURITÉ PR → DIGEST SHA256 + SBOM → QUALIF → CANARY / ROLLBACK",
        "svg": _svg(
            "cicd",
            "0 0 640 280",
            "Pipeline CI/CD Build once promote many",
            "Chemin d'un commit validé par les portes PR, compilé en un artefact unique signé par digest avec SBOM, puis promu sans reconstruction en qualification et en production.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <g stroke="var(--accent)" stroke-width="1.8" fill="none">
    <path d="M132 104 H162 M288 104 H318 M444 104 H474"/>
  </g>
  <rect x="16" y="48" width="116" height="112" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="74" y="72" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">1. PR GATE</text>
  <text x="74" y="94" text-anchor="middle" font-size="9.5" fill="var(--muted)">Lint · Unit</text>
  <text x="74" y="112" text-anchor="middle" font-size="9.5" fill="var(--muted)">SAST · SCA</text>
  <text x="74" y="130" text-anchor="middle" font-size="9.5" fill="var(--muted)">Secrets · Diff</text>

  <rect x="162" y="38" width="126" height="132" rx="10" fill="var(--panel)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="225" y="64" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">2. BUILD ONCE</text>
  <rect x="180" y="78" width="90" height="44" rx="6" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="225" y="97" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">sha256:9f2a</text>
  <text x="225" y="113" text-anchor="middle" font-size="8.5" fill="var(--dim)">Immuable</text>
  <text x="225" y="142" text-anchor="middle" font-size="9.5" fill="var(--muted)">SBOM + Scan Trivy</text>
  <text x="225" y="158" text-anchor="middle" font-size="9.5" fill="var(--muted)">Signature OIDC</text>

  <rect x="318" y="48" width="126" height="112" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="381" y="72" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">3. QUALIF</text>
  <text x="381" y="94" text-anchor="middle" font-size="9.5" fill="var(--muted)">Même digest</text>
  <text x="381" y="112" text-anchor="middle" font-size="9.5" fill="var(--muted)">Migrations SQL</text>
  <text x="381" y="130" text-anchor="middle" font-size="9.5" fill="var(--muted)">Charge &amp; E2E</text>

  <rect x="474" y="48" width="150" height="112" rx="10" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="549" y="72" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">4. PRODUCTION</text>
  <text x="549" y="94" text-anchor="middle" font-size="9.5" fill="var(--text)">Canary 5% → 100%</text>
  <text x="549" y="112" text-anchor="middle" font-size="9.5" fill="var(--muted)">Smoke + SLO check</text>
  <text x="549" y="130" text-anchor="middle" font-size="9.5" fill="var(--warn)">Rollback / Forward</text>

  <rect x="16" y="196" width="608" height="62" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <text x="320" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">4 MÉTRIQUES DORA (Santé du système de livraison)</text>
  <text x="320" y="241" text-anchor="middle" font-size="10" fill="var(--muted)">Lead Time · Fréquence de déploiement · Change Failure Rate · MTTR</text>
</g>""",
        ),
    },
    "security": {
        "id": "security",
        "eyebrow": "DÉFENSE EN PROFONDEUR / SÉCURITÉ",
        "title": "Barrières concentriques et flux OIDC + PKCE",
        "caption": "EDGE WAF → AUTHZ SERVEUR → VALIDATION DOMAINE → CHIFFREMENT & SUPPLY CHAIN",
        "svg": _svg(
            "security",
            "0 0 640 300",
            "Défense en profondeur et couches de sécurité applicative",
            "Quatre anneaux de défense concentriques du périmètre réseau jusqu'aux données, accompagnés des contrôles clés.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="18" y="22" width="332" height="256" rx="20" fill="var(--panel2)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="184" y="45" text-anchor="middle" font-size="10" font-weight="700" fill="var(--dim)">1. PÉRIMÈTRE · TLS 1.3 · WAF · RATE LIMIT</text>

  <rect x="44" y="60" width="280" height="196" rx="16" fill="var(--panel)" stroke="var(--accent2)" stroke-width="1.5"/>
  <text x="184" y="83" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">2. IDENTITÉ · OIDC + PKCE · RBAC/ABAC</text>

  <rect x="72" y="98" width="224" height="136" rx="14" fill="var(--panel2)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="184" y="121" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">3. CODE · ALLOWLIST · SQL PARAMÉTRÉ</text>

  <rect x="104" y="138" width="160" height="72" rx="12" fill="var(--panel)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="184" y="168" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">4. DONNÉES</text>
  <text x="184" y="186" text-anchor="middle" font-size="9.5" fill="var(--text)">Argon2id · KMS · Audit</text>

  <rect x="372" y="22" width="250" height="120" rx="12" fill="var(--panel)" stroke="var(--line)"/>
  <text x="390" y="48" font-size="10.5" font-weight="700" fill="var(--accent)">THREAT MODELING (STRIDE)</text>
  <text x="390" y="70" font-size="9.5" fill="var(--muted)">Spoofing · Tampering</text>
  <text x="390" y="88" font-size="9.5" fill="var(--muted)">Repudiation · Info Disclosure</text>
  <text x="390" y="106" font-size="9.5" fill="var(--muted)">DoS · Elevation of Privilege</text>
  <text x="390" y="126" font-size="9" fill="var(--dim)">Tester les refus (401/403) en CI</text>

  <rect x="372" y="158" width="250" height="120" rx="12" fill="var(--panel)" stroke="var(--line)"/>
  <text x="390" y="184" font-size="10.5" font-weight="700" fill="var(--accent2)">SUPPLY CHAIN (SLSA)</text>
  <text x="390" y="206" font-size="9.5" fill="var(--muted)">• Lockfiles &amp; hashes vérifiés</text>
  <text x="390" y="224" font-size="9.5" fill="var(--muted)">• Actions épinglées au SHA</text>
  <text x="390" y="242" font-size="9.5" fill="var(--muted)">• Secrets hors Git, rotation</text>
  <text x="390" y="260" font-size="9.5" fill="var(--muted)">• Zéro secret dans un bundle</text>
</g>""",
        ),
    },
    "observability": {
        "id": "observability",
        "eyebrow": "DISTRIBUTED TRACING / OPENTELEMETRY",
        "title": "Waterfall d'une requête corrélée par trace_id",
        "caption": "SPANS HIÉRARCHIQUES · LOGS JSON CORRÉLÉS · MÉTRIQUES RED/USE",
        "svg": _svg(
            "observability",
            "0 0 640 295",
            "Waterfall de trace distribuée OpenTelemetry",
            "Chronologie des spans gateway, service orders, appel paiement en retry et requête SQL, corrélés par un trace_id unique.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="16" y="18" width="608" height="260" rx="12" fill="var(--panel)" stroke="var(--line)"/>
  <text x="34" y="42" font-size="10.5" font-weight="700" fill="var(--accent)">trace_id: 4bf92f3577b34da6a3ce929d0e0e4736</text>
  <text x="606" y="42" text-anchor="end" font-size="10" fill="var(--dim)">Durée totale : 248 ms</text>
  <line x1="16" y1="54" x2="624" y2="54" stroke="var(--line)"/>

  <g font-size="10" fill="var(--muted)">
    <text x="34" y="84">api-gateway</text>
    <text x="34" y="118">orders-svc</text>
    <text x="34" y="152">postgres SELECT</text>
    <text x="34" y="186">payment-http (timeout)</text>
    <text x="34" y="220">payment-http (retry 1)</text>
  </g>
  <line x1="210" y1="54" x2="210" y2="236" stroke="var(--line)"/>

  <rect x="222" y="70" width="380" height="18" rx="4" fill="var(--accent)" opacity="0.85"/>
  <text x="596" y="83" text-anchor="end" font-size="9.5" fill="var(--bg)" font-weight="700">248 ms</text>

  <rect x="234" y="104" width="352" height="18" rx="4" fill="var(--accent2)" opacity="0.85"/>
  <text x="580" y="117" text-anchor="end" font-size="9.5" fill="var(--bg)" font-weight="700">226 ms</text>

  <rect x="246" y="138" width="64" height="18" rx="4" fill="var(--accent)"/>
  <text x="318" y="151" font-size="9.5" fill="var(--muted)">18 ms</text>

  <rect x="318" y="172" width="142" height="18" rx="4" fill="var(--danger)"/>
  <text x="468" y="185" font-size="9.5" fill="var(--danger)">110 ms (504)</text>

  <rect x="470" y="206" width="106" height="18" rx="4" fill="var(--warn)"/>
  <text x="582" y="219" font-size="9.5" fill="var(--warn)">78 ms (200)</text>

  <line x1="16" y1="238" x2="624" y2="238" stroke="var(--line)"/>
  <text x="34" y="261" font-size="9.5" fill="var(--muted)">Corrélation : Logs JSON (trace_id) + Métriques RED (cardinalité bornée) + Runbook d'astreinte</text>
</g>""",
        ),
    },
    "project-framing": {
        "id": "project-framing",
        "eyebrow": "MODÉLISATION C4 / ZOOM D'ARCHITECTURE",
        "title": "Quatre niveaux d'abstraction pour cadrer sans noyer",
        "caption": "L1 CONTEXTE → L2 CONTENEURS → L3 COMPOSANTS → L4 CODE + ADR",
        "svg": _svg(
            "project-framing",
            "0 0 640 290",
            "Modèle C4 imbriqué sur quatre niveaux",
            "Quatre niveaux progressifs du modèle C4 : Contexte système, Conteneurs déployables, Composants internes et Code, complétés par DoR et ADR.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="18" y="22" width="386" height="246" rx="14" fill="var(--panel2)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="34" y="45" font-size="10.5" font-weight="700" fill="var(--dim)">L1 · CONTEXTE (Acteurs &amp; Systèmes externes)</text>

  <rect x="42" y="60" width="338" height="190" rx="12" fill="var(--panel)" stroke="var(--accent2)" stroke-width="1.5"/>
  <text x="58" y="83" font-size="10.5" font-weight="700" fill="var(--accent2)">L2 · CONTENEURS (SPA, API, DB, Broker)</text>

  <rect x="66" y="98" width="290" height="134" rx="10" fill="var(--panel2)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="82" y="121" font-size="10.5" font-weight="700" fill="var(--accent)">L3 · COMPOSANTS (Modules &amp; Ports)</text>

  <rect x="92" y="138" width="238" height="74" rx="8" fill="var(--panel)" stroke="var(--line)"/>
  <text x="211" y="169" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">L4 · CODE &amp; CONTRATS</text>
  <text x="211" y="190" text-anchor="middle" font-size="9.5" fill="var(--muted)">Classes, schémas OpenAPI, SQL</text>

  <rect x="422" y="22" width="200" height="114" rx="12" fill="var(--panel)" stroke="var(--line)"/>
  <text x="438" y="48" font-size="10.5" font-weight="700" fill="var(--accent)">CADRAGE &amp; DoR</text>
  <text x="438" y="70" font-size="9.5" fill="var(--muted)">• Epic : valeur &amp; périmètre</text>
  <text x="438" y="88" font-size="9.5" fill="var(--muted)">• Feature : NFR &amp; parcours</text>
  <text x="438" y="106" font-size="9.5" fill="var(--muted)">• Story : testable &amp; claire</text>
  <text x="438" y="124" font-size="9" fill="var(--dim)">Risques + coût BUILD/RUN</text>

  <rect x="422" y="154" width="200" height="114" rx="12" fill="var(--panel)" stroke="var(--accent2)"/>
  <text x="438" y="180" font-size="10.5" font-weight="700" fill="var(--accent2)">ADR (Décisions)</text>
  <text x="438" y="202" font-size="9.5" fill="var(--muted)">1. Contexte &amp; contraintes</text>
  <text x="438" y="220" font-size="9.5" fill="var(--muted)">2. Options comparées</text>
  <text x="438" y="238" font-size="9.5" fill="var(--muted)">3. Décision &amp; conséquences</text>
  <text x="438" y="256" font-size="9" fill="var(--dim)">Versionné avec le code</text>
</g>""",
        ),
    },
    "leadership": {
        "id": "leadership",
        "eyebrow": "ARBITRAGE TECHNIQUE / ONE-WAY VS TWO-WAY DOORS",
        "title": "Calibrer le niveau de preuve selon la réversibilité",
        "caption": "DÉCISIONS RÉVERSIBLES = EXPÉRIMENTER VITE · IRRÉVERSIBLES = ADR & REVUE",
        "svg": _svg(
            "leadership",
            "0 0 640 295",
            "Matrice Réversibilité versus Impact pour les décisions techniques",
            "Quatre quadrants croisant impact métier et réversibilité pour décider quand expérimenter rapidement et quand rédiger un ADR collégial.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <rect x="92" y="24" width="250" height="114" rx="10" fill="var(--panel2)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="354" y="24" width="250" height="114" rx="10" fill="var(--panel2)" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="92" y="150" width="250" height="114" rx="10" fill="var(--panel)" stroke="var(--line)"/>
  <rect x="354" y="150" width="250" height="114" rx="10" fill="var(--panel)" stroke="var(--accent2)"/>

  <text x="217" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">ONE-WAY DOOR · HAUT IMPACT</text>
  <text x="217" y="75" text-anchor="middle" font-size="10" fill="var(--text)">Modèle de données, contrat public</text>
  <text x="217" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">→ ADR formel, Design Review,</text>
  <text x="217" y="114" text-anchor="middle" font-size="9.5" fill="var(--muted)">prototypes &amp; benchmarks</text>

  <text x="479" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">TWO-WAY DOOR · HAUT IMPACT</text>
  <text x="479" y="75" text-anchor="middle" font-size="10" fill="var(--text)">Feature flag, algorithme isolé</text>
  <text x="479" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">→ Expérimenter en canary,</text>
  <text x="479" y="114" text-anchor="middle" font-size="9.5" fill="var(--muted)">mesurer SLI et ajuster</text>

  <text x="217" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="var(--dim)">COÛT DE SORTIE ÉLEVÉ</text>
  <text x="217" y="200" text-anchor="middle" font-size="10" fill="var(--muted)">Dépendance ou outil transverse</text>
  <text x="217" y="222" text-anchor="middle" font-size="9.5" fill="var(--dim)">→ Isoler derrière un port / IDR</text>

  <text x="479" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">DÉLÉGUER À L'ÉQUIPE</text>
  <text x="479" y="200" text-anchor="middle" font-size="10" fill="var(--muted)">Choix local réversible</text>
  <text x="479" y="222" text-anchor="middle" font-size="9.5" fill="var(--accent2)">→ Autonomie directe, 0 goulot</text>

  <text x="348" y="286" text-anchor="middle" font-size="10" fill="var(--muted)">Réversibilité : Difficile ← —————————— → Facile</text>
  <text x="40" y="146" text-anchor="middle" transform="rotate(-90 40 146)" font-size="10" fill="var(--muted)">Impact produit : Faible → Élevé</text>
</g>""",
        ),
    },
    "agentic": {
        "id": "agentic",
        "eyebrow": "WORKFLOW AGENTIQUE / HUMAN-IN-THE-LOOP",
        "title": "Boucle d'ingénierie assistée par IA avec preuves vérifiables",
        "caption": "INSTRUCTIONS VERSIONNÉES → PLAN → DIFF BORNÉ → TESTS → REVUE HUMAINE",
        "svg": _svg(
            "agentic",
            "0 0 640 295",
            "Boucle de travail agentique supervisée par l'humain",
            "Cycle itératif partant des instructions versionnées vers l'analyse, la modification bornée, la vérification automatique et la validation humaine obligatoire.",
            """<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace">
  <g stroke="var(--accent)" stroke-width="1.8" fill="none">
    <path d="M138 72 H174 M296 72 H332 M454 72 H490"/>
    <path d="M554 114 V166 H468"/>
    <path d="M332 192 H276"/>
    <path d="M150 192 H78 V114" stroke-dasharray="4 4"/>
  </g>
  <rect x="18" y="34" width="120" height="76" rx="10" fill="var(--panel2)" stroke="var(--accent2)"/>
  <text x="78" y="60" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">1. CONTEXTE</text>
  <text x="78" y="78" text-anchor="middle" font-size="9.5" fill="var(--text)">Instructions</text>
  <text x="78" y="94" text-anchor="middle" font-size="8.5" fill="var(--dim)">&amp; Skills repo</text>

  <rect x="174" y="34" width="122" height="76" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="235" y="60" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">2. PLAN</text>
  <text x="235" y="78" text-anchor="middle" font-size="9.5" fill="var(--muted)">Périmètre clair</text>
  <text x="235" y="94" text-anchor="middle" font-size="8.5" fill="var(--dim)">Moindre privilège</text>

  <rect x="332" y="34" width="122" height="76" rx="10" fill="var(--panel2)" stroke="var(--line)"/>
  <text x="393" y="60" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">3. DIFF BORNÉ</text>
  <text x="393" y="78" text-anchor="middle" font-size="9.5" fill="var(--muted)">Code + Tests</text>
  <text x="393" y="94" text-anchor="middle" font-size="8.5" fill="var(--dim)">0 secret exposé</text>

  <rect x="490" y="34" width="132" height="76" rx="10" fill="var(--panel2)" stroke="var(--accent)"/>
  <text x="556" y="60" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">4. PREUVES</text>
  <text x="556" y="78" text-anchor="middle" font-size="9.5" fill="var(--text)">Tests · Lint</text>
  <text x="556" y="94" text-anchor="middle" font-size="8.5" fill="var(--dim)">Exécution réelle</text>

  <rect x="332" y="152" width="136" height="80" rx="12" fill="var(--panel)" stroke="var(--accent)" stroke-width="2"/>
  <text x="400" y="180" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">5. HUMAIN</text>
  <text x="400" y="198" text-anchor="middle" font-size="9.5" fill="var(--text)">Revue du diff</text>
  <text x="400" y="215" text-anchor="middle" font-size="9" fill="var(--muted)">Responsabilité</text>

  <rect x="150" y="160" width="126" height="64" rx="10" fill="var(--panel2)" stroke="var(--warn)"/>
  <text x="213" y="186" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">GARDE-FOUS</text>
  <text x="213" y="204" text-anchor="middle" font-size="9" fill="var(--muted)">Prompt injection</text>
  <text x="213" y="216" text-anchor="middle" font-size="9" fill="var(--muted)">&amp; actions sensibles</text>

  <text x="320" y="268" text-anchor="middle" font-size="10" fill="var(--muted)">L'IA propose et accélère ; l'ingénieur vérifie, comprend et assume la mise en production.</text>
</g>""",
        ),
    },
}
