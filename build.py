"""Générateur statique d'Engineering Atlas."""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

import mistune

from content.catalog import CATEGORIES, GUIDES, RULES
from content.diagrams import DIAGRAMS

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
OUT.mkdir(exist_ok=True)
(OUT / "assets").mkdir(exist_ok=True)

E = html.escape
markdown = mistune.create_markdown(escape=True, plugins=["table", "strikethrough"])

GITHUB_PROFILE = "https://github.com/soleanos"

PROJECTS = [
    {
        "key": "java-spring-kafka-dev-kit",
        "title": "Java / Spring Boot / Kafka Dev Kit",
        "group": "kit",
        "stack": "Java · Spring Boot · Kafka · Mise",
        "accent": "stack",
        "icon": "</>",
        "url": "https://github.com/soleanos/java-spring-kafka-dev-kit",
        "desc": "Socle de développement local reproductible piloté par Mise : Java, Spring Boot, Kafka et base de données (Docker optionnel).",
    },
    {
        "key": "java-springboot-pom-parent",
        "title": "Java Spring Boot POM Parent",
        "group": "kit",
        "stack": "Maven · Java · Spring Boot BOM",
        "accent": "architecture",
        "icon": "◇",
        "url": "https://github.com/soleanos/java-springboot-pom-parent",
        "desc": "POM parent Maven centralisant les versions (Bill of Materials), les plugins qualité et deux services de démonstration.",
    },
    {
        "key": "tech-debt-agent-kit",
        "title": "Tech Debt Agent Kit",
        "group": "kit",
        "stack": "Copilot Agents · Skills · Audit",
        "accent": "leadership",
        "icon": "◎",
        "url": "https://github.com/soleanos/tech-debt-agent-kit",
        "desc": "Agents et compétences spécialisées (skills) pour auditer la dette technique par preuves et bâtir un plan de remédiation chiffré.",
    },
    {
        "key": "mcp-server",
        "title": "Serveur de prompts & contextes IA (MCP)",
        "group": "kit",
        "stack": "Model Context Protocol · IA",
        "accent": "craft",
        "icon": "{ }",
        "url": "https://github.com/soleanos/mcp-server",
        "desc": "Serveur MCP (Model Context Protocol) exposant des prompts et contextes techniques réutilisables pour vos workflows IA.",
    },
    {
        "key": "engineering-atlas",
        "title": "Engineering Atlas",
        "group": "project",
        "stack": "Python · HTML/CSS/JS · GitHub Pages",
        "accent": "quality",
        "icon": "✓",
        "url": "https://github.com/soleanos/engineering-atlas",
        "desc": "Code source de ce référentiel : générateur statique, 24 schémas SVG uniques, validateur CSP et publication GitHub Actions.",
    },
    {
        "key": "learning-arena",
        "title": "Learning Arena",
        "group": "project",
        "stack": "TypeScript · Next.js · IA",
        "accent": "fundamentals",
        "icon": "λ",
        "url": "https://github.com/soleanos/learning-arena",
        "desc": "Plateforme d’apprentissage interactive boostée à l’IA et à la gamification, déployée sur GitHub Pages.",
    },
]
PROJECT_MAP = {p["key"]: p for p in PROJECTS}

PAGES = [
    ("index.html", "Accueil"),
    ("rules.html", "Règles d’or"),
    ("library.html", "Bibliothèque"),
    ("assets.html", "Mes assets"),
    ("about.html", "Approche"),
]

# Correspondance entre catégories des règles et accents visuels des 8 domaines
RULE_ACCENT = {
    "Qualité": "quality",
    "Sécurité": "delivery",
    "API": "architecture",
    "Run": "run",
    "Delivery": "delivery",
    "Data": "architecture",
    "Code": "craft",
    "Architecture": "architecture",
    "Leadership": "leadership",
}

CALLOUT_TYPES = [
    ("Preuve attendue :", "proof", "✓ PREUVE ATTENDUE"),
    ("À retenir :", "tip", "◆ À RETENIR"),
    ("Piège courant :", "warn", "▲ PIÈGE COURANT"),
    ("Arbitrage :", "tradeoff", "⚖ ARBITRAGE"),
    ("Réflexe Tech Lead :", "lead", "◎ RÉFLEXE TECH LEAD"),
    ("Exemple de retour constructif :", "example", "› EXEMPLE"),
    ("Pour l’évaluation transverse UX/Perf/A11y :", "tip", "↗ VOIR AUSSI"),
    ("Pour l'évaluation transverse UX/Perf/A11y :", "tip", "↗ VOIR AUSSI"),
    ("Références :", "ref", "↗ RÉFÉRENCES"),
    ("Référence :", "ref", "↗ RÉFÉRENCE"),
]


def urlg(slug: str) -> str:
    return f"guide-{slug}.html"


def urlr(num: str, slug: str) -> str:
    return f"rule-{num}-{slug}.html"


