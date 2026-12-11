---
name: nachhaltigkeitsbericht-vsme-docx
description: >
  Führt alle freigegebenen Kapitel-MD-Dateien aus Skill 2 zusammen und generiert
  daraus ein professionelles Word-Dokument (.docx) im GreenOnion-Berichtsformat
  (Corporate Design: dunkelgrünes Deckblatt, Teal-Akzente, Impressums-Seite).
  Verwende diesen Skill wenn alle Kapitel freigegeben sind und das finale DOCX
  erstellt werden soll — also bei "erstelle das Word-Dokument", "generiere das
  finale DOCX", "baue den Bericht zusammen", "Skill 3 starten".
  Setzt freigegebene Kapitel-MD-Dateien und checkpoint_state.json aus Skill 2 voraus.
  Output: [FIRMA]_Nachhaltigkeitsbericht_[JAHR].docx
  Dieser Skill ist Teil 3 von 3 der GreenOnion VSME-Berichtssuite.
---

# VSME DOCX-Skill: Finales Word-Dokument generieren

Du nimmst alle freigegebenen Kapitel-MD-Dateien aus Skill 2 und baust daraus
ein professionelles, druckbares Word-Dokument im GreenOnion-Kundenformat.

**Kernprinzip: Kein neuer Inhalt — nur Layout und Struktur.**
Der Text ist bereits in Skill 2 verifiziert und freigegeben. Dieser Skill
übersetzt ihn zuverlässig in das DOCX-Format gemäß GreenOnion Corporate Design.

**Design-Referenz:** `references/layout-spec.md` — enthält alle Farben, Maße,
Deckblatt-Aufbau, Impressum-Aufbau und Teal-Akzent-Details aus dem Musterfirma PDF 2025.

---

## Voraussetzungen prüfen

Vor dem Start:
1. `checkpoint_state.json` lesen → alle Kapitel `freigegeben`?
2. Alle Kapitel-MD-Dateien vorhanden?
3. `master_data.json` für Metadaten (Firma, Jahr, GF-Name, Adresse) verfügbar?

Falls nicht alle Kapitel freigegeben:
```
⚠️  NICHT ALLE KAPITEL FREIGEGEBEN
Offen: [Liste der noch offenen Kapitel]
Optionen:
A) Trotzdem generieren (offene Kapitel als Platzhalter-Seiten)
B) Erst Skill 2 abschließen
```

---

## Phase 1: Inhalte zusammenführen

### 1a: Kapitel-Reihenfolge

Lies die Kapitel-MD-Dateien in dieser Reihenfolge aus `checkpoint_state.json`:

```
1.  Vorwort GF                  [vorwort.datei]
2.  Management Summary          [mgmt_summary.datei]
3.  Kap. 1: Allgemeine Info     [kap1_allgemein.datei]
4.  Kap. 2: Stakeholder         [kap2_stakeholder.datei]
5.  Kap. 3: Wesentlichkeit      [kap3_wesentlich.datei]
6.  Kap. 4: Management          [kap4_management.datei]
7.  Kap. 5a: ESG Umwelt         [kap5a_umwelt.datei]
8.  Kap. 5b: ESG Soziales       [kap5b_sozial.datei]
9.  Kap. 5c: ESG Governance     [kap5c_governance.datei]
10. Kap. 6: Ausblick            [kap6_ausblick.datei]
11. Kap. 7: VSME-Kennzahlen     [kap7_anhang.datei]
```

### 1b: Inhalt parsen

Für jede MD-Datei: Parse Markdown-Struktur in Dokumentelemente:
- `# Heading` → Heading 1
- `## Heading` → Heading 2
- `### Heading` → Heading 3
- `**fett**` → Bold TextRun
- `[GRAFIK: ...]` → Grafik-Platzhalter-Box (siehe Phase 2)
- `[DATENPUNKT FEHLT: ...]` → Rot markierter Platzhalter-Text
- `| Tabelle |` → DOCX-Tabelle
- Bullet-Listen → LevelFormat.BULLET (NIEMALS Unicode-Bullets)
- Nummerierte Listen → LevelFormat.DECIMAL

