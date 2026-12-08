"""Validateur strict du site généré Engineering Atlas.

Vérifie :
1. Liens internes, assets, ancres et unicité des IDs HTML.
2. Unicité stricte de tous les schémas SVG (aucun data-diagram ni SVG répété).
3. Conformité CSP (zéro attribut style= et zéro <script> inline).
4. Compatibilité GitHub Pages (présence de .nojekyll, zéro chemin absolu /..., absence de downloads/).
5. Complétude éditoriale des guides et règles d'or, et zéro marqueur d'origine hérité.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent / "docs"

LEGACY_MARKERS = [
    "Socle fondamental",
    "Enrichissement",
    "GR-0",
    "GR-1",
    "GR-2",
    "corpus initial",
    "Dépôt à configurer",
    "Projet à renseigner",
    "&amp;amp;",
]


class PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []
        self.ids: set[str] = set()
        self.duplicates: list[str] = []
        self.diagrams: list[str] = []
        self.inline_styles = 0
        self.inline_scripts = 0
        self.h2_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if "id" in attr_map and attr_map["id"] is not None:
            elem_id = attr_map["id"]
            if elem_id in self.ids:
                self.duplicates.append(elem_id)
            self.ids.add(elem_id)
        if "style" in attr_map:
            self.inline_styles += 1
        if tag == "script" and "src" not in attr_map:
            self.inline_scripts += 1
        if tag == "figure" and "data-diagram" in attr_map and attr_map["data-diagram"]:
            self.diagrams.append(attr_map["data-diagram"])
        if tag == "h2":
            self.h2_count += 1
        for key in ("href", "src"):
            if key in attr_map and attr_map[key]:
                self.refs.append(attr_map[key])


def main() -> int:
    errors: list[str] = []

    if not (ROOT / ".nojekyll").is_file():
        errors.append("docs/.nojekyll is missing (required for GitHub Pages)")
    if (ROOT / "assets" / "downloads").exists():
        errors.append("docs/assets/downloads should not exist in published output")

    css_path = ROOT / "assets" / "site.css"
    if not css_path.is_file():
        errors.append("docs/assets/site.css is missing")
    else:
        css_text = css_path.read_text(encoding="utf-8")
        for font_rel in re.findall(r'url\(["\']?(fonts/[^"\')]+)["\']?\)', css_text):
            font_file = ROOT / "assets" / font_rel
            if not font_file.is_file() or font_file.stat().st_size == 0:
                errors.append(f"docs/assets/site.css: missing or empty font '{font_rel}'")

    pages: dict[Path, tuple[PageInspector, str]] = {}
    for html_path in sorted(ROOT.glob("*.html")):
        content = html_path.read_text(encoding="utf-8")
        inspector = PageInspector()
        inspector.feed(content)
        pages[html_path] = (inspector, content)

    seen_diagram_keys: dict[str, str] = {}
    seen_svgs: dict[str, str] = {}
    guide_count = 0
    rule_count = 0

    for path, (inspector, content) in pages.items():
        name = path.name
        errors.extend(f"{name}: duplicate id '{dup}'" for dup in inspector.duplicates)
        if inspector.inline_styles:
            errors.append(f"{name}: {inspector.inline_styles} inline style attribute(s) violate CSP")
        if inspector.inline_scripts:
            errors.append(f"{name}: {inspector.inline_scripts} inline <script> tag(s) violate CSP")

        for marker in LEGACY_MARKERS:
            if marker in content:
                errors.append(f"{name}: legacy marker '{marker}' found")

        for ref in inspector.refs:
            parsed = urlsplit(ref)
            if parsed.scheme or parsed.netloc:
                continue
            if parsed.path.startswith("/"):
                errors.append(f"{name}: root-absolute path '{ref}' breaks GitHub Pages subpath")
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if not target.is_file():
                errors.append(f"{name}: missing reference '{ref}'")
            elif parsed.fragment and target in pages:
                target_ids = pages[target][0].ids
                if unquote(parsed.fragment) not in target_ids:
                    errors.append(f"{name}: missing anchor '{ref}'")

        for diag_key in inspector.diagrams:
            if diag_key in seen_diagram_keys:
                errors.append(
                    f"{name}: duplicate diagram '{diag_key}' already used in {seen_diagram_keys[diag_key]}"
                )
            seen_diagram_keys[diag_key] = name

        for svg_match in re.finditer(r"<svg\b.*?</svg>", content, flags=re.S):
            normalized_svg = re.sub(r"\s+", " ", svg_match.group(0)).strip()
            if normalized_svg in seen_svgs:
                errors.append(
                    f"{name}: repeated SVG markup also present in {seen_svgs[normalized_svg]}"
                )
            seen_svgs[normalized_svg] = name

        if name.startswith("guide-"):
            guide_count += 1
            if not inspector.diagrams:
                errors.append(f"{name}: missing dedicated <figure class='diagram'>")
            if inspector.h2_count < 3:
                errors.append(f"{name}: expected at least 3 <h2> sections, found {inspector.h2_count}")

        if name.startswith("rule-"):
            rule_count += 1
            if "callout-proof" not in content:
                errors.append(f"{name}: missing 'Preuve attendue' proof callout")
            if "related-box" not in content:
                errors.append(f"{name}: missing cross-linked related guides/repos box")

    if errors:
        print("\n".join(errors))
        return 1

    print(
        f"Validated {len(pages)} HTML pages ({guide_count} guides, {rule_count} rules), "
        f"{len(seen_diagram_keys)} unique diagram keys, {len(seen_svgs)} unique SVGs, 0 CSP violations, Pages-ready."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