def slugify(value: str) -> str:
    norm = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", norm.lower()).strip("-") or "section"


def link(href: str, label: str, active: bool = False) -> str:
    current = ' aria-current="page"' if active else ""
    return f'<a href="{href}"{current}>{E(label)}</a>'


def render_diagram(key: str, accent: str = "architecture") -> str:
    d = DIAGRAMS[key]
    return (
        f'<figure class="diagram" data-diagram="{E(d["id"], quote=True)}" data-accent="{E(accent, quote=True)}">'
        f'<div class="diagram-bar">'
        f'<span>◉ &nbsp; {E(d["eyebrow"])}</span>'
        f'<span class="diagram-id">{E(d["id"].upper())}</span>'
        f"</div>"
        f'<div class="diagram-canvas">{d["svg"]}</div>'
        f'<figcaption class="diagram-caption">'
        f'<span>{E(d["title"])}</span>'
        f'<span class="diagram-sub">{E(d["caption"])}</span>'
        f"</figcaption>"
        f"</figure>"
    )


def render_markdown_article(md_text: str) -> tuple[str, list[tuple[str, str]]]:
    rendered = markdown(md_text)
    headings: list[tuple[str, str]] = []
    seen: dict[str, int] = {}

    def add_heading_anchor(match: re.Match[str]) -> str:
        level, inner = match.group(1), match.group(2)
        plain = html.unescape(re.sub(r"<[^>]+>", "", inner))
        base = slugify(plain)
        seen[base] = seen.get(base, 0) + 1
        anchor = base if seen[base] == 1 else f"{base}-{seen[base]}"
        if level == "2":
            headings.append((anchor, plain))
        return f'<h{level} id="{anchor}">{inner}</h{level}>'

    rendered = re.sub(r"<h([23])>(.*?)</h\1>", add_heading_anchor, rendered, flags=re.S)
    rendered = rendered.replace(
        "<table>",
        '<div class="table-scroll" tabindex="0" role="region" aria-label="Tableau défilant"><table>',
    ).replace("</table>", "</table></div>")

    def upgrade_blockquote(match: re.Match[str]) -> str:
        inner = match.group(1).strip()
        for prefix, kind, badge in CALLOUT_TYPES:
            marker = f"<p><strong>{E(prefix)}</strong>"
            marker_raw = f"<p><strong>{prefix}</strong>"
            if inner.startswith(marker) or inner.startswith(marker_raw):
                used = marker if inner.startswith(marker) else marker_raw
                rest = "<p>" + inner[len(used):].lstrip()
                return (
                    f'<div class="callout callout-{kind}">'
                    f'<span class="callout-badge">{E(badge)}</span>'
                    f'<div class="callout-body">{rest}</div>'
                    f"</div>"
                )
        return f"<blockquote>{inner}</blockquote>"

    rendered = re.sub(r"<blockquote>(.*?)</blockquote>", upgrade_blockquote, rendered, flags=re.S)

    def wrap_code_block(match: re.Match[str]) -> str:
        lang = match.group(1).upper()
        code_inner = match.group(2)
        return (
            f'<div class="code-block" data-lang="{E(lang, quote=True)}">'
            f'<div class="code-head"><span class="code-lang">{E(lang)}</span></div>'
            f'<pre><code class="language-{E(match.group(1), quote=True)}">{code_inner}</code></pre>'
            f"</div>"
        )

    rendered = re.sub(
        r'<pre><code class="language-([a-zA-Z0-9_-]+)">(.*?)</code></pre>',
        wrap_code_block,
        rendered,
        flags=re.S,
    )
    return rendered, headings


ASSET_VERSION: dict[str, str] = {
    name: hashlib.sha256((ROOT / "src" / name).read_bytes()).hexdigest()[:8]
    for name in ("tokens.css", "site.css", "site.js", "favicon.svg")
}


def asset_url(name: str) -> str:
    ver = ASSET_VERSION.get(name)
    return f"assets/{name}?v={ver}" if ver else f"assets/{name}"