---

## Phase 2: Dokument-Layout

Lies `references/layout-spec.md` für vollständige Design-Konstanten.

### Kurzreferenz Layout (GreenOnion Corporate Design — PDF 2025)

```javascript
// Design-Konstanten
const FIRMA_NAME      = meta.firma;
const BERICHTSJAHR    = meta.berichtsjahr;
const GF_NAME         = meta.gf_name;
const FIRMA_ADRESSE   = meta.adresse;
const FIRMA_EMAIL     = meta.email;

// Farben
const DUNKELGRUEN_TIEF = "0F4C3A";  // Deckblatt, Impressum-Deko, Kapitel-Block
const DUNKELGRUEN_MID  = "1C5C47";  // Sekundäre dunkle Flächen
const DUNKELGRUEN      = "2D6A4F";  // H1, H2, Tabellen-Header, Linien
const TEAL_AKZENT      = "2DBFAD";  // Infobox-Linie, Impressum-Labels, Dekor
const HELLGRUEN        = "D8F3DC";  // Infobox-Hintergrund
const DUNKELGRAU       = "404040";  // Fließtext, H3
const HELLGRAU         = "F5F5F5";  // Tabellen-Zebrastreifen
const WEISS            = "FFFFFF";  // Text auf dunklen Flächen
const GRAU_SUBTIL      = "888888";  // Captions, Hinweise

// Seite: A4
const PAGE_WIDTH_DXA  = 11906;
const PAGE_HEIGHT_DXA = 16838;
const MARGIN_DXA      = 1134;        // 2cm Ränder
const CONTENT_WIDTH   = 9638;        // Inhaltsbreite

// Schrift
const FONT_DEFAULT = "Arial";
const SIZE_H1      = 32;   // 16pt
const SIZE_H2      = 28;   // 14pt
const SIZE_H3      = 24;   // 12pt Bold
const SIZE_BODY    = 22;   // 11pt
const SIZE_CAPTION = 18;   // 9pt
const SIZE_FOOTER  = 16;   // 8pt
```

### Dokument-Struktur

```
1. Deckblatt    (Section ohne Header/Footer — dunkelgrüner 2-Spalten-Block)
2. Impressum    (Section ohne Header/Footer — Herausgeber + Deko-Spalte)
3. Inhaltsverzeichnis (mit Header/Footer)
4. Kapitel 1–11 (mit Header/Footer)
5. VSME-Kennzahlen-Anhang
```

---

## Phase 3: Code generieren und ausführen

### 3a: Setup

```bash
cd /home/claude
npm install docx
```

### 3b: Generator-Script erstellen

Erstelle `generate_report.js`. Vollständige Struktur in `references/generator-template.md`.

**Aufbau des Scripts:**

```javascript
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Header, Footer, AlignmentType, HeadingLevel, LevelFormat, BorderStyle,
  WidthType, ShadingType, VerticalAlign, PageBreak, TableOfContents,
  SimpleField, TabStopType
} = require('docx');

// 1. Design-Konstanten laden
// 2. Kapitel-MD-Dateien lesen + parsen
// 3. Deckblatt generieren (GreenOnion-Style)
// 4. Impressum generieren (GreenOnion-Style)
// 5. Inhaltsverzeichnis generieren
// 6. Kapitel-Inhalte generieren
// 7. DOCX zusammenbauen
// 8. Validieren
```

### 3c: Ausführen und validieren

```bash
node generate_report.js
python scripts/office/validate.py [FIRMA]_Nachhaltigkeitsbericht_[JAHR].docx
```

Bei Validierungsfehlern: XML entpacken, reparieren, neu packen (DOCX-Skill).

---

## Phase 4: Spezifische Element-Implementierungen

