"""
build_quellennachweis.py
Erstellt das Excel-Quellennachweis-Dokument im GreenOnion Corporate Design.
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

try:
    import openpyxl
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "openpyxl",
                    "--break-system-packages", "-q"], check=True)
    import openpyxl
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

DARK_GREEN = "1A3C2A"
TEAL = "2E7D6E"
WHITE = "FFFFFF"
LIGHT_GRAY = "F5F5F5"

STATUS_COLORS = {
    "✅ Belegt": "C8E6C9",
    "⚠️ Schätzwert": "FFF9C4",
    "❌ Lücke": "FFCDD2",
    "🔵 Berechnung": "E3F2FD",
}

def make_header_style(color=DARK_GREEN, font_color=WHITE, bold=True, size=10):
    return {
        "fill": PatternFill("solid", fgColor=color),
        "font": Font(bold=bold, color=font_color, size=size, name="Calibri"),
        "alignment": Alignment(horizontal="center", vertical="center", wrap_text=True)
    }

def apply_style(cell, style_dict):
    for attr, val in style_dict.items():
        setattr(cell, attr, val)

def thin_border():
    side = Side(style="thin", color="CCCCCC")
    return Border(left=side, right=side, top=side, bottom=side)

def build_quellennachweis_sheet(ws, datenpunkte):
    ws.title = "Quellennachweis"
    ws.merge_cells("A1:H1")
    ws["A1"] = "QUELLENNACHWEIS — NACHHALTIGKEITSBERICHT"
    apply_style(ws["A1"], make_header_style(DARK_GREEN, WHITE, True, 12))
    ws.row_dimensions[1].height = 28

    headers = ["ID", "Typ", "Datenpunkt / Wert", "Kontext (Berichtsstelle)",
               "Quelldokument", "Wörtliches Zitat", "Status", "Hinweise / Konflikte"]
    widths = [6, 16, 36, 45, 40, 55, 14, 40]

    for col_idx, (header, width) in enumerate(zip(headers, widths), 1):
        cell = ws.cell(row=2, column=col_idx, value=header)
        apply_style(cell, make_header_style(TEAL, WHITE, True, 9))
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    ws.row_dimensions[2].height = 20
    ws.freeze_panes = "A3"

    for row_idx, dp in enumerate(datenpunkte, 3):
        status = dp.get("status", "❌ Lücke")
        bg_color = STATUS_COLORS.get(status, "FFFFFF")
        row_data = [
            dp.get("id", row_idx - 2), dp.get("typ", ""), dp.get("wert", ""),
            dp.get("kontext", ""), dp.get("quelle", ""), dp.get("zitat", ""),
            status, dp.get("hinweis", "")
        ]
        for col_idx, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.border = thin_border()
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.font = Font(size=9, name="Calibri")
            if col_idx == 7:
                cell.fill = PatternFill("solid", fgColor=bg_color)
                cell.font = Font(size=9, name="Calibri", bold=True)
            elif row_idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=LIGHT_GRAY)
        ws.row_dimensions[row_idx].height = 28

    ws.auto_filter.ref = f"A2:H{len(datenpunkte) + 2}"

def build_statusuebersicht_sheet(ws, datenpunkte, firma, version, datum):
    ws.title = "Statusübersicht"
    counts = {"✅ Belegt": 0, "⚠️ Schätzwert": 0, "❌ Lücke": 0, "🔵 Berechnung": 0}
    luecken = []
    konflikte = []

    for dp in datenpunkte:
        status = dp.get("status", "❌ Lücke")
        if status in counts:
            counts[status] += 1
        if status == "❌ Lücke":
            luecken.append(dp)
        if dp.get("hinweis") and ("Konflikt" in dp.get("hinweis", "") or
                                   "widersprüchlich" in dp.get("hinweis", "").lower()):
            konflikte.append(dp)

    total = sum(counts.values())
    ws.merge_cells("A1:D1")
    ws["A1"] = f"QUELLENCHECK STATUS — {firma.upper()} — v{version} — {datum}"
    apply_style(ws["A1"], make_header_style(DARK_GREEN, WHITE, True, 11))
    ws.row_dimensions[1].height = 26
    ws["A3"] = "GESAMT-STATUS"
    apply_style(ws["A3"], make_header_style(TEAL, WHITE, True, 10))
    ws.merge_cells("A3:D3")

    stats = [
        ("✅ Belegt", counts["✅ Belegt"], f"{counts['✅ Belegt']/total*100:.0f}%" if total else "0%", "C8E6C9"),
        ("⚠️ Schätzwert", counts["⚠️ Schätzwert"], f"{counts['⚠️ Schätzwert']/total*100:.0f}%" if total else "0%", "FFF9C4"),
        ("❌ Lücke", counts["❌ Lücke"], f"{counts['❌ Lücke']/total*100:.0f}%" if total else "0%", "FFCDD2"),
        ("🔵 Berechnung", counts["🔵 Berechnung"], f"{counts['🔵 Berechnung']/total*100:.0f}%" if total else "0%", "E3F2FD"),
    ]

    for r_offset, (label, count, pct, color) in enumerate(stats, 4):
        ws.cell(row=r_offset, column=1, value=label).font = Font(bold=True, size=10, name="Calibri")
        ws.cell(row=r_offset, column=2, value=count).font = Font(size=10, name="Calibri")
        ws.cell(row=r_offset, column=3, value=pct).font = Font(size=10, name="Calibri")
        for col in range(1, 4):
            ws.cell(row=r_offset, column=col).fill = PatternFill("solid", fgColor=color)
            ws.cell(row=r_offset, column=col).border = thin_border()

    ws.cell(row=8, column=1, value="GESAMT").font = Font(bold=True, size=10, name="Calibri")
    ws.cell(row=8, column=2, value=total).font = Font(bold=True, size=10, name="Calibri")
    for col in range(1, 4):
        ws.cell(row=8, column=col).border = thin_border()

    ws["A10"] = "KRITISCHE LÜCKEN (❌)"
    apply_style(ws["A10"], make_header_style("CC0000", WHITE, True, 10))
    ws.merge_cells("A10:D10")

    if luecken:
        for r_offset, dp in enumerate(luecken, 11):
            ws.cell(row=r_offset, column=1, value=dp.get("id", "")).font = Font(size=9)
            ws.cell(row=r_offset, column=2, value=dp.get("wert", "")).font = Font(size=9)
            ws.cell(row=r_offset, column=3, value=dp.get("kontext", "")[:80]).font = Font(size=9)
            ws.cell(row=r_offset, column=4, value=dp.get("hinweis", "")).font = Font(size=9)
            for col in range(1, 5):
                ws.cell(row=r_offset, column=col).fill = PatternFill("solid", fgColor="FFCDD2")
                ws.cell(row=r_offset, column=col).border = thin_border()
    else:
        ws.cell(row=11, column=1, value="Keine kritischen Lücken.").font = Font(size=9, color="006600")

    konflikte_row = 13 + len(luecken)
    ws.cell(row=konflikte_row, column=1).value = "KONFLIKTE ZWISCHEN QUELLEN"
    apply_style(ws.cell(row=konflikte_row, column=1), make_header_style("E65100", WHITE, True, 10))
    ws.merge_cells(f"A{konflikte_row}:D{konflikte_row}")

    if konflikte:
        for r_offset, dp in enumerate(konflikte, konflikte_row + 1):
            ws.cell(row=r_offset, column=1, value=dp.get("id", "")).font = Font(size=9)
            ws.cell(row=r_offset, column=2, value=dp.get("wert", "")).font = Font(size=9)
            ws.cell(row=r_offset, column=3, value=dp.get("hinweis", "")[:100]).font = Font(size=9)
    else:
        ws.cell(row=konflikte_row + 1, column=1,
                value="Keine Konflikte gefunden.").font = Font(size=9, color="006600")

    for col_idx, width in enumerate([8, 30, 60, 50], 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = width

def build_quellenlegende_sheet(ws, quellen_list):
    ws.title = "Quellenlegende"
    ws.merge_cells("A1:E1")
    ws["A1"] = "QUELLENLEGENDE — VERWENDETE DOKUMENTE"
    apply_style(ws["A1"], make_header_style(DARK_GREEN, WHITE, True, 11))
    ws.row_dimensions[1].height = 26

    headers = ["Kürzel", "Dateiname", "Dokumenttyp", "Datum / Version", "Anmerkung"]
    widths = [12, 55, 30, 20, 40]
    for col_idx, (header, width) in enumerate(zip(headers, widths), 1):
        cell = ws.cell(row=2, column=col_idx, value=header)
        apply_style(cell, make_header_style(TEAL, WHITE, True, 9))
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    for row_idx, quelle in enumerate(quellen_list, 3):
        for col_idx, key in enumerate(["kuerzel", "dateiname", "typ", "datum", "anmerkung"], 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=quelle.get(key, ""))
            cell.font = Font(size=9, name="Calibri")
            cell.border = thin_border()
            if row_idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=LIGHT_GRAY)
    ws.freeze_panes = "A3"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--datenpunkte", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--firma", default="Kunde")
    parser.add_argument("--version", default="1")
    args = parser.parse_args()

    with open(args.datenpunkte, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, dict):
        datenpunkte = data.get("datenpunkte", [])
        quellen_list = data.get("quellen", [])
    else:
        datenpunkte = data
        quellen_list = []

    datum = datetime.now().strftime("%d.%m.%Y")
    wb = openpyxl.Workbook()
    ws1 = wb.active
    ws2 = wb.create_sheet()
    ws3 = wb.create_sheet()

    build_quellennachweis_sheet(ws1, datenpunkte)
    build_statusuebersicht_sheet(ws2, datenpunkte, args.firma, args.version, datum)
    build_quellenlegende_sheet(ws3, quellen_list)
    wb.active = ws1

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.output)
    print(f"Gespeichert: {args.output}")
    counts = {}
    for dp in datenpunkte:
        s = dp.get("status", "❌ Lücke")
        counts[s] = counts.get(s, 0) + 1
    print(f"Status: {counts}")

if __name__ == "__main__":
    main()