def page_shell(title: str, desc: str, active: str, body: str, progress: bool = False) -> str:
    nav = "".join(link(href, label, href == active) for href, label in PAGES)
    progress_bar = (
        '<progress class="read-progress" id="read-progress" value="0" max="100" aria-hidden="true"></progress>'
        if progress
        else ""
    )
    return (
        f'<!doctype html><html lang="fr"><head>'
        f'<meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<meta name="description" content="{E(desc, quote=True)}">'
        f'<meta name="color-scheme" content="light dark">'
        f'<meta name="theme-color" content="#F3F8FC">'
        f'<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\'; style-src \'self\'; img-src \'self\' data:; connect-src \'self\'; object-src \'none\'; base-uri \'none\'; form-action \'none\'">'
        f"<title>{E(title)} · Engineering Atlas</title>"
        f'<link rel="icon" href="{asset_url("favicon.svg")}" type="image/svg+xml">'
        f'<link rel="stylesheet" href="{asset_url("tokens.css")}">'
        f'<link rel="stylesheet" href="{asset_url("site.css")}">'
        f'<script defer src="assets/search-index.js"></script>'
        f'<script defer src="{asset_url("site.js")}"></script>'
        f"</head><body>"
        f'<a class="skip" href="#main">Aller au contenu</a>'
        f'<header class="top">'
        f'<a class="brand" href="index.html">'
        f'<span class="brand-mark" aria-hidden="true">EA</span>'
        f'<span class="brand-name">Engineering Atlas</span>'
        f"</a>"
        f'<nav class="topnav" id="topnav" aria-label="Navigation principale">{nav}</nav>'
        f'<div class="controls">'
        f'<button type="button" class="control search-trigger" data-search aria-label="Rechercher">'
        f'⌕ <span class="search-label">Rechercher</span><kbd>Ctrl K</kbd></button>'
        f'<button type="button" class="control icon-btn" id="theme" aria-label="Activer le thème sombre">◐</button>'
        f'<button type="button" class="control mobile-toggle" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="topnav">☰</button>'
        f"</div></header>"
        f"{progress_bar}"
        f'<main id="main">{body}</main>'
        f'<footer class="footer"><div class="wrap">'
        f"<span>ENGINEERING ATLAS / Référentiel d’ingénierie logicielle · 2026</span>"
        f'<span><a href="library.html">Bibliothèque</a> · <a href="rules.html">Règles d’or</a> · <a href="assets.html">Projets &amp; kits</a> · <a href="{GITHUB_PROFILE}" target="_blank" rel="noopener noreferrer">GitHub @soleanos ↗</a> · <a href="#main">Haut de page ↑</a></span>'
        f"</div></footer>"
        f'<dialog class="search-dialog" id="search-dialog" aria-labelledby="search-query">'
        f'<div class="search-head">'
        f'<span class="search-glyph" aria-hidden="true">⌕</span>'
        f'<input id="search-query" type="search" placeholder="Big-O, CAP, SOLID, OpenAPI, Kafka, OIDC…" aria-label="Rechercher dans les fiches" autocomplete="off">'
        f'<button type="button" class="control" id="close-search" aria-label="Fermer la recherche">Esc</button>'
        f"</div>"
        f'<div class="search-results" id="search-results" aria-live="polite"></div>'
        f'<div class="search-foot"><span>↑↓ naviguer</span><span>↵ ouvrir</span><span>Esc fermer</span></div>'
        f"</dialog></body></html>"
    )


def write_page(name: str, title: str, desc: str, active: str, body: str, progress: bool = False) -> None:
    (OUT / name).write_text(page_shell(title, desc, active, body, progress=progress), encoding="utf-8")


def render_card(
    href: str,
    cat: str,
    meta_label: str,
    title: str,
    desc: str,
    accent: str,
    icon: str = "◇",
    label: str = "Explorer",
    number: str | None = None,
    reading_time: int | None = None,
) -> str:
    num_cls = "rule-number" if number else "card-icon"
    card_cls = "card rule-card" if number else "card"
    time_tag = f'<span class="card-time">{reading_time} min</span>' if reading_time else ""
    return (
        f'<a class="{card_cls}" data-category="{E(cat, quote=True)}" data-accent="{E(accent, quote=True)}" href="{href}">'
        f'<div class="card-top">'
        f'<span class="{num_cls}" aria-hidden="true">{E(number or icon)}</span>'
        f'<span class="card-meta">{E(meta_label)}</span>'
        f"</div>"
        f"<h3>{E(title)}</h3>"
        f"<p>{E(desc)}</p>"
        f'<div class="card-bottom"><span>{E(label)}</span><span class="card-end">{time_tag}<span aria-hidden="true">↗</span></span></div>'
        f"</a>"
    )


def render_project_card(project: dict[str, str]) -> str:
    return (
        f'<a class="card asset-card" data-accent="{E(project["accent"], quote=True)}" '
        f'href="{E(project["url"], quote=True)}" target="_blank" rel="noopener noreferrer">'
        f'<div class="card-top">'
        f'<span class="card-icon" aria-hidden="true">{E(project["icon"])}</span>'
        f'<span class="card-meta">{E(project["stack"])}</span>'
        f"</div>"
        f'<h3>{E(project["title"])}</h3>'
        f'<p>{E(project["desc"])}</p>'
        f'<div class="card-bottom"><span>Voir sur GitHub</span><span aria-hidden="true">↗</span></div>'
        f"</a>"
    )


