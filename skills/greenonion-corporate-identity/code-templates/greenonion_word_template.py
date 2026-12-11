"""
GreenOnion Word Document Template with CI Branding
===================================================
Automatically creates Word documents with:
- GreenOnion logo in header
- Gilroy fonts (Regular & Bold)
- Green page border
- Proper spacing and formatting

Author: Claude & Martin Watzka
Date: 2025-10-24
"""

import os
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ============================================================================
# GREENONION BRAND CONSTANTS
# ============================================================================

# Logo path (primary: from CI skill folder, fallback: original location)
LOGO_PATH_PRIMARY = os.environ.get("GREENONION_LOGO_PATH", str(Path(__file__).resolve().parents[1] / "assets" / "Logo-dark-transparent.png"))
LOGO_PATH_FALLBACK = str(Path(__file__).resolve().parents[1] / 'assets' / 'Logo-dark-transparent.png')

# Use primary path
LOGO_PATH = LOGO_PATH_PRIMARY

# Brand colors (RGB tuples)
TURQUOISE = (77, 195, 189)      # #4DC3BD - Primary brand color
DARK_GREEN = (0, 53, 48)        # #003530 - Secondary brand color
DARK_GREY = (51, 51, 51)        # #333333 - Body text alternative
WHITE = (255, 255, 255)         # #FFFFFF

# Font names
FONT_REGULAR = 'Gilroy-Regular'
FONT_BOLD = 'Gilroy-Bold'
FONT_FALLBACK = 'Calibri'

# ============================================================================
# CORE FUNCTIONS
# ============================================================================

def add_greenonion_logo(doc, width=1.8):
    """
    Adds GreenOnion logo to document header

    Args:
        doc: Document object
        width: Logo width in inches (default: 1.8)

    Returns:
        header_paragraph: The paragraph containing the logo
    """
    section = doc.sections[0]
    header = section.header

    # Clear existing header content
    header_para = header.paragraphs[0] if header.paragraphs else header.add_paragraph()

    # Insert logo
    logo_run = header_para.add_run()
    try:
        logo_run.add_picture(LOGO_PATH, width=Inches(width))
        header_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        print("✓ Logo erfolgreich eingefügt")
    except FileNotFoundError:
        # Try fallback location
        try:
            logo_run.add_picture(LOGO_PATH_FALLBACK, width=Inches(width))
            header_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            print("✓ Logo erfolgreich eingefügt (Fallback-Pfad)")
        except FileNotFoundError:
            print(f"⚠️ WARNUNG: Logo nicht gefunden")
            print(f"   Primär: {LOGO_PATH}")
            print(f"   Fallback: {LOGO_PATH_FALLBACK}")
            print("   Dokument wird ohne Logo erstellt.")

    return header_para


def set_font_gilroy(run, size=11, bold=False, color_rgb=DARK_GREEN):
    """
    Sets Gilroy font with automatic fallback to Calibri

    Args:
        run: docx run object
        size: Font size in pt (default: 11)
        bold: Use Gilroy-Bold if True (default: False = Gilroy-Regular)
        color_rgb: RGB tuple for text color (default: DARK_GREEN)
    """
    font_name = FONT_BOLD if bold else FONT_REGULAR

    # Set primary font
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(*color_rgb)

    # Set font for complex scripts (ensures proper rendering)
    try:
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    except Exception:
        # Fallback to Calibri if Gilroy not installed
        run.font.name = FONT_FALLBACK
        try:
            run._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_FALLBACK)
        except:
            pass
        print(f"⚠️ Warnung: {font_name} nicht verfügbar, nutze {FONT_FALLBACK}")


# NOTE: Page borders are NOT part of GreenOnion CI
# This function is DEPRECATED and should NOT be used
def add_green_page_border(section, color_hex='4DC3BD'):
    """
    DEPRECATED: Page borders are NOT part of GreenOnion CI

    GreenOnion brand guidelines specify clean, professional documents
    WITHOUT decorative page borders. Do not use this function.

    Raises:
        NotImplementedError: Always - borders are not CI-compliant
    """
    raise NotImplementedError(
        "❌ Page borders are NOT part of GreenOnion CI. "
        "Use clean layouts without decorative borders."
    )


def set_paragraph_spacing(paragraph, space_before=0, space_after=0):
    """
    Sets paragraph spacing before and after

    Args:
        paragraph: Paragraph object
        space_before: Points before paragraph (default: 0)
        space_after: Points after paragraph (default: 0)
    """
    paragraph.paragraph_format.space_before = Pt(space_before)
    paragraph.paragraph_format.space_after = Pt(space_after)


def add_footer_text(doc, text, font_size=8, color_rgb=DARK_GREY):
    """
    Adds centered footer text to document

    Args:
        doc: Document object
        text: Footer text content
        font_size: Font size in pt (default: 8)
        color_rgb: Text color RGB tuple (default: DARK_GREY)
    """
    section = doc.sections[0]
    footer = section.footer
    footer_para = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()

    footer_para.text = text
    footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for run in footer_para.runs:
        run.font.size = Pt(font_size)
        run.font.color.rgb = RGBColor(*color_rgb)