### Deckblatt (GreenOnion PDF-Style)

Das Deckblatt ist eine rahmenlose 2-Spalten-Tabelle die die volle Seite füllt.
Linke Spalte: Dunkelgrüner Hintergrund mit weißem Text (Firmenname + Titel + Jahr).
Rechte Spalte: Weiß mit Dekor-Platzhalter in TEAL.

```javascript
function buildDeckblatt(FIRMA_NAME, BERICHTSJAHR) {
  const noBorder = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const noBorders = { top: noBorder, bottom: noBorder, left: noBorder, right: noBorder,
                      insideH: noBorder, insideV: noBorder };

  // Linke Spalte — dunkelgrüner Block, Text weiß
  const linkeZelle = new TableCell({
    width: { size: 5360, type: WidthType.DXA },
    borders: noBorders,
    shading: { fill: "0F4C3A", type: ShadingType.CLEAR },
    margins: { top: 2880, bottom: 2880, left: 720, right: 720 },
    verticalAlign: VerticalAlign.BOTTOM,
    children: [
      // Kleiner Firmenname oben (subtil, grau-weiß)
      new Paragraph({
        spacing: { before: 0, after: 120 },
        children: [new TextRun({
          text: FIRMA_NAME, size: 18, color: "AAAAAA", font: "Arial"
        })]
      }),
      // Haupttitel "Nachhaltigkeitsbericht"
      new Paragraph({
        spacing: { before: 0, after: 0 },
        children: [new TextRun({
          text: "Nachhaltigkeitsbericht", bold: true, size: 56, color: "FFFFFF", font: "Arial"
        })]
      }),
      // Jahr
      new Paragraph({
        spacing: { before: 0, after: 1440 },
        children: [new TextRun({
          text: String(BERICHTSJAHR), size: 56, color: "FFFFFF", font: "Arial"
        })]
      }),
      // GreenOnion-Hinweis ganz unten (sehr klein)
      new Paragraph({
        spacing: { before: 0, after: 0 },
        children: [new TextRun({
          text: "Erstellt mit Unterstützung von GreenOnion | office@greenonion.at",
          size: 14, color: "557A6B", font: "Arial"
        })]
      })
    ]
  });

  // Rechte Spalte — Dekor-Platzhalter
  const rechteZelle = new TableCell({
    width: { size: 6546, type: WidthType.DXA },
    borders: noBorders,
    shading: { fill: "FFFFFF", type: ShadingType.CLEAR },
    margins: { top: 1440, bottom: 1440, left: 720, right: 720 },
    verticalAlign: VerticalAlign.CENTER,
    children: [
      new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({
          text: "[ DECKBLATT GRAFIK EINFÜGEN ]",
          size: 18, color: "2DBFAD", italics: true, font: "Arial"
        })]
      }),
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: 120 },
        children: [new TextRun({
          text: "Geschwungene Design-Elemente (Wellenlinien in Teal/Dunkelgrün)",
          size: 16, color: "AAAAAA", italics: true, font: "Arial"
        })]
      })
    ]
  });

  return new Table({
    width: { size: 11906, type: WidthType.DXA },
    columnWidths: [5360, 6546],
    borders: noBorders,
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [linkeZelle, rechteZelle]
    })]
  });
}
```

**Section für Deckblatt (kein Header/Footer, kein Rand):**
```javascript
{
  properties: {
    page: {
      size: { width: 11906, height: 16838 },
      margin: { top: 0, right: 0, bottom: 0, left: 0 }
    }
  },
  children: [buildDeckblatt(FIRMA_NAME, BERICHTSJAHR), new Paragraph({ children: [new PageBreak()] })]
}
```

---

### Impressum / Herausgeber-Seite (GreenOnion PDF-Style)

