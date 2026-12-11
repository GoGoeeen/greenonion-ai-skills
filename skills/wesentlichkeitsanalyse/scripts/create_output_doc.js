/**
 * GreenOnion – Double Materiality Analysis Output Document Generator
 * Erstellt das Word-Dokument aus den Analyseergebnissen.
 *
 * Usage:
 *   node create_output_doc.js --input data.json --output "[FIRMA]_Goals_und_Massnahmen.docx"
 *
 * Input JSON Format (data.json):
 * {
 *   "firma": "Muster GmbH",
 *   "datum": "März 2026",
 *   "topics": [
 *     { "thema": "Kampagnenqualität", "begruendung": "Kerngeschäft, direkte Auswirkung..." }
 *   ],
 *   "goals": [
 *     { "thema": "Kampagnenqualität", "ziele": ["Ziel 1 text", "Ziel 2 text"], "bis": ["Q2/2026", "Q4/2026"] }
 *   ]
 * }
 */

const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  AlignmentType, HeadingLevel, BorderStyle, WidthType, ShadingType,
  VerticalAlign, PageBreak
} = require('docx');
const fs = require('fs');
const path = require('path');

// --- Parse arguments ---
const args = process.argv.slice(2);
const inputIdx = args.indexOf('--input');
const outputIdx = args.indexOf('--output');

if (inputIdx === -1 || outputIdx === -1) {
  console.error('Usage: node create_output_doc.js --input data.json --output output.docx');
  process.exit(1);
}

const inputFile = args[inputIdx + 1];
const outputFile = args[outputIdx + 1];
const data = JSON.parse(fs.readFileSync(inputFile, 'utf8'));

// --- Colors (GreenOnion CI) ---
const GREEN_DARK = '1A4731';   // Dunkelgrün für Header
const GREEN_LIGHT = 'E8F5E9'; // Hellgrün für Tabellen-Header
const GRAY_LIGHT = 'F5F5F5';  // Hellgrau für alternierende Zeilen
const WHITE = 'FFFFFF';
const TEXT_DARK = '1A1A1A';

// --- Helper: Create table cell ---
function cell(text, opts = {}) {
  const {
    bold = false,
    bg = WHITE,
    shade = false,
    width = null,
    align = AlignmentType.LEFT,
    color = TEXT_DARK,
    fontSize = 20,  // 10pt in half-points
  } = opts;

  const cellChildren = [];

  // Split by newline for bullet-point style goals
  const lines = text.split('\n').filter(l => l.trim() !== '');
  lines.forEach((line, i) => {
    cellChildren.push(
      new Paragraph({
        alignment: align,
        spacing: { before: i === 0 ? 60 : 0, after: i === lines.length - 1 ? 60 : 0 },
        children: [
          new TextRun({
            text: line.trim(),
            bold,
            color,
            size: fontSize,
            font: 'Arial',
          }),
        ],
      })
    );
  });

  const cellOptions = {
    children: cellChildren,
    verticalAlign: VerticalAlign.CENTER,
    margins: { top: 80, bottom: 80, left: 120, right: 120 },
  };

  if (shade || bg !== WHITE) {
    cellOptions.shading = {
      type: ShadingType.SOLID,
      color: bg,
      fill: bg,
    };
  }

  if (width !== null) {
    cellOptions.width = { size: width, type: WidthType.DXA };
  }

  return new TableCell(cellOptions);
}

// --- Helper: Table border style ---
const thinBorder = {
  top: { style: BorderStyle.SINGLE, size: 1, color: 'CCCCCC' },
  bottom: { style: BorderStyle.SINGLE, size: 1, color: 'CCCCCC' },
  left: { style: BorderStyle.SINGLE, size: 1, color: 'CCCCCC' },
  right: { style: BorderStyle.SINGLE, size: 1, color: 'CCCCCC' },
};

// --- Table 1: Wesentliche Themen mit Begründung ---
function buildTopicsTable(topics) {
  const headerRow = new TableRow({
    tableHeader: true,
    children: [
      cell('Thema', { bold: true, bg: GREEN_DARK, color: 'FFFFFF', fontSize: 20, width: 2800 }),
      cell('Begründung', { bold: true, bg: GREEN_DARK, color: 'FFFFFF', fontSize: 20 }),
    ],
  });

  const dataRows = topics.map((t, i) =>
    new TableRow({
      children: [
        cell(t.thema, { bold: true, bg: i % 2 === 0 ? WHITE : GRAY_LIGHT, fontSize: 19, width: 2800 }),
        cell(t.begruendung, { bg: i % 2 === 0 ? WHITE : GRAY_LIGHT, fontSize: 18 }),
      ],
    })
  );

  return new Table({
    width: { size: 9000, type: WidthType.DXA },
    rows: [headerRow, ...dataRows],
    borders: thinBorder,
  });
}

