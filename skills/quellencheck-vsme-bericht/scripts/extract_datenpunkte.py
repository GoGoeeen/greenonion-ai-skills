"""
extract_datenpunkte.py
Extrahiert alle verifizierbaren Datenpunkte aus einem VSME-Nachhaltigkeitsbericht DOCX.
Liefert strukturiertes JSON für den Quellencheck-Workflow.

Usage:
  python extract_datenpunkte.py --docx "PFAD.docx" --output /tmp/datenpunkte.json
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.table import Table
except ImportError:
    print("Installiere python-docx...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "python-docx",
                    "--break-system-packages", "-q"], check=True)
    from docx import Document
    from docx.table import Table


# Muster für Datenpunkte — NUR mit expliziter Einheit (kein Bare-Number-Fallback)
NUMERIC_PATTERN = re.compile(
    r"""
    (?<!\d)                                   # Nicht direkt nach Ziffer (kein Datumsfragment)
    \d{1,3}(?:[.,]\d{3})*(?:[.,]\d+)?        # Zahl mit optionalem Tausendertrenner
    \s*
    (?:                                       # Pflicht-Einheit
        kWh|MWh|GWh|                         # Energie
        t\s?CO[2₂]e?|kg\s?CO[2₂]e?|         # Emissionen
        m³|m3|                               # Volumen
        kg|(?<!\w)t(?!\w)|Tonnen|            # Gewicht (t nur allein)
        EUR|€|                               # Geld
        \s?%|Prozent|                        # Prozent
        \s?Mitarbeitende|\s?Personen|        # Personen
        \s?Stunden|                          # Zeit
        kW|MW                               # Leistung
    )
    """,
    re.VERBOSE | re.IGNORECASE
)

# Benannte Fakten die gezielt gesucht werden
NAMED_FACTS = [
    # Zertifizierungen
    (r"ISO\s*50001", "Zertifizierung"),
    (r"EU\s*Eco\s*Label|Umweltzeichen", "Zertifizierung"),
    (r"EMAS", "Zertifizierung"),
    # Klimaziele
    (r"Klimaneutral\w*\s+bis\s+\d{4}", "Klimaziel"),
    (r"Net.?Zero\s+\d{4}", "Klimaziel"),
    (r"carbon.?neutral\w*", "Klimaziel"),
    # Scope-Angaben
    (r"Scope\s+[123]", "GHG-Scope"),
    (r"THG.{0,20}(?:Scope|Emissionen)", "THG"),
    # Soziales
    (r"Fluktuationsrate|Fluktuation", "Sozial-KPI"),
    (r"Gender\s*Pay\s*Gap|Lohnlücke", "Sozial-KPI"),
    (r"Arbeitsunfall|Unfallrate", "Sozial-KPI"),
    (r"Weiterbildung\w*stunden?", "Sozial-KPI"),
    # Energie
    (r"erneuerbar\w*\s+Energie|Anteil\s+erneuerbar", "Energie"),
    (r"Biogas|ZEMKA", "Energie"),
    # Wasser
    (r"Wasserverbrauch|Wassermenge", "Wasser"),
    # Abfall
    (r"Abfallmenge|Recycling\w*quote|Abfall\w*aufkommen", "Abfall"),
    # Governance
    (r"Führungskräfte\w*\s+(?:Anteil|weiblich|männlich|\d+\s*%)", "Governance"),
    (r"Aufsichtsrat|Leitungsorgan|Board", "Governance"),
]


def iter_all_text_blocks(doc):
    """Iteriert über alle Textblöcke im Dokument (Absätze + Tabellenzellen)."""
    for para in doc.paragraphs:
        if para.text.strip():
            yield "paragraph", para.style.name, para.text.strip(), None

    for i, table in enumerate(doc.tables):
        for row_idx, row in enumerate(table.rows):
            for col_idx, cell in enumerate(row.cells):
                cell_text = cell.text.strip()
                if cell_text:
                    yield "table_cell", f"Tabelle {i+1}, Zeile {row_idx+1}, Spalte {col_idx+1}", cell_text, i


def extract_datenpunkte(docx_path: str) -> list:
    """Extrahiert alle verifizierbaren Datenpunkte aus dem DOCX."""
    doc = Document(docx_path)
    datenpunkte = []
    seen_values = set()
    dp_id = 1

    for block_type, location, text, table_idx in iter_all_text_blocks(doc):
        # 1. Numerische Datenpunkte
        for match in NUMERIC_PATTERN.finditer(text):
            value = match.group().strip()
            start = max(0, match.start() - 50)
            end = min(len(text), match.end() + 50)
            context = text[start:end].strip()

            dedup_key = f"{value}|{context[:30]}"
            if dedup_key in seen_values:
                continue
            seen_values.add(dedup_key)

            datenpunkte.append({
                "id": dp_id,
                "typ": "Zahlenwert",
                "wert": value,
                "kontext": context,
                "block_typ": block_type,
                "position": location,
                "quelle": None,
                "zitat": None,
                "status": None,
                "hinweis": None
            })
            dp_id += 1

        # 2. Benannte Fakten — einmal pro Typ deduplizieren
        for pattern, kategorie in NAMED_FACTS:
            for match in re.finditer(pattern, text, re.IGNORECASE):
                start = max(0, match.start() - 30)
                end = min(len(text), match.end() + 80)
                context = text[start:end].strip()

                # Dedupliziere pro normalisiertem Wert (nicht pro Kontext)
                dedup_key = f"{kategorie}|{match.group().lower().strip()}"
                if dedup_key in seen_values:
                    continue
                seen_values.add(dedup_key)

                datenpunkte.append({
                    "id": dp_id,
                    "typ": kategorie,
                    "wert": match.group(),
                    "kontext": context,
                    "block_typ": block_type,
                    "position": location,
                    "quelle": None,
                    "zitat": None,
                    "status": None,
                    "hinweis": None
                })
                dp_id += 1

    return datenpunkte


def main():
    parser = argparse.ArgumentParser(description="Extrahiere Datenpunkte aus VSME-Bericht DOCX")
    parser.add_argument("--docx", required=True, help="Pfad zum Berichts-DOCX")
    parser.add_argument("--output", required=True, help="Ausgabe JSON-Datei")
    args = parser.parse_args()

    if not Path(args.docx).exists():
        print(f"FEHLER: Datei nicht gefunden: {args.docx}")
        sys.exit(1)

    print(f"Lese {args.docx}...")
    datenpunkte = extract_datenpunkte(args.docx)
    print(f"Gefunden: {len(datenpunkte)} Datenpunkte")

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(datenpunkte, f, ensure_ascii=False, indent=2)

    print(f"Gespeichert: {args.output}")

    typen = {}
    for dp in datenpunkte:
        typen[dp["typ"]] = typen.get(dp["typ"], 0) + 1
    for typ, count in sorted(typen.items(), key=lambda x: -x[1]):
        print(f"  {typ}: {count}")


if __name__ == "__main__":
    main()