```javascript
function buildImpressum(meta) {
  const noBorder = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const noBorders = { top: noBorder, bottom: noBorder, left: noBorder, right: noBorder,
                      insideH: noBorder, insideV: noBorder };

  // Hilfsfunktion: Label (TEAL_AKZENT, Caps, sehr klein)
  function label(text) {
    return new Paragraph({
      spacing: { before: 480, after: 80 },
      children: [new TextRun({
        text: text.toUpperCase(), size: 14, color: "2DBFAD",
        bold: true, font: "Arial", allCaps: true
      })]
    });
  }

  // Linke Spalte — weißer Hintergrund, Herausgeber-Info
  const linkeZelle = new TableCell({
    width: { size: 5953, type: WidthType.DXA },
    borders: noBorders,
    shading: { fill: "FFFFFF", type: ShadingType.CLEAR },
    margins: { top: 1440, bottom: 1440, left: 1134, right: 720 },
    children: [
      label("Herausgeber:"),
      new Paragraph({ spacing: { before: 0, after: 40 }, children: [
        new TextRun({ text: meta.firma, bold: true, size: 18, font: "Arial", color: "404040" })
      ]}),
      new Paragraph({ spacing: { before: 0, after: 40 }, children: [
        new TextRun({ text: meta.adresse || "Adresse", size: 18, font: "Arial", color: "404040" })
      ]}),
      new Paragraph({ spacing: { before: 0, after: 0 }, children: [
        new TextRun({ text: "E: " + (meta.email || "[E-Mail-Adresse]"), size: 18,
          font: "Arial", color: "2D6A4F" })
      ]}),

      label("Konzept, Design & Umsetzung:"),
      new Paragraph({ spacing: { before: 0, after: 40 }, children: [
        new TextRun({ text: "GreenOnion FlexCo", bold: true, size: 18, font: "Arial", color: "404040" })
      ]}),
      new Paragraph({ spacing: { before: 0, after: 40 }, children: [
        new TextRun({ text: "Dr. Ludwig Riegerstr. 15/10", size: 18, font: "Arial", color: "404040" })
      ]}),
      new Paragraph({ spacing: { before: 0, after: 0 }, children: [
        new TextRun({ text: "2340 Mödling", size: 18, font: "Arial", color: "404040" })
      ]}),

      label("Rechtlicher Hinweis:"),
      new Paragraph({
        spacing: { before: 0, after: 0 },
        alignment: AlignmentType.JUSTIFIED,
        children: [new TextRun({
          text: "Die enthaltenen Beiträge, Daten, Grafiken und Bilder sind urheberrechtlich geschützt. " +
                "Übersetzung, Nachdruck und Vervielfältigung nur mit ausdrücklicher Genehmigung des " +
                "Medieninhabers. Zitate und inhaltliche Verwendung nur mit Quellenangabe. Der Medieninhaber " +
                "übernimmt keinerlei Garantie und Haftung für die Richtigkeit, Aktualität und Vollständigkeit " +
                "der bereitgestellten Informationen. Satzfehler und Irrtümer vorbehalten.",
          size: 16, font: "Arial", color: "606060"
        })]
      })
    ]
  });

  // Rechte Spalte — Dunkelgrün Dekor-Fläche
  const rechteZelle = new TableCell({
    width: { size: 5953, type: WidthType.DXA },
    borders: noBorders,
    shading: { fill: "0F4C3A", type: ShadingType.CLEAR },
    margins: { top: 1440, bottom: 1440, left: 720, right: 1134 },
    verticalAlign: VerticalAlign.CENTER,
    children: [
      new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({
          text: "[ DEKOR-GRAFIK EINFÜGEN ]",
          size: 18, color: "2DBFAD", italics: true, font: "Arial"
        })]
      }),
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: 120 },
        children: [new TextRun({
          text: "Geschwungene Linien (Teal/Weiß auf Dunkelgrün)",
          size: 16, color: "557A6B", italics: true, font: "Arial"
        })]
      })
    ]
  });

  return new Table({
    width: { size: 11906, type: WidthType.DXA },
    columnWidths: [5953, 5953],
    borders: noBorders,
    rows: [new TableRow({
      height: { value: 16838, rule: "exact" },
      children: [linkeZelle, rechteZelle]
    })]
  });
}
```

