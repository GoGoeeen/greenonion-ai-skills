"""GreenOnion-Gesprächsprotokolle aus strukturiertem JSON rendern."""

from __future__ import annotations

import argparse
import base64
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


REQUIRED_KEYS = ("title", "date", "metadata", "topics", "sections", "actions")
DEFAULT_FOOTER = (
    "Protokoll erstellt auf Basis der automatischen Gesprächsaufzeichnung. "
    "Bei Rückfragen wenden Sie sich an GreenOnion."
)


def parse_args() -> argparse.Namespace:
    """Kommandozeilenargumente einlesen."""
    parser = argparse.ArgumentParser(
        description="Erstellt ein Gesprächsprotokoll als PDF im GreenOnion-Layout."
    )
    parser.add_argument("--input", required=True, type=Path, help="Pfad zur JSON-Eingabe.")
    parser.add_argument("--output", required=True, type=Path, help="Pfad zur PDF-Ausgabe.")
    parser.add_argument(
        "--work-dir",
        required=True,
        type=Path,
        help="Arbeitsordner für HTML und Browserprofil.",
    )
    parser.add_argument("--chrome", type=Path, help="Optionaler Pfad zu Chrome oder Edge.")
    parser.add_argument(
        "--html-only",
        action="store_true",
        help="Nur HTML erzeugen und keine PDF rendern.",
    )
    return parser.parse_args()


def normalize_text(value: Any) -> str:
    """Text normalisieren und problematische Gedankenstriche ersetzen."""
    if not isinstance(value, str):
        raise ValueError(f"Textwert erwartet, erhalten: {type(value).__name__}")
    return (
        value.strip()
        .replace("\u2011", "-")
        .replace("\u2012", "-")
        .replace("\u2013", "-")
        .replace("\u2014", "-")
    )