# ============================================================================
# MAIN DOCUMENT CREATION FUNCTION
# ============================================================================

def create_greenonion_document(with_border=False):
    """
    Creates a new Word document with full GreenOnion branding

    Args:
        with_border: DEPRECATED - borders are not CI-compliant (default: False)

    Returns:
        doc: Configured Document object ready for content

    Note:
        Page borders are NOT part of GreenOnion CI. The with_border parameter
        is kept for backwards compatibility but should always be False.
    """
    print("=" * 60)
    print("GreenOnion Word-Dokument wird erstellt...")
    print("=" * 60)

    # Create document
    doc = Document()

    # Page setup
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    print("✓ Seitenränder konfiguriert")

    # Add logo to header
    add_greenonion_logo(doc)

    # NOTE: NO page borders - GreenOnion CI uses clean, professional layouts
    if with_border:
        print("⚠️ WARNUNG: Page borders sind NICHT Teil der GreenOnion CI!")
        print("   Ignoriere with_border=True - Dokument wird ohne Rahmen erstellt.")

    print("=" * 60)
    print("Dokument bereit für Content!")
    print("=" * 60)

    return doc


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

if __name__ == "__main__":
    # Create document with full branding (NO borders - CI-compliant)
    doc = create_greenonion_document(with_border=False)

    # ========== BEISPIEL 1: TITEL (H1) ==========
    title = doc.add_heading(level=1)
    title_text = title.add_run('Vertraulichkeitsvereinbarung (NDA)')
    set_font_gilroy(title_text, size=20, bold=True, color_rgb=TURQUOISE)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(title, space_after=12)

    # ========== BEISPIEL 2: UNTERTITEL (H2) ==========
    subtitle = doc.add_heading('zwischen', level=2)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in subtitle.runs:
        set_font_gilroy(run, size=12, bold=False, color_rgb=DARK_GREY)
    set_paragraph_spacing(subtitle, space_before=6, space_after=12)

    # ========== BEISPIEL 3: NORMALER TEXT ==========
    p1 = doc.add_paragraph()
    run1 = p1.add_run('GreenOnion GmbH\n')
    set_font_gilroy(run1, size=11, bold=True, color_rgb=DARK_GREEN)

    run2 = p1.add_run('Dr. Ludwig Riegerstraße 15/10\n2340 Mödling\n')
    set_font_gilroy(run2, size=11, bold=False, color_rgb=DARK_GREEN)

    run3 = p1.add_run('(im Folgenden: „GreenOnion")')
    set_font_gilroy(run3, size=11, bold=False, color_rgb=DARK_GREEN)
    set_paragraph_spacing(p1, space_after=12)

    # ========== BEISPIEL 4: PARAGRAPH MIT MIXED FORMATTING ==========
    p2 = doc.add_paragraph()
    run_normal = p2.add_run('Dies ist ein normaler Absatz mit ')
    set_font_gilroy(run_normal, size=11, bold=False, color_rgb=DARK_GREEN)

    run_bold = p2.add_run('fett gedrucktem Text')
    set_font_gilroy(run_bold, size=11, bold=True, color_rgb=DARK_GREEN)

    run_normal2 = p2.add_run(' und wieder normalem Text.')
    set_font_gilroy(run_normal2, size=11, bold=False, color_rgb=DARK_GREEN)
    set_paragraph_spacing(p2, space_after=8)

    # ========== BEISPIEL 5: BULLETPOINTS ==========
    doc.add_paragraph()  # Spacing

    bullets = [
        'Prompt-Architektur und Prompt-Engineering-Methodik',
        'Algorithmen, Modellparameter und Prozessdesigns',
        'Source Code, Datenstrukturen und technische Dokumentationen'
    ]

    for bullet in bullets:
        p = doc.add_paragraph(style='List Bullet')
        run = p.add_run(bullet)
        set_font_gilroy(run, size=11, bold=False, color_rgb=DARK_GREEN)
        set_paragraph_spacing(p, space_after=2)

    # ========== BEISPIEL 6: SECTION HEADING ==========
    doc.add_paragraph()  # Spacing

    h2 = doc.add_heading(level=2)
    h2_run = h2.add_run('§ 1 Zweck und Geltungsbereich')
    set_font_gilroy(h2_run, size=13, bold=True, color_rgb=TURQUOISE)
    set_paragraph_spacing(h2, space_before=12, space_after=6)

    # ========== BEISPIEL 7: FOOTER ==========
    footer_text = (
        "GreenOnion FlexCo, Dr. Ludwig Riegerstrasse 15/10, 2340 Mödling | greenonion.at\n"
        "IBAN: [IBAN aus lokaler Konfiguration] | FN: 480558d | UID: [UID aus lokaler Konfiguration]"
    )
    add_footer_text(doc, footer_text, font_size=8, color_rgb=DARK_GREY)

    # ========== SAVE DOCUMENT ==========
    output_path = '/mnt/user-data/outputs/GreenOnion_Template_Beispiel.docx'
    doc.save(output_path)

    print("\n" + "=" * 60)
    print(f"✓ Dokument gespeichert: {output_path}")
    print("=" * 60)