**Section für Impressum (kein Header/Footer, kein Rand):**
```javascript
{
  properties: {
    page: {
      size: { width: 11906, height: 16838 },
      margin: { top: 0, right: 0, bottom: 0, left: 0 }
    }
  },
  children: [buildImpressum(meta), new Paragraph({ children: [new PageBreak()] })]
}
```

---

### Header (ab Seite 3 — Kapitelseiten)

```javascript
new Header({
  children: [new Paragraph({
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "2D6A4F", space: 1 } },
    tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_WIDTH }],
    children: [
      new TextRun({ text: FIRMA_NAME, bold: true, size: 18, color: "2D6A4F", font: "Arial" }),
      new TextRun({ text: "\t" }),
      new TextRun({ text: "Nachhaltigkeitsbericht " + BERICHTSJAHR, size: 18, color: "404040", font: "Arial" })
    ]
  })]
})
```

### Footer

```javascript
new Footer({
  children: [new Paragraph({
    border: { top: { style: BorderStyle.SINGLE, size: 6, color: "2D6A4F", space: 1 } },
    tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_WIDTH }],
    children: [
      new TextRun({ text: "GreenOnion | office@greenonion.at", size: 16, color: "888888", font: "Arial" }),
      new TextRun({ text: "\t" }),
      new TextRun({ text: "Seite ", size: 16, color: "404040", font: "Arial" }),
      new SimpleField("PAGE"),
      new TextRun({ text: " von ", size: 16, color: "404040", font: "Arial" }),
      new SimpleField("NUMPAGES")
    ]
  })]
})
```

### Heading-Styles

```javascript
styles: {
  default: {
    document: { run: { font: "Arial", size: 22, color: "404040" } }
  },
  paragraphStyles: [
    {
      id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { size: 32, bold: true, font: "Arial", color: "2D6A4F" },
      paragraph: {
        spacing: { before: 480, after: 240 },
        border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "2D6A4F", space: 4 } },
        outlineLevel: 0
      }
    },
    {
      id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { size: 28, bold: true, font: "Arial", color: "2D6A4F" },
      paragraph: { spacing: { before: 360, after: 180 }, outlineLevel: 1 }
    },
    {
      id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { size: 24, bold: true, font: "Arial", color: "404040" },
      paragraph: { spacing: { before: 240, after: 120 }, outlineLevel: 2 }
    }
  ]
}
```

### Tabellen

```javascript
function buildTable(headers, rows, columnWidths) {
  const totalWidth = columnWidths.reduce((a, b) => a + b, 0);
  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };

  return new Table({
    width: { size: totalWidth, type: WidthType.DXA },
    columnWidths: columnWidths,
    rows: [
      new TableRow({
        tableHeader: true,
        children: headers.map((h, i) => new TableCell({
          borders,
          width: { size: columnWidths[i], type: WidthType.DXA },
          shading: { fill: "2D6A4F", type: ShadingType.CLEAR },
          margins: { top: 80, bottom: 80, left: 120, right: 120 },
          children: [new Paragraph({
            children: [new TextRun({ text: h, bold: true, color: "FFFFFF", size: 18, font: "Arial" })]
          })]
        }))
      }),
      ...rows.map((row, rowIdx) => new TableRow({
        children: row.map((cell, i) => new TableCell({
          borders,
          width: { size: columnWidths[i], type: WidthType.DXA },
          shading: { fill: rowIdx % 2 === 0 ? "FFFFFF" : "F5F5F5", type: ShadingType.CLEAR },
          margins: { top: 80, bottom: 80, left: 120, right: 120 },
          children: [new Paragraph({
            children: [new TextRun({ text: String(cell ?? "n.v."), size: 18, font: "Arial", color: "404040" })]
          })]
        }))
      }))
    ]
  });
}
```

