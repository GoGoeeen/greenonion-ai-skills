"""
GreenOnion Word Document Template
==================================
Erstellt Word-Dokumente mit vollständigem GreenOnion Branding:
- Logo im Header
- Gilroy-Schriftarten (mit Calibri-Fallback)
- Grüner Seitenrahmen (optional)
- Brand-Farben

Requirements:
    pip install python-docx

Usage:
    from greenonion_docx_template import create_greenonion_document, set_font_gilroy

    doc = create_greenonion_document()
    # ... add content ...
    doc.save('output.docx')
"""

from docx import Document
from docx.shared import RGBColor, Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
from pathlib import Path


# === BRAND COLORS ===
TURQUOISE_RGB = (77, 195, 189)  # #4DC3BD
DARK_GREEN_RGB = (0, 53, 48)    # #003530
DARK_GREY_RGB = (51, 51, 51)    # #333333
WHITE_RGB = (255, 255, 255)     # #FFFFFF


# === ASSET PATHS ===
LOGO_PATH = os.environ.get("GREENONION_LOGO_PATH", str(Path(__file__).resolve().parents[1] / "assets" / "Logo-dark-transparent.png"))
FONT_PATH = os.environ.get("GREENONION_FONT_DIR", "")


def check_gilroy_installed():
    """
    Prüft, ob Gilroy-Schriftarten im System installiert sind.

    Returns:
        bool: True wenn Gilroy installiert, False wenn Fallback nötig
    """
    fonts_dir = Path(os.environ.get('WINDIR', 'C:\\Windows')) / 'Fonts'
    gilroy_regular = fonts_dir / 'Gilroy-Regular.ttf'
    gilroy_bold = fonts_dir / 'Gilroy-Bold.ttf'

    if gilroy_regular.exists() and gilroy_bold.exists():
        print("✓ Gilroy-Schriftarten sind installiert")
        return True
    else:
        print("⚠️ Gilroy nicht gefunden. Calibri wird als Fallback verwendet.")
        print(f"   Installiere Fonts aus: {FONT_PATH}")
        return False


def add_greenonion_logo(doc):
    """
    Fügt GreenOnion Logo in den Header des Dokuments ein.

    Args:
        doc: Document object

    Returns:
        Paragraph: Header paragraph mit Logo
    """
    section = doc.sections[0]
    header = section.header
    header_para = header.paragraphs[0]

    # Logo einfügen
    logo_run = header_para.add_run()
    try:
        logo_run.add_picture(LOGO_PATH, width=Inches(1.8))
        header_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        print("✓ Logo im Header eingefügt")
    except Exception as e:
        print(f"⚠️ Logo konnte nicht eingefügt werden: {e}")
        print(f"   Prüfe Pfad: {LOGO_PATH}")

    return header_para


def set_font_gilroy(run, size=11, bold=False, color_rgb=DARK_GREEN_RGB):
    """
    Setzt Gilroy-Schriftart mit automatischem Calibri-Fallback.

    Args:
        run: docx Run-Objekt
        size: Schriftgröße in Punkten (default: 11)
        bold: Bool für Fettdruck, nutzt Gilroy-Bold (default: False)
        color_rgb: RGB-Tuple für Textfarbe (default: Dark Green)

    Returns:
        Run: Modifiziertes Run-Objekt
    """
    font_name = 'Gilroy-Bold' if bold else 'Gilroy-Regular'

    # Primäre Schriftart setzen
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(*color_rgb)

    # Schriftart für komplexe Skripte (wichtig für Rendering)
    try:
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    except:
        # Fallback auf Calibri wenn Gilroy nicht installiert
        run.font.name = 'Calibri'
        try:
            run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
        except:
            pass  # Falls auch das fehlschlägt, Standard-Font verwenden

    return run


def add_green_page_border(section, color='4DC3BD'):
    """
    Fügt grünen Rahmen um alle Seiten hinzu.

    Args:
        section: Section-Objekt des Dokuments
        color: Hex-Farbe ohne # (default: Turquoise '4DC3BD')
    """
    sectPr = section._sectPr
    pgBorders = OxmlElement('w:pgBorders')
    pgBorders.set(qn('w:offsetFrom'), 'page')

    for border_name in ['top', 'left', 'bottom', 'right']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '12')  # 12pt Linienbreite
        border.set(qn('w:space'), '24')  # 24pt Abstand vom Rand
        border.set(qn('w:color'), color)
        pgBorders.append(border)

    sectPr.append(pgBorders)
    print(f"✓ Grüner Seitenrahmen hinzugefügt (Farbe: #{color})")