def load_data(path: Path) -> dict[str, Any]:
    """JSON-Datei als Wörterbuch laden."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"Eingabedatei nicht gefunden: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Ungültiges JSON in {path}: {exc}") from exc

    if not isinstance(payload, dict):
        raise ValueError("Die JSON-Wurzel muss ein Objekt sein.")
    return payload


def require_string(item: dict[str, Any], key: str, context: str) -> str:
    """Ein erforderliches, nicht leeres Textfeld prüfen."""
    if key not in item:
        raise ValueError(f"{context}: Pflichtfeld '{key}' fehlt.")
    value = normalize_text(item[key])
    if not value:
        raise ValueError(f"{context}: Feld '{key}' darf nicht leer sein.")
    return value


def validate_data(data: dict[str, Any]) -> dict[str, Any]:
    """Eingabedaten prüfen und normalisierte Daten zurückgeben."""
    missing = [key for key in REQUIRED_KEYS if key not in data]
    if missing:
        raise ValueError(f"Pflichtfelder fehlen: {', '.join(missing)}")

    normalized: dict[str, Any] = {
        "title": require_string(data, "title", "Dokument"),
        "date": require_string(data, "date", "Dokument"),
    }

    metadata = data["metadata"]
    if not isinstance(metadata, list) or not 1 <= len(metadata) <= 6:
        raise ValueError("'metadata' muss 1 bis 6 Einträge enthalten.")
    normalized["metadata"] = [
        {
            "label": require_string(entry, "label", f"Metadaten {index + 1}"),
            "value": require_string(entry, "value", f"Metadaten {index + 1}"),
        }
        for index, entry in enumerate(metadata)
        if isinstance(entry, dict)
    ]
    if len(normalized["metadata"]) != len(metadata):
        raise ValueError("Jeder Metadaten-Eintrag muss ein Objekt sein.")

    topics = data["topics"]
    if not isinstance(topics, list) or not topics:
        raise ValueError("'topics' muss mindestens einen Eintrag enthalten.")
    normalized["topics"] = [normalize_text(topic) for topic in topics]
    if any(not topic for topic in normalized["topics"]):
        raise ValueError("Themen dürfen nicht leer sein.")

    sections = data["sections"]
    if not isinstance(sections, list) or not sections:
        raise ValueError("'sections' muss mindestens einen Abschnitt enthalten.")
    normalized_sections: list[dict[str, Any]] = []
    for index, section in enumerate(sections):
        if not isinstance(section, dict):
            raise ValueError(f"Abschnitt {index + 1} muss ein Objekt sein.")
        items = section.get("items")
        if not isinstance(items, list) or not items:
            raise ValueError(f"Abschnitt {index + 1} benötigt mindestens einen Punkt.")
        normalized_items = [normalize_text(item) for item in items]
        if any(not item for item in normalized_items):
            raise ValueError(f"Abschnitt {index + 1} enthält einen leeren Punkt.")
        normalized_sections.append(
            {
                "title": require_string(section, "title", f"Abschnitt {index + 1}"),
                "items": normalized_items,
            }
        )
    normalized["sections"] = normalized_sections

    actions = data["actions"]
    if not isinstance(actions, list) or not actions:
        raise ValueError("'actions' muss mindestens eine Aktion enthalten.")
    normalized_actions: list[dict[str, str]] = []
    for index, action in enumerate(actions):
        if not isinstance(action, dict):
            raise ValueError(f"Aktion {index + 1} muss ein Objekt sein.")
        normalized_actions.append(
            {
                "action": require_string(action, "action", f"Aktion {index + 1}"),
                "owner": require_string(action, "owner", f"Aktion {index + 1}"),
                "note": require_string(action, "note", f"Aktion {index + 1}"),
            }
        )
    normalized["actions"] = normalized_actions

    footer = data.get("footer_note", DEFAULT_FOOTER)
    normalized["footer_note"] = normalize_text(footer) or DEFAULT_FOOTER
    return normalized


def asset_data_uri(path: Path, media_type: str) -> str:
    """Asset als Data-URI einbetten."""
    if not path.exists():
        raise ValueError(f"Erforderliches Asset fehlt: {path}")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded}"


def inline_markup(value: str) -> str:
    """Begrenztes Markdown für Fett- und Kursivtext sicher umwandeln."""
    escaped = html.escape(value, quote=True)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def build_html(data: dict[str, Any], assets_dir: Path) -> str:
    """Vollständiges, druckfähiges HTML erzeugen."""
    logo_uri = asset_data_uri(assets_dir / "greenonion-logo.png", "image/png")
    font_dir = Path(os.environ["GREENONION_FONT_DIR"]) if "GREENONION_FONT_DIR" in os.environ else assets_dir
    regular_uri = asset_data_uri(font_dir / "Gilroy-Regular.ttf", "font/ttf")
    bold_uri = asset_data_uri(font_dir / "Gilroy-Bold.ttf", "font/ttf")
    black_uri = asset_data_uri(font_dir / "Gilroy-Black.ttf", "font/ttf")

    metadata_html = "".join(
        (
            '<div class="meta-item">'
            f'<div class="meta-label">{html.escape(entry["label"])}</div>'
            f'<div class="meta-value"><em>{html.escape(entry["value"])}</em></div>'
            "</div>"
        )
        for entry in data["metadata"]
    )
    topics_html = "".join(f"<li>{inline_markup(topic)}</li>" for topic in data["topics"])
    sections_html = "".join(
        (
            '<section class="topic-section">'
            f'<h2>{html.escape(section["title"])}</h2>'
            "<ul>"
            + "".join(f"<li>{inline_markup(item)}</li>" for item in section["items"])
            + "</ul></section>"
        )
        for section in data["sections"]
    )
    actions_html = "".join(
        (
            "<tr>"
            f'<td>{inline_markup(action["action"])}</td>'
            f'<td>{inline_markup(action["owner"])}</td>'
            f'<td>{inline_markup(action["note"])}</td>'
            "</tr>"
        )
        for action in data["actions"]
    )

    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{html.escape(data["title"])}</title>
<style>
@font-face {{ font-family: Gilroy; src: url("{regular_uri}") format("truetype"); font-weight: 400; }}
@font-face {{ font-family: Gilroy; src: url("{bold_uri}") format("truetype"); font-weight: 700; }}
@font-face {{ font-family: Gilroy; src: url("{black_uri}") format("truetype"); font-weight: 900; }}
@page {{ size: A4; margin: 18mm; }}
:root {{
  --turquoise: #4DC3BD;
  --dark-green: #003530;
  --light-grey: #F5F5F5;
  --dark-grey: #333333;
  --mid-grey: #B8C5C2;
  --border: rgba(0, 53, 48, 0.14);
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; }}
body {{
  font-family: Gilroy, Arial, sans-serif;
  color: var(--dark-green);
  font-size: 10.5pt;
  line-height: 1.42;
  background: #fff;
}}
.header {{
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 9mm;
  border-bottom: 2px solid var(--turquoise);
  padding-bottom: 4mm;
  margin-bottom: 7mm;
}}
.title-block {{ flex: 1; min-width: 0; padding-top: 1mm; }}
.eyebrow {{
  color: var(--turquoise);
  font-size: 8.5pt;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 2mm;
}}
h1 {{
  font-size: 19.5pt;
  line-height: 1.14;
  font-weight: 900;
  letter-spacing: 0;
  margin: 0;
}}
.brand-block {{ flex: 0 0 44mm; text-align: right; }}
.logo {{ display: block; width: 44mm; height: auto; margin: 0 0 3mm auto; }}
.meta-label {{
  color: var(--dark-grey);
  font-size: 8pt;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}}
.date-value {{ font-size: 10pt; font-weight: 700; }}
.meta-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 5mm;
  padding: 4mm 5mm;
  margin-bottom: 9mm;
  background: var(--light-grey);
  border: 1px solid var(--border);
  border-radius: 8px;
  break-inside: avoid;
}}
.meta-item {{ min-width: 0; }}
.meta-value {{ margin-top: 1mm; font-size: 10pt; line-height: 1.35; }}
h2 {{
  margin: 0 0 3mm;
  font-size: 13pt;
  line-height: 1.2;
  font-weight: 700;
  break-after: avoid;
}}
ul {{ margin: 0 0 8mm; padding-left: 5mm; }}
li {{ margin: 0 0 1.5mm; padding-left: 1mm; break-inside: avoid; }}
.topic-section {{ margin: 0; }}
table {{
  width: 100%;
  border-collapse: collapse;
  border: 1px solid var(--border);
  font-size: 9.5pt;
  margin-bottom: 8mm;
}}
thead {{ display: table-header-group; }}
tr {{ break-inside: avoid; }}
th {{
  padding: 3mm 4mm;
  text-align: left;
  color: var(--dark-grey);
  background: var(--light-grey);
  font-size: 8pt;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}}
td {{
  padding: 3mm 4mm;
  text-align: left;
  vertical-align: top;
  border-top: 1px solid var(--border);
}}
.footer-note {{
  border-top: 1px solid var(--border);
  padding-top: 4mm;
  color: var(--dark-grey);
  font-size: 8.5pt;
}}
strong {{ font-weight: 700; }}
em {{ font-style: italic; }}
</style>
</head>
<body>
<header class="header">
  <div class="title-block">
    <div class="eyebrow">Gesprächsprotokoll</div>
    <h1>{html.escape(data["title"])}</h1>
  </div>
  <div class="brand-block">
    <img class="logo" src="{logo_uri}" alt="GreenOnion">
    <div class="meta-label">Datum</div>
    <div class="date-value">{html.escape(data["date"])}</div>
  </div>
</header>
<div class="meta-grid">{metadata_html}</div>
<h2>Themen im Überblick</h2>
<ul>{topics_html}</ul>
{sections_html}
<h2>Vereinbarte nächste Schritte</h2>
<table>
  <thead><tr><th style="width:46%">Aktion</th><th style="width:20%">Verantwortlich</th><th style="width:34%">Anmerkung</th></tr></thead>
  <tbody>{actions_html}</tbody>
</table>
<div class="footer-note">{html.escape(data["footer_note"])}</div>
</body>
</html>
"""


