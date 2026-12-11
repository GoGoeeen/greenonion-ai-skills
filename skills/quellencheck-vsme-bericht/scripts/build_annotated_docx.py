"""
build_annotated_docx.py
Erstellt eine annotierte Kopie des Nachhaltigkeitsberichts mit grauen Inline-Quellenmarkierungen.
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import RGBColor, Pt
except ImportError:
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "python-docx",
                    "--break-system-packages", "-q"], check=True)
    from docx import Document
    from docx.shared import RGBColor, Pt


def add_source_marker(paragraph, marker_text):
    run = paragraph.add_run(f" [{marker_text}]")
    run.italic = True
    run.font.size = Pt(7)
    run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
    return run


def normalize_for_matching(text):
    text = re.sub(r'(\d)[.,](\d{3})', r'\1\2', text)
    return text.strip().lower()


def find_best_match_paragraph(doc, wert, kontext):
    matches = []
    wert_norm = normalize_for_matching(wert)
    pure_number = re.sub(r'[^\d.,]', '', wert).strip('.,')

    for para in doc.paragraphs:
        para_norm = normalize_for_matching(para.text)
        score = 0
        if pure_number and pure_number in re.sub(r'[^\d]', '', para_norm):
            score += 2
        if wert_norm in para_norm:
            score += 3
        kontext_short = normalize_for_matching(kontext[:30]) if kontext else ""
        if kontext_short and kontext_short in para_norm:
            score += 1
        if score >= 2:
            matches.append((para, score))

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para_norm = normalize_for_matching(para.text)
                    score = 0
                    if pure_number and pure_number in re.sub(r'[^\d]', '', para_norm):
                        score += 2
                    if wert_norm in para_norm:
                        score += 3
                    if score >= 2:
                        matches.append((para, score))

    matches.sort(key=lambda x: -x[1])
    return matches


def build_annotated_docx(source_path, datenpunkte, output_path):
    doc = Document(source_path)
    annotated_count = 0
    skipped_count = 0
    annotated_paras = set()

    belegte = [dp for dp in datenpunkte
               if dp.get("quelle") and dp.get("status") in ("✅ Belegt", "🔵 Berechnung", "⚠️ Schätzwert")]

    for dp in belegte:
        wert = dp.get("wert", "")
        kontext = dp.get("kontext", "")
        quelle = dp.get("quelle", "")
        marker = f"Quelle: {quelle}"

        matches = find_best_match_paragraph(doc, wert, kontext)
        if not matches:
            skipped_count += 1
            continue

        best_para, score = matches[0]
        para_id = id(best_para._element)

        if para_id in annotated_paras:
            annotated = False
            for para, s in matches[1:]:
                para_id2 = id(para._element)
                if para_id2 not in annotated_paras:
                    add_source_marker(para, marker)
                    annotated_paras.add(para_id2)
                    annotated_count += 1
                    annotated = True
                    break
            if not annotated:
                skipped_count += 1
        else:
            add_source_marker(best_para, marker)
            annotated_paras.add(para_id)
            annotated_count += 1

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    print(f"Annotiert: {annotated_count} | Kein Match: {skipped_count}")
    print(f"Gespeichert: {output_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--datenpunkte", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    with open(args.datenpunkte, "r", encoding="utf-8") as f:
        data = json.load(f)
    datenpunkte = data.get("datenpunkte", data) if isinstance(data, dict) else data
    build_annotated_docx(args.source, datenpunkte, args.output)


if __name__ == "__main__":
    main()