def add_footer_with_company_info(doc):
    """
    Fügt Footer mit GreenOnion-Firmendaten hinzu.

    Args:
        doc: Document object
    """
    section = doc.sections[0]
    footer = section.footer

    # Footer-Inhalt in 3 Zeilen
    footer_para1 = footer.paragraphs[0]
    footer_para1.text = "GreenOnion FlexCo, Dr. Ludwig Riegerstrasse 15/10, 2340 Mödling        greenonion.at"
    footer_para1.alignment = WD_ALIGN_PARAGRAPH.CENTER

    footer_para2 = footer.add_paragraph()
    footer_para2.text = "IBAN: [IBAN aus lokaler Konfiguration]"
    footer_para2.alignment = WD_ALIGN_PARAGRAPH.CENTER

    footer_para3 = footer.add_paragraph()
    footer_para3.text = "FN: 480558d    UID: [UID aus lokaler Konfiguration]"
    footer_para3.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Schriftart und -größe für alle Footer-Paragraphen
    for para in [footer_para1, footer_para2, footer_para3]:
        for run in para.runs:
            run.font.size = Pt(8)
            run.font.name = 'Gilroy-Regular'
            run.font.color.rgb = RGBColor(*DARK_GREEN_RGB)

    print("✓ Footer mit Firmendaten hinzugefügt")


def create_greenonion_document(include_border=True, include_footer=True):
    """
    Erstellt ein neues Word-Dokument mit vollständigem GreenOnion Branding.

    Args:
        include_border: Bool, fügt grünen Seitenrahmen hinzu (default: True)
        include_footer: Bool, fügt Footer mit Firmendaten hinzu (default: True)

    Returns:
        Document: Formatiertes docx Document-Objekt
    """
    print("=== GreenOnion Word-Dokument wird erstellt ===")

    # Gilroy-Fonts prüfen
    check_gilroy_installed()

    # Neues Dokument
    doc = Document()

    # Seiteneinrichtung
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    print("✓ Seitenränder gesetzt (0.8\" oben/unten, 1\" links/rechts)")

    # Logo in Header einfügen
    add_greenonion_logo(doc)

    # Grüner Rahmen (optional)
    if include_border:
        add_green_page_border(section)

    # Footer mit Firmendaten (optional)
    if include_footer:
        add_footer_with_company_info(doc)

    print("✓ Dokument erfolgreich erstellt\n")
    return doc


def add_heading_gilroy(doc, text, level=1, color_rgb=DARK_GREEN_RGB):
    """
    Fügt Überschrift mit Gilroy-Bold hinzu.

    Args:
        doc: Document object
        text: Überschriftentext
        level: Heading-Level 1-3 (default: 1)
        color_rgb: RGB-Tuple für Farbe (default: Dark Green)

    Returns:
        Paragraph: Überschriften-Paragraph
    """
    # Größen je nach Level
    sizes = {1: 32, 2: 20, 3: 13}
    size = sizes.get(level, 16)

    heading = doc.add_heading(level=level)
    heading.text = ''  # Leeren, da wir custom formatting wollen

    run = heading.add_run(text)
    set_font_gilroy(run, size=size, bold=True, color_rgb=color_rgb)

    # Spacing
    heading.paragraph_format.space_before = Pt(12)
    heading.paragraph_format.space_after = Pt(6)

    return heading


def add_paragraph_gilroy(doc, text, bold=False, size=11, color_rgb=DARK_GREEN_RGB):
    """
    Fügt Paragraph mit Gilroy-Schriftart hinzu.

    Args:
        doc: Document object
        text: Paragraph-Text
        bold: Bool für Fettdruck (default: False)
        size: Schriftgröße (default: 11)
        color_rgb: RGB-Tuple für Farbe (default: Dark Green)

    Returns:
        Paragraph: Paragraph-Objekt
    """
    para = doc.add_paragraph()
    run = para.add_run(text)
    set_font_gilroy(run, size=size, bold=bold, color_rgb=color_rgb)

    # Spacing
    para.paragraph_format.space_after = Pt(6)
    para.paragraph_format.line_spacing = 1.15

    return para


# === MAIN EXAMPLE ===
if __name__ == "__main__":
    """
    Beispiel-Dokument erstellen
    """

    # Dokument mit vollem Branding erstellen
    doc = create_greenonion_document(include_border=True, include_footer=True)

    # Titel (H1, grün)
    add_heading_gilroy(doc, "Vertraulichkeitsvereinbarung (NDA)", level=1, color_rgb=DARK_GREEN_RGB)

    # Untertitel (H2)
    add_heading_gilroy(doc, "zwischen GreenOnion und Partner", level=2, color_rgb=TURQUOISE_RGB)

    # Normaler Text
    add_paragraph_gilroy(doc,
        "Diese Vereinbarung regelt die vertrauliche Behandlung aller Informationen, "
        "die im Rahmen der Zusammenarbeit ausgetauscht werden.",
        bold=False
    )

    # Fetter Text
    add_paragraph_gilroy(doc,
        "Wichtiger Hinweis: Alle Informationen sind streng vertraulich zu behandeln.",
        bold=True
    )

    # Abschnitt (H3)
    add_heading_gilroy(doc, "§ 1 Zweck und Geltungsbereich", level=3)

    # Weiterer Text
    add_paragraph_gilroy(doc,
        "Der Zweck dieser Vereinbarung ist der Schutz vertraulicher Geschäftsinformationen "
        "und geistigen Eigentums beider Parteien."
    )

    # Speichern
    output_path = "GreenOnion_Beispieldokument.docx"
    doc.save(output_path)
    print(f"✅ Dokument gespeichert: {output_path}")
