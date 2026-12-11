# Markdown-Tabellen-Parser für DOCX

## Funktion: parseMarkdownTable

```javascript
function parseMarkdownTable(lines) {
  // lines: Array von Markdown-Tabellenzeilen
  // Beispiel:
  // | Spalte 1 | Spalte 2 | Spalte 3 |
  // |----------|----------|----------|
  // | Wert 1   | Wert 2   | Wert 3   |

  // 1. Header-Zeile extrahieren
  const headerLine = lines[0];
  const headers = headerLine
    .split('|')
    .filter(c => c.trim().length > 0)
    .map(c => c.trim());

  // 2. Trennzeile überspringen (index 1)
  // 3. Daten-Zeilen extrahieren (ab index 2)
  const dataRows = lines.slice(2)
    .filter(l => l.startsWith('|'))
    .map(l =>
      l.split('|')
       .filter(c => c.trim().length > 0)
       .map(c => c.trim())
    );

  // 4. Spaltenbreiten berechnen
  const numCols = headers.length;
  const CONTENT_WIDTH = 9638; // DXA
  const colWidth = Math.floor(CONTENT_WIDTH / numCols);
  const columnWidths = Array(numCols).fill(colWidth);
  // Letzte Spalte: Rest ausfüllen damit Summe exakt stimmt
  columnWidths[numCols - 1] = CONTENT_WIDTH - (colWidth * (numCols - 1));

  const border = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
  const borders = { top: border, bottom: border, left: border, right: border };
  const CELL_MARGINS = { top: 80, bottom: 80, left: 120, right: 120 };

  return new Table({
    width: { size: CONTENT_WIDTH, type: WidthType.DXA },
    columnWidths: columnWidths,
    rows: [
      // Header-Zeile
      new TableRow({
        tableHeader: true,
        children: headers.map((h, i) =>
          new TableCell({
            borders,
            width: { size: columnWidths[i], type: WidthType.DXA },
            shading: { fill: "2D6A4F", type: ShadingType.CLEAR },
            margins: CELL_MARGINS,
            children: [new Paragraph({
              children: [new TextRun({
                text: h,
                bold: true,
                color: "FFFFFF",
                size: 18,
                font: "Arial"
              })]
            })]
          })
        )
      }),
      // Daten-Zeilen
      ...dataRows.map((row, rowIdx) =>
        new TableRow({
          children: row.map((cell, i) => {
            // Datenpunkt-Platzhalter erkennen
            const isDp = cell.startsWith('[DATENPUNKT FEHLT:');
            const isNV = cell === 'n.v.' || cell === 'n.z.';

            return new TableCell({
              borders,
              width: { size: columnWidths[i] ?? colWidth, type: WidthType.DXA },
              shading: {
                fill: rowIdx % 2 === 0 ? "FFFFFF" : "F5F5F5",
                type: ShadingType.CLEAR
              },
              margins: CELL_MARGINS,
              children: [new Paragraph({
                children: [new TextRun({
                  text: cell,
                  size: 18,
                  font: "Arial",
                  color: isDp ? "CC0000" : isNV ? "888888" : "404040",
                  bold: isDp,
                  italics: isNV
                })]
              })]
            });
          })
        })
      )
    ]
  });
}
```

---

## Spezial-Tabellen

### Ziele-Tabelle (aus kap5-Kapiteln)

Erkennung: Wenn Header `Ziel | KPI | Ist-Wert | Ziel-Wert | Bis` enthält.

Spaltenbreiten (fest):
```javascript
const ZIELE_WIDTHS = [2400, 1800, 1438, 1800, 2200];
// Ziel | KPI | Ist-Wert | Ziel-Wert | Bis
```

### VSME-Kennzahlen-Tabelle (aus kap7)

Erkennung: Wenn Kapitelname "VSME" und "Kennzahl" enthält.

Spaltenbreiten (fest):
```javascript
const VSME_WIDTHS = [4200, 3800, 1638];
// Name des Disclosures | Wert | Einheit
```

Fehlende Werte (`null`, `n.v.`): Italics, Farbe GRAU

### Roadmap-Tabelle (aus kap6)

Erkennung: Wenn Header `Zeitraum | Thema | Maßnahme` enthält.

Spaltenbreiten (fest):
```javascript
const ROADMAP_WIDTHS = [1500, 2300, 4238, 1600];
// Zeitraum | Thema | Maßnahme | Verantwortl.
```

---

## Edge Cases

### Leere Zellen
```javascript
// null oder leerer String → "n.v." in grauer Schrift
const cellText = cell?.trim() || "n.v.";
```

### Sehr lange Tabellen (>15 Zeilen)
```javascript
// Tabelle über Seiten hinweg — docx-js handelt das automatisch
// Sicherstellen: tableHeader: true auf Header-Zeile gesetzt
```

### Zellen mit Zeilenumbrüchen
Markdown: `Zeile 1<br>Zeile 2` → Zwei TextRuns mit separatem Paragraph nicht möglich in einer Zelle.
Lösung: Entweder nur erste Zeile nehmen, oder `<br>` durch " / " ersetzen.

```javascript
const cellText = cell.replace(/<br\s*\/?>/g, ' / ');
```