def render_filters(items: list[tuple[str, str, int]], total: int, unit: str) -> str:
    buttons = "".join(
        f'<button type="button" class="filter" data-filter="{E(key, quote=True)}" aria-pressed="false">'
        f'{E(label)} <span class="filter-badge">{count}</span></button>'
        for key, label, count in items
    )
    return (
        f'<div class="filter-bar">'
        f'<div class="filters" aria-label="Filtrer par domaine">'
        f'<button type="button" class="filter" data-filter="all" aria-pressed="true">Tout <span class="filter-badge">{total}</span></button>'
        f"{buttons}</div>"
        f'<p class="card-meta" id="filter-count" aria-live="polite">{total} {E(unit)}</p>'
        f"</div>"
    )


def pagehead(kicker: str, title: str, desc: str) -> str:
    return f'<div class="page-head"><span class="eyebrow">{E(kicker)}</span><h1>{E(title)}</h1><p class="lead">{E(desc)}</p></div>'


def sectionhead(kicker: str, title: str, desc: str, href: str = "", label: str = "") -> str:
    cta = f'<a class="section-link" href="{href}">{E(label)} →</a>' if href else ""
    return (
        f'<div class="section-head"><div><span class="kicker">{E(kicker)}</span>'
        f"<h2>{E(title)}</h2><p>{E(desc)}</p></div>{cta}</div>"
    )


# Nettoyage des anciens fichiers générés (pages HTML et anciens downloads)
for old in OUT.glob("*.html"):
    old.unlink()
old_downloads = OUT / "assets" / "downloads"
if old_downloads.exists():
    shutil.rmtree(old_downloads)

GUIDE_BY_SLUG = {g[0]: g for g in GUIDES}
RULE_BY_NUM = {r[0]: r for r in RULES}


def build_related_section(related_rules: list[str], related_guides: list[str], related_repos: list[str]) -> str:
    items: list[str] = []
    for slug in related_guides:
        if slug in GUIDE_BY_SLUG:
            g = GUIDE_BY_SLUG[slug]
            cat_info = CATEGORIES[g[1]]
            items.append(
                f'<a class="related-chip" data-accent="{E(cat_info["accent"], quote=True)}" href="{urlg(slug)}">'
                f'<span class="chip-type">GUIDE · {E(cat_info["short"])}</span>'
                f'<strong>{E(g[2])}</strong></a>'
            )
    for num in related_rules:
        if num in RULE_BY_NUM:
            r = RULE_BY_NUM[num]
            items.append(
                f'<a class="related-chip" data-accent="{E(RULE_ACCENT.get(r[3], "quality"), quote=True)}" href="{urlr(r[0], r[1])}">'
                f'<span class="chip-type">RÈGLE {E(r[0])}</span>'
                f'<strong>{E(r[2])}</strong></a>'
            )
    for repo_key in related_repos:
        if repo_key in PROJECT_MAP:
            proj = PROJECT_MAP[repo_key]
            items.append(
                f'<a class="related-chip" data-accent="{E(proj["accent"], quote=True)}" '
                f'href="{E(proj["url"], quote=True)}" target="_blank" rel="noopener noreferrer">'
                f'<span class="chip-type">GITHUB ↗ · {E(proj["stack"])}</span>'
                f'<strong>{E(proj["title"])}</strong></a>'
            )
    if not items:
        return ""
    return (
        '<section class="related-box" aria-label="Pour approfondir">'
        '<div class="sidebar-label">Pour approfondir &amp; dépôts associés</div>'
        f'<div class="related-grid">{"".join(items)}</div>'
        "</section>"
    )


def build_pager(prev_item: tuple[str, str] | None, next_item: tuple[str, str] | None) -> str:
    prev_html = (
        f'<a class="pager-link prev" href="{prev_item[0]}"><small>← Précédent</small><strong>{E(prev_item[1])}</strong></a>'
        if prev_item
        else '<span class="pager-spacer"></span>'
    )
    next_html = (
        f'<a class="pager-link next" href="{next_item[0]}"><small>Suivant →</small><strong>{E(next_item[1])}</strong></a>'
        if next_item
        else '<span class="pager-spacer"></span>'
    )
    return f'<nav class="pager" aria-label="Navigation séquentielle">{prev_html}{next_html}</nav>'