def find_browser(explicit: Path | None) -> Path:
    """Lokale Chrome- oder Edge-Installation finden."""
    if explicit is not None:
        candidate = explicit.expanduser().resolve()
        if candidate.exists():
            return candidate
        raise ValueError(f"Browser nicht gefunden: {candidate}")

    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    ]
    for command in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        located = shutil.which(command)
        if located:
            candidates.append(Path(located))

    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise ValueError("Weder Google Chrome noch Microsoft Edge wurde gefunden.")


def render_pdf(html_path: Path, output_path: Path, work_dir: Path, browser: Path) -> None:
    """HTML mit einem lokalen Headless-Browser als PDF ausgeben."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    profile_dir = work_dir / "chrome-profile"
    profile_dir.mkdir(parents=True, exist_ok=True)

    command = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--disable-breakpad",
        "--disable-crash-reporter",
        "--allow-file-access-from-files",
        "--no-pdf-header-footer",
        "--virtual-time-budget=3000",
        f"--user-data-dir={profile_dir.resolve()}",
        f"--print-to-pdf={output_path.resolve()}",
        html_path.resolve().as_uri(),
    ]
    result = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
        timeout=120,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(
            "PDF-Rendering fehlgeschlagen. Der lokale Browser benötigt möglicherweise "
            f"eine gezielte Sandbox-Freigabe. Details: {detail}"
        )
    if not output_path.exists() or output_path.stat().st_size < 1_000:
        raise RuntimeError("Der Browser hat keine gültige PDF-Datei erzeugt.")
    if not output_path.read_bytes().startswith(b"%PDF"):
        raise RuntimeError("Die erzeugte Datei besitzt keinen gültigen PDF-Header.")


def main() -> int:
    """Validieren, HTML erzeugen und optional als PDF rendern."""
    args = parse_args()
    try:
        data = validate_data(load_data(args.input.resolve()))
        work_dir = args.work_dir.resolve()
        work_dir.mkdir(parents=True, exist_ok=True)
        html_path = work_dir / "greenonion_meeting_minutes.html"
        skill_root = Path(__file__).resolve().parent.parent
        document = build_html(data, skill_root / "assets")
        html_path.write_text(document, encoding="utf-8")

        if args.html_only:
            print(html_path)
            return 0

        browser = find_browser(args.chrome)
        render_pdf(html_path, args.output.resolve(), work_dir, browser)
        print(args.output.resolve())
        return 0
    except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
