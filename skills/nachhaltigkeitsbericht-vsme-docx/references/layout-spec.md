# Layout-Spezifikation: VSME Nachhaltigkeitsbericht
# Basierend auf dem GreenOnion Musterfirma-Design (PDF 2025)

## Seite

| Parameter | Wert | DXA |
|-----------|------|-----|
| Format | A4 Portrait | – |
| Breite | 21,0 cm | 11.906 |
| Höhe | 29,7 cm | 16.838 |
| Rand oben | 2,0 cm | 1.134 |
| Rand unten | 2,0 cm | 1.134 |
| Rand links | 2,0 cm | 1.134 |
| Rand rechts | 2,0 cm | 1.134 |
| Inhaltsbreite | 17,0 cm | 9.638 |

---

## Farben (GreenOnion Corporate Design — PDF 2025)

| Name | HEX | Verwendung |
|------|-----|-----------|
| DUNKELGRUEN_TIEF | `0F4C3A` | Deckblatt-Hintergrund, Impressum-Deko-Spalte, Kapitel-Header-Blöcke |
| DUNKELGRUEN_MID | `1C5C47` | Gradient-Zwischenton, sekundäre dunkle Flächen |
| DUNKELGRUEN | `2D6A4F` | H1, H2, Tabellen-Header-Hintergrund, Trennlinien |
| TEAL_AKZENT | `2DBFAD` | Infobox-Akzentlinie links, Dekor-Elemente, Impressum-Labels |
| HELLGRUEN | `D8F3DC` | Infobox-Hintergrund, Tabellen-Zebrastreifen-Hell |
| DUNKELGRAU | `404040` | Fließtext, H3, Footer-Text |
| HELLGRAU | `F5F5F5` | Alternierende Tabellenzeilen |
| ROT_PLATZHALTER | `CC0000` | [DATENPUNKT FEHLT] Marker |
| WEISS | `FFFFFF` | Text auf dunklem Hintergrund, Tabellen-Header-Text |
| GRAU_SUBTIL | `888888` | Deckblatt-Untertitel-Hinweise, Captions |
| GRAU_TRENNLINIE | `CCCCCC` | Tabellenbordüren |

---

## Typografie

| Element | Schrift | Größe (pt) | DXA | Stil | Farbe |
|---------|---------|-----------|-----|------|-------|
| Fließtext | Arial | 11 | 22 | Normal | DUNKELGRAU |
| H1 | Arial | 16 | 32 | Bold | DUNKELGRUEN |
| H2 | Arial | 14 | 28 | Bold | DUNKELGRUEN |
| H3 | Arial | 12 | 24 | Bold | DUNKELGRAU |
| Tabellen-Header | Arial | 9 | 18 | Bold | WEISS |
| Tabellen-Inhalt | Arial | 9 | 18 | Normal | DUNKELGRAU |
| Caption/Hinweis | Arial | 9 | 18 | Italics | GRAU_SUBTIL |
| Footer | Arial | 8 | 16 | Normal | DUNKELGRAU |
| Header | Arial | 9 | 18 | Normal | DUNKELGRUEN / DUNKELGRAU |
| Deckblatt-Subfirma | Arial | 9 | 18 | Normal | GRAU_SUBTIL (kleine Zeile über Titel) |
| Deckblatt-Titel | Arial | 28 | 56 | Bold | WEISS |
| Deckblatt-Jahr | Arial | 28 | 56 | Normal | WEISS |
| Impressum-Label | Arial | 7 | 14 | Bold | TEAL_AKZENT (Großbuchstaben, letter-spacing) |
| Impressum-Text | Arial | 9 | 18 | Normal | DUNKELGRAU |
| Impressum-Bold | Arial | 9 | 18 | Bold | DUNKELGRAU |

---

## Abstände

| Element | Vor (DXA) | Nach (DXA) |
|---------|-----------|------------|
| H1 | 480 | 240 |
| H2 | 360 | 180 |
| H3 | 240 | 120 |
| Fließtext | 0 | 120 |
| Tabelle | 240 | 240 |
| Bullet-Liste | 0 | 60 |
| Grafik-Platzhalter | 240 | 240 |
| Leerzeile | 0 | 60 |

---

## Standard-Spaltenbreiten für Tabellen

Alle in DXA. Gesamtinhaltsbreite: 9.638 DXA