// --- Table 2: Priorisierte Themen mit Zielen ---
function buildGoalsTable(goals) {
  const headerRow = new TableRow({
    tableHeader: true,
    children: [
      cell('Thema', { bold: true, bg: GREEN_DARK, color: 'FFFFFF', fontSize: 20, width: 2400 }),
      cell('Ziel', { bold: true, bg: GREEN_DARK, color: 'FFFFFF', fontSize: 20 }),
      cell('Bis', { bold: true, bg: GREEN_DARK, color: 'FFFFFF', fontSize: 20, width: 1000 }),
    ],
  });

  const dataRows = [];
  goals.forEach((g, i) => {
    const bgColor = i % 2 === 0 ? WHITE : GRAY_LIGHT;
    // Each goal gets its own row with the theme merged (first goal row only has theme)
    g.ziele.forEach((ziel, j) => {
      dataRows.push(
        new TableRow({
          children: [
            // Only show theme in first row of this topic
            cell(j === 0 ? g.thema : '', { bold: j === 0, bg: bgColor, fontSize: 19, width: 2400 }),
            cell('• ' + ziel, { bg: bgColor, fontSize: 18 }),
            cell(g.bis[j] || '', { bg: bgColor, fontSize: 18, width: 1000, align: AlignmentType.CENTER }),
          ],
        })
      );
    });
  });

  return new Table({
    width: { size: 9000, type: WidthType.DXA },
    rows: [headerRow, ...dataRows],
    borders: thinBorder,
  });
}

// --- Build Document ---
const doc = new Document({
  styles: {
    default: {
      document: { run: { font: 'Arial', size: 22 } },
    },
    paragraphStyles: [
      {
        id: 'Heading1',
        name: 'Heading 1',
        basedOn: 'Normal',
        next: 'Normal',
        quickFormat: true,
        run: { size: 40, bold: true, font: 'Arial', color: GREEN_DARK },
        paragraph: { spacing: { before: 360, after: 240 }, outlineLevel: 0 },
      },
      {
        id: 'Heading2',
        name: 'Heading 2',
        basedOn: 'Normal',
        next: 'Normal',
        quickFormat: true,
        run: { size: 28, bold: true, font: 'Arial', color: GREEN_DARK },
        paragraph: { spacing: { before: 300, after: 180 }, outlineLevel: 1 },
      },
    ],
  },
  sections: [
    {
      properties: {
        page: {
          size: { width: 11906, height: 16838 }, // A4
          margin: { top: 1134, right: 1134, bottom: 1134, left: 1134 }, // ~2cm margins
        },
      },
      children: [
        // ─── TITEL ───
        new Paragraph({
          heading: HeadingLevel.HEADING_1,
          children: [
            new TextRun({ text: 'Vom Status Quo zur ESG-Strategie', bold: true, size: 44, font: 'Arial', color: GREEN_DARK }),
          ],
        }),

        new Paragraph({
          spacing: { after: 200 },
          children: [
            new TextRun({
              text: `${data.firma} | ${data.datum}`,
              size: 22, font: 'Arial', color: '666666', italics: true,
            }),
          ],
        }),

        // ─── PROZESSSCHRITTE ───
        new Paragraph({
          heading: HeadingLevel.HEADING_2,
          children: [new TextRun({ text: 'Unser Vorgehen', size: 28, bold: true, font: 'Arial', color: GREEN_DARK })],
        }),

        new Paragraph({
          spacing: { before: 80, after: 80 },
          children: [new TextRun({ text: '1. Stakeholderanalyse – Identifikation aller relevanten Gruppen mit Bewertung von Einfluss und Interesse.', size: 20, font: 'Arial' })],
        }),
        new Paragraph({
          spacing: { before: 80, after: 80 },
          children: [new TextRun({ text: '2. Wesentlichkeitsanalyse – Bewertung der wichtigsten Auswirkungen, Risiken und Chancen aus zwei Perspektiven: Impact Materiality (Inside-Out) und Financial Materiality (Outside-In).', size: 20, font: 'Arial' })],
        }),
        new Paragraph({
          spacing: { before: 80, after: 80 },
          children: [new TextRun({ text: '3. Priorisierung – Die wesentlichen Themen werden nach Double-Materiality-Score bewertet und priorisiert.', size: 20, font: 'Arial' })],
        }),
        new Paragraph({
          spacing: { before: 80, after: 240 },
          children: [new TextRun({ text: '4. Zielsetzung – Konkrete, messbare SMART-Ziele werden für die priorisierten Themen abgeleitet.', size: 20, font: 'Arial' })],
        }),

        new Paragraph({
          spacing: { before: 120, after: 400 },
          children: [
            new TextRun({
              text: 'Die gute Nachricht: All das haben wir für Ihr Unternehmen bereits gemacht!',
              bold: true, size: 22, font: 'Arial', color: GREEN_DARK,
            }),
          ],
        }),

        // ─── TABELLE 1 ───
        new Paragraph({
          heading: HeadingLevel.HEADING_2,
          children: [new TextRun({ text: 'Wesentliche Themen mit Begründung', size: 28, bold: true, font: 'Arial', color: GREEN_DARK })],
        }),

        buildTopicsTable(data.topics),

        new Paragraph({ children: [new TextRun({ text: '' })], spacing: { after: 400 } }),

        // ─── TABELLE 2 ───
        new Paragraph({
          heading: HeadingLevel.HEADING_2,
          children: [new TextRun({ text: 'Priorisierte Themen mit Zielen', size: 28, bold: true, font: 'Arial', color: GREEN_DARK })],
        }),

        buildGoalsTable(data.goals),

        new Paragraph({ children: [new TextRun({ text: '' })], spacing: { after: 200 } }),

        new Paragraph({
          spacing: { before: 200 },
          children: [
            new TextRun({
              text: 'Erstellt mit dem GreenOnion Double Materiality Framework | © GreenOnion FlexCo',
              size: 16, font: 'Arial', color: '999999', italics: true,
            }),
          ],
        }),
      ],
    },
  ],
});

// --- Write output ---
Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync(outputFile, buffer);
  console.log(`✅ Dokument erstellt: ${outputFile}`);
}).catch(err => {
  console.error('❌ Fehler beim Erstellen:', err);
  process.exit(1);
});