# 1. Génération des 22 Règles d'or
for idx, (num, slug, title, cat, summary, rel_guides, rel_repos, body) in enumerate(RULES):
    rendered, headings = render_markdown_article(body)
    accent = RULE_ACCENT.get(cat, "quality")
    read_min = max(2, round(len(body.split()) / 170))
    sidebar = (
        '<div class="sidebar-label">Navigation</div>'
        + link("rules.html", "← Toutes les règles")
        + link("library.html", "← Tous les guides")
        + '<div class="sidebar-label">Les 22 règles d’or</div>'
    )
    for r_num, r_slug, r_title, *_ in RULES:
        sidebar += link(urlr(r_num, r_slug), f"{r_num} · {r_title}", r_num == num)

    toc = '<div class="sidebar-label">Sur cette page</div>' + "".join(
        f'<a href="#{a}">{E(t)}</a>' for a, t in headings
    )
    prev_item = (
        (urlr(RULES[idx - 1][0], RULES[idx - 1][1]), f"Règle {RULES[idx - 1][0]} · {RULES[idx - 1][2]}")
        if idx > 0
        else None
    )
    next_item = (
        (urlr(RULES[idx + 1][0], RULES[idx + 1][1]), f"Règle {RULES[idx + 1][0]} · {RULES[idx + 1][2]}")
        if idx + 1 < len(RULES)
        else None
    )
    related_html = build_related_section([], rel_guides, rel_repos)

    article_html = (
        f'<div class="article-layout">'
        f'<aside class="sidebar" aria-label="Navigation des règles">{sidebar}</aside>'
        f'<article class="article" data-accent="{E(accent, quote=True)}">'
        f'<div class="breadcrumbs"><a href="index.html">Accueil</a> / <a href="rules.html">Règles d’or</a> / {E(cat)}</div>'
        f'<span class="eyebrow">Règle {E(num)} / {E(cat)}</span>'
        f"<h1>{E(title)}</h1>"
        f'<p class="lead">{E(summary)}</p>'
        f'<div class="article-meta"><span class="tag">{E(cat)}</span><span class="tag">{read_min} min de lecture</span><span class="tag">Standard vérifiable</span></div>'
        f'<div class="prose">{rendered}</div>'
        f"{related_html}"
        f"{build_pager(prev_item, next_item)}"
        f'</article><aside class="toc" aria-label="Sommaire">{toc}</aside></div>'
    )
    write_page(urlr(num, slug), f"Règle {num} · {title}", summary, "rules.html", article_html, progress=True)


# 2. Génération des 23 Guides pratiques
for idx, (slug, cat, title, summary, diagram_key, rel_rules, rel_guides, rel_repos, body) in enumerate(GUIDES):
    rendered, headings = render_markdown_article(body)
    cat_info = CATEGORIES[cat]
    accent = cat_info["accent"]
    read_min = max(2, round(len(body.split()) / 170))

    sidebar = (
        '<div class="sidebar-label">Navigation</div>'
        + link("library.html", "← Tous les guides")
        + link("rules.html", "← Toutes les règles")
    )
    for c_key, c_meta in CATEGORIES.items():
        sidebar += f'<div class="sidebar-label">{E(c_meta["label"])}</div>'
        sidebar += "".join(
            link(urlg(g[0]), g[2], g[0] == slug) for g in GUIDES if g[1] == c_key
        )

    toc = '<div class="sidebar-label">Sur cette page</div>' + "".join(
        f'<a href="#{a}">{E(t)}</a>' for a, t in headings
    )
    prev_item = (urlg(GUIDES[idx - 1][0]), GUIDES[idx - 1][2]) if idx > 0 else None
    next_item = (urlg(GUIDES[idx + 1][0]), GUIDES[idx + 1][2]) if idx + 1 < len(GUIDES) else None
    diagram_html = render_diagram(diagram_key, accent=accent)
    related_html = build_related_section(rel_rules, rel_guides, rel_repos)

    article_html = (
        f'<div class="article-layout">'
        f'<aside class="sidebar" aria-label="Navigation des guides">{sidebar}</aside>'
        f'<article class="article" data-accent="{E(accent, quote=True)}">'
        f'<div class="breadcrumbs"><a href="index.html">Accueil</a> / <a href="library.html">Bibliothèque</a> / {E(cat_info["label"])}</div>'
        f'<span class="eyebrow">{E(cat_info["icon"])} {E(cat_info["label"])}</span>'
        f"<h1>{E(title)}</h1>"
        f'<p class="lead">{E(summary)}</p>'
        f'<div class="article-meta"><span class="tag">Synthèse ingénieur</span><span class="tag">{read_min} min de lecture</span><span class="tag">Schéma dédié</span></div>'
        f"{diagram_html}"
        f'<div class="prose">{rendered}</div>'
        f"{related_html}"
        f"{build_pager(prev_item, next_item)}"
        f'</article><aside class="toc" aria-label="Sommaire">{toc}</aside></div>'
    )
    write_page(urlg(slug), title, summary, "library.html", article_html, progress=True)


# 3. Page d'accueil (index.html)
def render_index_row(num_idx: int, key: str, meta: dict[str, str]) -> str:
    count = sum(1 for g in GUIDES if g[1] == key)
    suffix = "s" if count > 1 else ""
    return (
        f'<a class="index-row" data-accent="{E(meta["accent"], quote=True)}" href="library.html?cat={E(key, quote=True)}">'
        f'<span class="domain-icon" aria-hidden="true">{E(meta["icon"])}</span>'
        f'<div class="index-main"><div class="index-title-row"><span class="index-num">{num_idx:02d}</span><h3>{E(meta["label"])}</h3></div><p>{E(meta["desc"])}</p></div>'
        f'<span class="index-meta">{count} guide{suffix} <span aria-hidden="true">→</span></span>'
        f"</a>"
    )