| Tabellen-Typ | Spalten | Breiten |
|-------------|---------|---------|
| 2-spaltig 50/50 | 2 | [4819, 4819] |
| 2-spaltig 30/70 | 2 | [2891, 6747] |
| 2-spaltig 45/55 (Deckblatt) | 2 | [5360, 6546] — volle Seitenbreite inkl. Ränder |
| 3-spaltig gleich | 3 | [3213, 3213, 3212] |
| 4-spaltig gleich | 4 | [2410, 2409, 2409, 2410] |
| Ziele-Tabelle (5-sp.) | 5 | [2400, 1800, 1438, 1800, 2200] |
| VSME-Kennzahlen (3-sp.) | 3 | [4000, 4000, 1638] |
| Roadmap (4-sp.) | 4 | [1638, 2800, 3800, 1400] |

---

## Dokument-Struktur

### Section 1: Deckblatt (GreenOnion-Style — PDF-Layout)

**Aufbau:** Rahmenlose 2-Spalten-Tabelle, füllt volle Seitenbreite

```
┌─────────────────┬──────────────────────────┐
│ DUNKELGRUEN_TIEF│  Dekor-Bereich           │
│ Hintergrund     │  (Platzhalter-Linien     │
│                 │   in TEAL_AKZENT)        │
│ [Firma klein]   │                          │
│                 │                          │
│ Nachhaltigkeits-│                          │
│ bericht         │                          │
│ 2025            │                          │
│                 │                          │
└─────────────────┴──────────────────────────┘
```

- Linke Spalte (ca. 45% = 5360 DXA inkl. Rand): DUNKELGRUEN_TIEF Shading
  - Oben: Kleiner Firmenname (GRAU_SUBTIL, 9pt) — "Musterfirma"
  - Mitte/Unten: "Nachhaltigkeitsbericht" Bold Weiß 28pt + Zeilenumbruch + Jahr
  - Unten ganz: GreenOnion-Hinweis subtil (optional)
- Rechte Spalte (ca. 55% = 6546 DXA): Weiß/Dekor
  - Platzhalter: `[DECKBLATT GRAFIK EINFÜGEN]` in TEAL_AKZENT
- Kein Header, kein Footer, kein Rand-Außenabstand in Tabelle

### Section 2: Impressum / Herausgeber-Seite

**Aufbau:** Rahmenlose 2-Spalten-Tabelle

```
┌─────────────────────┬────────────────────┐
│ Weiß / Text         │ DUNKELGRUEN_TIEF   │
│                     │ Dekor-Element      │
│ HERAUSGEBER:        │                    │
│ Firma, Adresse      │                    │
│                     │                    │
│ KONZEPT & DESIGN:   │                    │
│ GreenOnion          │                    │
│                     │                    │
│ RECHTL. HINWEIS:    │                    │
│ Disclaimer-Text     │                    │
└─────────────────────┴────────────────────┘
```

- Linke Spalte (~50%): Weißer Hintergrund
  - "HERAUSGEBER:" — Label in TEAL_AKZENT, 7pt, Großbuchstaben
  - Firmenname Bold, Adresse, E-Mail in DUNKELGRUEN (Link-Farbe)
  - "KONZEPT, DESIGN & UMSETZUNG:" Label
  - "GreenOnion FlexCo, Dr. Ludwig Riegerstr. 15/10, 2340 Mödling"
  - "RECHTLICHER HINWEIS:" Label
  - Disclaimer-Text (9pt, justified, DUNKELGRAU)
- Rechte Spalte (~50%): DUNKELGRUEN_TIEF Shading — Dekor-Platzhalter
- Kein Header, kein Footer

### Section 3: Inhaltsverzeichnis
- Header + Footer aktiv
- TableOfContents aus HeadingLevel.HEADING_1/2
- Seitenumbruch am Ende

### Section 4–N: Kapitel
- Header + Footer aktiv
- Jedes Kapitel beginnt mit Seitenumbruch

---

## Nummerierungs-Config

```javascript
numbering: {
  config: [
    {
      reference: "bullets",
      levels: [{
        level: 0, format: LevelFormat.BULLET, text: "•",
        alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 360, hanging: 180 } } }
      }]
    },
    {
      reference: "bullets-sub",
      levels: [{
        level: 0, format: LevelFormat.BULLET, text: "–",
        alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 180 } } }
      }]
    },
    {
      reference: "numbers",
      levels: [{
        level: 0, format: LevelFormat.DECIMAL, text: "%1.",
        alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 360, hanging: 180 } } }
      }]
    }
  ]
}
```

---

## Zellen-Innenabstand