### Grafik-Platzhalter

```javascript
function grafik_platzhalter(beschreibung) {
  const border = { style: BorderStyle.SINGLE, size: 4, color: "2D6A4F" };
  return [
    new Paragraph({
      spacing: { before: 240, after: 0 },
      border: { top: border, bottom: border, left: border, right: border },
      shading: { fill: "F0FFF4", type: ShadingType.CLEAR },
      alignment: AlignmentType.CENTER,
      children: [
        new TextRun({ text: "📊 " + beschreibung, size: 20, color: "2D6A4F", italics: true, font: "Arial" })
      ]
    }),
    new Paragraph({
      spacing: { before: 0, after: 240 },
      alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: "→ Grafik bitte manuell einfügen", size: 16, color: "AAAAAA", font: "Arial" })]
    })
  ];
}
```

### Platzhalter für fehlende Datenpunkte

```javascript
function datenpunkt_fehlt(feldname) {
  return new TextRun({
    text: "[DATENPUNKT FEHLT: " + feldname + "]",
    color: "CC0000", bold: true, size: 22, font: "Arial", highlight: "yellow"
  });
}
```

### Infobox (TEAL-Akzentlinie — GreenOnion PDF-Design)

```javascript
function infobox(text, typ = "info") {
  // typ: "info" (teal/grün) | "warning" (orange) | "missing" (rot)
  const akzent_farben = { info: "2DBFAD", warning: "FF8C00", missing: "CC0000" };
  const bg_farben     = { info: "D8F3DC", warning: "FFF3CD", missing: "FFE0E0" };

  return new Paragraph({
    spacing: { before: 120, after: 120 },
    indent: { left: 360 },
    border: { left: { style: BorderStyle.SINGLE, size: 12, color: akzent_farben[typ], space: 10 } },
    shading: { fill: bg_farben[typ], type: ShadingType.CLEAR },
    children: [new TextRun({ text, size: 22, font: "Arial", color: "404040" })]
  });
}
```

---

## Phase 5: MD → DOCX Parser

```javascript
function parseMD(mdText) {
  const elements = [];
  const lines = mdText.split('\n');
  let inTable = false;
  let tableLines = [];

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    if (line.startsWith('# ')) {
      elements.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(line.slice(2).trim())] }));
    } else if (line.startsWith('## ')) {
      elements.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(line.slice(3).trim())] }));
    } else if (line.startsWith('### ')) {
      elements.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun(line.slice(4).trim())] }));
    } else if (line.startsWith('[GRAFIK:')) {
      const beschreibung = line.match(/\[GRAFIK: (.+)\]/)?.[1] ?? "Grafik";
      elements.push(...grafik_platzhalter(beschreibung));
    } else if (line.trim() === '---') {
      elements.push(new Paragraph({ children: [new PageBreak()] }));
    } else if (line.startsWith('|')) {
      tableLines.push(line);
      inTable = true;
    } else if (inTable && !line.startsWith('|')) {
      elements.push(parseMarkdownTable(tableLines));
      tableLines = [];
      inTable = false;
      i--;
    } else if (line.startsWith('- ') || line.startsWith('* ')) {
      elements.push(new Paragraph({
        numbering: { reference: "bullets", level: 0 },
        children: parseInline(line.slice(2))
      }));
    } else if (/^\d+\. /.test(line)) {
      elements.push(new Paragraph({
        numbering: { reference: "numbers", level: 0 },
        children: parseInline(line.replace(/^\d+\. /, ''))
      }));
    } else if (line.trim().length > 0) {
      elements.push(new Paragraph({ spacing: { after: 120 }, children: parseInline(line) }));
    } else {
      elements.push(new Paragraph({ spacing: { after: 60 }, children: [] }));
    }
  }

  if (tableLines.length > 0) elements.push(parseMarkdownTable(tableLines));
  return elements;
}

function parseInline(text) {
  const runs = [];
  const dpRegex = /\[DATENPUNKT FEHLT: ([^\]]+)\]/g;
  const boldRegex = /\*\*([^*]+)\*\*/g;
  let lastIndex = 0;
  const allMatches = [];

  let m;
  while ((m = dpRegex.exec(text)) !== null) allMatches.push({ type: 'dp', index: m.index, end: m.index + m[0].length, content: m[1] });
  while ((m = boldRegex.exec(text)) !== null) allMatches.push({ type: 'bold', index: m.index, end: m.index + m[0].length, content: m[1] });
  allMatches.sort((a, b) => a.index - b.index);

  for (const match of allMatches) {
    if (match.index > lastIndex) runs.push(new TextRun({ text: text.slice(lastIndex, match.index), size: 22, font: "Arial", color: "404040" }));
    if (match.type === 'dp') runs.push(datenpunkt_fehlt(match.content));
    else runs.push(new TextRun({ text: match.content, bold: true, size: 22, font: "Arial", color: "404040" }));
    lastIndex = match.end;
  }
  if (lastIndex < text.length) runs.push(new TextRun({ text: text.slice(lastIndex), size: 22, font: "Arial", color: "404040" }));
  return runs.length > 0 ? runs : [new TextRun({ text, size: 22, font: "Arial", color: "404040" })];
}
```