index_rows = "".join(
    render_index_row(idx + 1, key, meta) for idx, (key, meta) in enumerate(CATEGORIES.items())
)

lead_guide = GUIDE_BY_SLUG["system-design"]
lead_time = max(2, round(len(lead_guide[8].split()) / 170))
secondary_slugs = ["algorithms-structures", "clean-architecture", "observability"]
secondary_rows = ""
for g_slug in secondary_slugs:
    g = GUIDE_BY_SLUG[g_slug]
    g_cat = CATEGORIES[g[1]]["label"]
    g_time = max(2, round(len(g[8].split()) / 170))
    secondary_rows += (
        f'<a class="feature-item" href="{urlg(g[0])}">'
        f'<div class="feature-item-meta"><span>{E(g_cat)}</span><span>{g_time} min</span></div>'
        f"<h3>{E(g[2])}</h3>"
        f"<p>{E(g[3])}</p>"
        f"</a>"
    )

key_rule_nums = ["01", "02", "03", "07", "14"]
ledger_rows = ""
for r_num in key_rule_nums:
    r = RULE_BY_NUM[r_num]
    r_accent = RULE_ACCENT.get(r[3], "quality")
    ledger_rows += (
        f'<a class="ledger-row" data-accent="{E(r_accent, quote=True)}" href="{urlr(r[0], r[1])}">'
        f'<span class="ledger-num">{E(r[0])}</span>'
        f'<div class="ledger-body"><h3>{E(r[2])}</h3><p>{E(r[4])}</p></div>'
        f'<span class="ledger-cat">{E(r[3])} →</span>'
        f"</a>"
    )

kit_rows = "".join(
    f'<a class="kit-row" href="{E(p["url"], quote=True)}" target="_blank" rel="noopener noreferrer">'
    f'<div class="kit-head"><h3>{E(p["title"])}</h3><span>GitHub ↗</span></div>'
    f'<p>{E(p["desc"])}</p>'
    f'<span class="kit-stack">{E(p["stack"])}</span>'
    f"</a>"
    for p in PROJECTS
    if p["group"] == "kit"
)

home_diagram = render_diagram("home", accent="architecture")

home_body = f"""<section class="atlas-hero">
  <div class="wrap">
    <div class="atlas-hero-grid">
      <div class="atlas-hero-copy">
        <h1>L’essentiel de l’ingénierie logicielle, clair et concret.</h1>
        <p class="lead">Les bases, les schémas et les standards pour accompagner les ingénieurs logiciels de la conception jusqu’à la production : algorithmique, architecture, qualité du code, sécurité et exploitation.</p>
        <div class="actions">
          <a class="btn primary" href="library.html">Ouvrir la bibliothèque</a>
          <a class="btn" href="rules.html">Parcourir les {len(RULES)} règles d’or →</a>
        </div>
      </div>
      <div class="atlas-hero-plate">
        {home_diagram}
      </div>
    </div>
  </div>
</section>
<div class="wrap">
  <section class="section">
    {sectionhead("01 · Sommaire de l’Atlas", "Huit domaines, de l’algorithme à la production", "Accédez directement au chapitre correspondant à votre besoin technique du moment.", "library.html", "Tous les guides")}
    <div class="index-list">{index_rows}</div>
  </section>
  <section class="section">
    {sectionhead("02 · Lectures essentielles", "Quatre fiches pour poser des bases solides", "Les synthèses fondamentales pour concevoir un système robuste, optimiser les traitements et piloter la production.", "library.html", "Explorer les 23 guides")}
    <div class="editorial-split">
      <a class="feature-lead" href="{urlg(lead_guide[0])}">
        <div class="feature-lead-head"><span>Fiche repère · {E(CATEGORIES[lead_guide[1]]["label"])}</span><span>{lead_time} min</span></div>
        <h3>{E(lead_guide[2])}</h3>
        <p>{E(lead_guide[3])}</p>
        <ul class="feature-points">
          <li>Ordres de grandeur (mémoire vive, Redis, SQL, réseau)</li>
          <li>Arbitrages CAP entre cohérence et disponibilité</li>
          <li>Cache, réplicas de lecture et files de messages</li>
        </ul>
        <span class="feature-cta">Lire la fiche →</span>
      </a>
      <div class="feature-stack">{secondary_rows}</div>
    </div>
  </section>
  <section class="section">
    <div class="rules-ledger">
      <div class="rules-ledger-aside">
        <span class="kicker">03 · Standards d’équipe</span>
        <h2>{len(RULES)} règles d’or vérifiables</h2>
        <p>Chaque standard précise le principe métier, les pièges classiques à éviter et la preuve attendue en revue de code ou en intégration continue.</p>
        <a class="section-link" href="rules.html">Voir les {len(RULES)} règles →</a>
      </div>
      <div class="ledger-list">{ledger_rows}</div>
    </div>
  </section>
  <section class="section">
    {sectionhead("04 · Dépôts publics @soleanos", "Kits techniques prêts à cloner", "Des bases de travail réelles illustrant ces pratiques : socle Java / Kafka, modèle Maven parent, audit de dette et serveur de contextes IA.", "assets.html", "Tous les projets")}
    <div class="kits-strip">{kit_rows}</div>
  </section>
</div>"""