```javascript
margins: { top: 80, bottom: 80, left: 120, right: 120 }
// Für Deckblatt-Zellen: größere Innenabstände
// Linke Deckblatt-Spalte: { top: 2400, bottom: 2400, left: 600, right: 600 }
```

---

## Tabellen-Shadings

- Header-Zeile: `fill: "2D6A4F" (DUNKELGRUEN), type: ShadingType.CLEAR`
- Gerade Zeilen: `fill: "FFFFFF", type: ShadingType.CLEAR`
- Ungerade Zeilen: `fill: "F5F5F5" (HELLGRAU), type: ShadingType.CLEAR`
- **NIEMALS** `ShadingType.SOLID`

---

## Infobox-Style (TEAL-Akzentlinie — GreenOnion PDF-Design)

```javascript
// Linke Akzentlinie TEAL statt Grün
border: { left: { style: BorderStyle.SINGLE, size: 12, color: "2DBFAD", space: 10 } }
shading: { fill: "D8F3DC", type: ShadingType.CLEAR }
// Text: DUNKELGRAU, 11pt
```

---

## Header (ab Kapitelseiten)

```javascript
// Firmenname links (DUNKELGRUEN bold) | Berichtstitel rechts (DUNKELGRAU)
// Trennlinie unten: DUNKELGRUEN, 6pt
new Header({
  children: [new Paragraph({
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "2D6A4F", space: 1 } },
    tabStops: [{ type: TabStopType.RIGHT, position: 9638 }],
    children: [
      new TextRun({ text: FIRMA_NAME, bold: true, size: 18, color: "2D6A4F", font: "Arial" }),
      new TextRun({ text: "\t" }),
      new TextRun({ text: "Nachhaltigkeitsbericht " + BERICHTSJAHR, size: 18, color: "404040", font: "Arial" })
    ]
  })]
})
```

---

## Footer

```javascript
// "Seite X von Y" rechts, zentriert oder links: "GreenOnion | office@greenonion.at"
// Trennlinie oben: DUNKELGRUEN, 6pt
new Footer({
  children: [new Paragraph({
    border: { top: { style: BorderStyle.SINGLE, size: 6, color: "2D6A4F", space: 1 } },
    tabStops: [{ type: TabStopType.RIGHT, position: 9638 }],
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

---

## Kapitelstruktur im DOCX

| Nr | Titel | MD-Datei | Seitenumbruch vor |
|----|-------|----------|-------------------|
| – | Deckblatt | (generiert) | – |
| – | Impressum | (generiert) | Ja |
| – | Vorwort GF | vorwort.md | Ja |
| – | Management Summary | mgmt_summary.md | Ja |
| 1 | Allgemeine Informationen | kap1_allgemein.md | Ja |
| 2 | Einbindung von Stakeholdern | kap2_stakeholder.md | Ja |
| 3 | Wesentlichkeitsanalyse | kap3_wesentlich.md | Ja |
| 4 | Unser Nachhaltigkeitsmanagement | kap4_management.md | Ja |
| 5 | ESG-Ziele und Maßnahmen | kap5a + kap5b + kap5c | Ja |
| 6 | Ausblick und zukünftige Schritte | kap6_ausblick.md | Ja |
| 7 | Anhang: VSME-Kennzahlen | kap7_anhang.md | Ja |

---

## Kritische docx-js Regeln

1. **Kein `\n`** — separate Paragraph-Elemente
2. **Keine Unicode-Bullets** — `LevelFormat.BULLET` mit numbering config
3. **Dual-Width für Tabellen** — `columnWidths` Array + `width` auf Zellen
4. **`WidthType.DXA`** — nie `WidthType.PERCENTAGE`
5. **`ShadingType.CLEAR`** — nie SOLID
6. **`SimpleField("PAGE")`** für Seitennummer
7. **PageBreak in Paragraph** — nie standalone
8. **`outlineLevel`** bei Headings (0=H1, 1=H2, 2=H3) — Pflicht für TOC
9. **Styles mit exakten IDs**: "Heading1", "Heading2", "Heading3"
10. **Validierung**: `python scripts/office/validate.py` nach Generierung
11. **Deckblatt-/Impressum-Tabellen**: `borders: { top/bottom/left/right/insideH/insideV: { style: BorderStyle.NONE } }` — alle Bordüren entfernen
12. **Shading auf Tabellenzellen für Farbflächen**: `shading: { fill: "0F4C3A", type: ShadingType.CLEAR }` auf der TableCell