---

## Phase 6: Abschluss und Übergabe

### 6a: Validierung

```bash
python scripts/office/validate.py [FIRMA]_Nachhaltigkeitsbericht_[JAHR].docx
```

Bei Fehlern: Entpacken, XML reparieren, neu packen.
Häufigste Fehler: SimpleField-Syntax, fehlende Relationship-IDs, ungültige Zeichen.

### 6b: Platzhalter-Report ausgeben

```
DOCX GENERIERT — [FIRMA]_Nachhaltigkeitsbericht_[JAHR].docx
══════════════════════════════════════════════════════════
Seiten (geschätzt):          ~XX
Zeichen gesamt:              ~XXXXX
Grafik-Platzhalter:          X  → manuell einfügen
Datenpunkt-Platzhalter:      X  → rot/gelb markiert im Dokument
══════════════════════════════════════════════════════════
MANUELLE NACHBEARBEITUNG ERFORDERLICH:
  🎨 Deckblatt: Geschwungene Grafik in rechte Spalte einfügen
  📋 Impressum: Dekor-Grafik in rechte Spalte einfügen
  📊 Grafiken einfügen:
     [Liste aller GRAFIK-Platzhalter]
  🔴 Datenpunkte ergänzen (rot markiert):
     [Liste aller DATENPUNKT-Platzhalter]
══════════════════════════════════════════════════════════
```

### 6c: Checkpoint finalisieren

```json
"statistik": {
  "bereit_fuer_skill3": true,
  "docx_generiert": true,
  "docx_datei": "[FIRMA]_Nachhaltigkeitsbericht_[JAHR].docx",
  "docx_generiert_am": "[DATUM]"
}
```

---

## Qualitätsprinzipien

- **Kein neuer Inhalt:** Nur bereits verifizierten Text aus MD-Dateien verwenden
- **Platzhalter erhalten:** `[DATENPUNKT FEHLT: X]` rot+gelb markieren, nicht entfernen
- **Grafiken nicht erfinden:** `[GRAFIK: X]` als Platzhalter-Box — nie selbst generieren
- **GreenOnion-Design:** Deckblatt und Impressum im PDF-Style (dunkelgrün + teal)
- **Konsistenz:** Alle Kapitel exakt gleicher Stil, gleiche Schriften, gleiche Farben
- **Validierung:** Dokument muss Word-valide sein bevor Übergabe
- **Keine Überraschungen:** Der User sieht exakt das was in den MD-Dateien steht