write_page(
    "index.html",
    "Accueil",
    "Engineering Atlas : le référentiel essentiel du Software Engineer — fondamentaux, architecture, qualité, sécurité et exploitation.",
    "index.html",
    home_body,
)


# 4. Page Règles d'or (rules.html)
rule_cats_counts: dict[str, int] = {}
for r in RULES:
    rule_cats_counts[r[3]] = rule_cats_counts.get(r[3], 0) + 1
rule_filter_items = [(k, k, v) for k, v in sorted(rule_cats_counts.items())]
rules_cards = "".join(
    render_card(
        urlr(r[0], r[1]),
        r[3],
        r[3],
        r[2],
        r[4],
        accent=RULE_ACCENT.get(r[3], "quality"),
        number=r[0],
        label="Lire la règle",
    )
    for r in RULES
)
write_page(
    "rules.html",
    "Règles d’or",
    "22 standards pratiques d'ingénierie logicielle avec pièges courants et preuves attendues.",
    "rules.html",
    f'<div class="wrap">{pagehead("Standards / 01", "Les 22 règles d’or", "Un socle concret pour concevoir et livrer des logiciels durables. Chaque règle détaille les bons réflexes, les erreurs fréquentes et la preuve attendue.")}'
    f'<div class="notice">Ces standards constituent des repères pragmatiques, jamais des dogmes : adaptez toujours les modalités au risque et à la maturité du produit.</div>'
    f'{render_filters(rule_filter_items, len(RULES), "règles")}'
    f'<div class="cards">{rules_cards}</div><div class="section"></div></div>',
)


# 5. Page Bibliothèque (library.html)
guide_filter_items = [
    (key, meta["short"], sum(1 for g in GUIDES if g[1] == key))
    for key, meta in CATEGORIES.items()
]
guide_cards = "".join(
    render_card(
        urlg(g[0]),
        g[1],
        CATEGORIES[g[1]]["label"],
        g[2],
        g[3],
        accent=CATEGORIES[g[1]]["accent"],
        icon=CATEGORIES[g[1]]["icon"],
        reading_time=max(2, round(len(g[8].split()) / 170)),
    )
    for g in GUIDES
)
write_page(
    "library.html",
    "Bibliothèque",
    "23 guides synthétiques couvrant l'ensemble des compétences d'un ingénieur logiciel.",
    "library.html",
    f'<div class="wrap">{pagehead("Bibliothèque / 02", "Les 23 guides pratiques", "Chaque fiche condense un sujet complet en quelques minutes : un schéma dédié, les arbitrages clés, des exemples commentés et les pièges à éviter.")}'
    f'{render_filters(guide_filter_items, len(GUIDES), "guides")}'
    f'<div class="cards">{guide_cards}</div><div class="section"></div></div>',
)


# 6. Page Mes assets — Projets & kits GitHub publics @soleanos (assets.html)
kits_html = "".join(render_project_card(p) for p in PROJECTS if p["group"] == "kit")
projects_html = "".join(render_project_card(p) for p in PROJECTS if p["group"] == "project")
more_github_card = (
    f'<a class="card asset-card" data-accent="delivery" href="{GITHUB_PROFILE}" target="_blank" rel="noopener noreferrer">'
    f'<div class="card-top"><span class="card-icon" aria-hidden="true">↗</span>'
    f'<span class="card-meta">GitHub · Profil public</span></div>'
    f"<h3>Tous les dépôts @soleanos</h3>"
    f"<p>Parcourir l’ensemble des projets, expérimentations Java/Angular/TypeScript et outils publiés sur GitHub.</p>"
    f'<div class="card-bottom"><span>Ouvrir GitHub</span><span aria-hidden="true">↗</span></div>'
    f"</a>"
)

write_page(
    "assets.html",
    "Projets & kits GitHub",
    "Kits d'ingénierie réutilisables et projets open source publiés sur GitHub (@soleanos).",
    "assets.html",
    f"""<div class="wrap">
  {pagehead("GitHub / 03", "Projets & kits réutilisables", "Des dépôts concrets pour démarrer plus rapidement sans compromis sur la qualité : environnement local reproductible, POM parent Maven, audit de dette et serveur MCP.")}
  <section class="section">
    {sectionhead("Starter Kits / 04", "Kits & socles techniques", "Des bases prêtes à cloner pour vos services Java, Spring et Kafka ou vos workflows assistés par IA.", GITHUB_PROFILE, "Profil @soleanos")}
    <div class="cards">{kits_html}</div>
  </section>
  <section class="section">
    {sectionhead("Open Source / 02", "Projets & plateformes", "Les applications et référentiels publics associés à cette base de connaissances.")}
    <div class="cards">{projects_html}{more_github_card}</div>
  </section>
</div>""",
)


# 7. Page Approche (about.html)
write_page(
    "about.html",
    "Approche",
    "Intention éditoriale et méthode de lecture d'Engineering Atlas.",
    "about.html",
    f"""<div class="wrap">
  {pagehead("Approche / 04", "Aller à l’essentiel avec rigueur", "Engineering Atlas rassemble les connaissances fondamentales nécessaires à un ingénieur logiciel pour concevoir des systèmes fiables, éviter les écueils récurrents et collaborer efficacement.")}
  <section class="quote-band">
    <div>
      <span class="eyebrow">Intention éditoriale</span>
      <h2>Comprendre le pourquoi avant d’appliquer la solution.</h2>
      <p>Chaque fiche est calibrée pour une lecture rapide : suffisamment synthétique avant une revue ou un cadrage, suffisamment précise pour guider des décisions réelles.</p>
    </div>
    <div class="principles">
      <div><strong>01</strong> Simplicité d’abord : n’introduire de complexité que face à un besoin avéré.</div>
      <div><strong>02</strong> Faits et mesures : privilégier les chiffres, exemples concrets et schémas clairs.</div>
      <div><strong>03</strong> Responsabilité de bout en bout : de la conception jusqu’à l’exploitation en production.</div>
    </div>
  </section>
  <section class="section prose">
    <h2>Comment parcourir ce référentiel</h2>
    <p>Pour consolider les bases, commencez par les <a href="library.html?cat=Fundamentals">Fondamentaux informatiques</a> (complexité algorithmique, réseau, concurrence et conception système). Poursuivez avec l’<a href="library.html?cat=Architecture">Architecture</a>, le <a href="library.html?cat=Craft">Code propre</a> et la <a href="library.html?cat=Quality">Qualité</a> pour structurer vos applications, puis avec la <a href="library.html?cat=Delivery">Livraison &amp; Sécurité</a> et l’<a href="library.html?cat=Run">Exploitation</a> pour assurer la fiabilité en production.</p>
    <h2>Un référentiel conçu comme du code</h2>
    <p>L’ensemble du contenu éditorial réside dans <code>content/catalog.py</code> et les 24 schémas SVG dédiés dans <code>content/diagrams.py</code>. Un script de validation vérifie automatiquement tous les liens, l’unicité de chaque schéma et la conformité CSP avant publication sur <a href="https://github.com/soleanos/engineering-atlas" target="_blank" rel="noopener noreferrer">github.com/soleanos/engineering-atlas</a>.</p>
    <h2>Adapter les repères au contexte</h2>
    <p>Les seuils chiffrés proposés (latences, disponibilités, budgets de bundle) constituent des repères pédagogiques à calibrer selon les enjeux métier, le trafic et la taille de votre équipe.</p>
    <p><a class="btn primary" href="library.html">Explorer les {len(GUIDES)} guides →</a> <a class="btn" href="assets.html">Voir les dépôts GitHub ↗</a></p>
  </section>
</div>""",
)


# 8. Index de recherche plein texte local
search_index = (
    [
        {
            "title": r[2],
            "desc": r[4],
            "category": f"Règle {r[0]} · {r[3]}",
            "url": urlr(r[0], r[1]),
            "text": r[7],
        }
        for r in RULES
    ]
    + [
        {
            "title": g[2],
            "desc": g[3],
            "category": CATEGORIES[g[1]]["label"],
            "url": urlg(g[0]),
            "text": g[8],
        }
        for g in GUIDES
    ]
    + [
        {
            "title": p["title"],
            "desc": p["desc"],
            "category": f"GitHub · {p['stack']}",
            "url": "assets.html",
            "text": f"{p['key']} {p['stack']} {p['desc']}",
        }
        for p in PROJECTS
    ]
)

(OUT / "assets" / "search-index.js").write_text(
    "window.ATLAS_INDEX = " + json.dumps(search_index, ensure_ascii=False) + ";\n",
    encoding="utf-8",
)

for asset_name in ["tokens.css", "site.css", "site.js", "favicon.svg"]:
    shutil.copyfile(ROOT / "src" / asset_name, OUT / "assets" / asset_name)

shutil.copytree(ROOT / "src" / "fonts", OUT / "assets" / "fonts", dirs_exist_ok=True)

(OUT / ".nojekyll").touch()

print(
    f"Generated {len(RULES)} rules, {len(GUIDES)} guides, {len(DIAGRAMS)} unique diagrams, {len(PROJECTS)} GitHub projects/kits."
)
