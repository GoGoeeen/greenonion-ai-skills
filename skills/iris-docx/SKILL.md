---
name: iris-docx
description: >
  Erstellt das finale IRIS-Analysedokument als professionelles Word-Dokument (.docx)
  im GreenOnion Corporate Design. Liest alle 7 freigegebenen Kapitel-MD-Dateien und
  die iris_analyse_output.json von iris-analyse, generiert 7 Visualisierungen als
  eingebettete Grafiken (Risikomatrix, Impact-Balken, ESG-Gauges, CO₂-Charts),
  und baut daraus ein vollständiges Berichtsdokument mit Deckblatt, Inhaltsverzeichnis
  und GreenOnion-Branding. Verwende diesen Skill IMMER wenn: das finale Word-Dokument
  erstellt werden soll ("erstelle das DOCX", "generiere den IRIS-Bericht als Word",
  "iris-docx starten", "mach das Word-Dokument fertig"), alle 7 Kapitel von iris-analyse
  freigegeben sind, oder wenn ein bestehendes IRIS-Dokument aktualisiert werden soll.
  Dieser Skill ist Schritt 3 der IRIS-Pipeline:
  iris-datenaufbereitung → iris-analyse → iris-docx.
---

# IRIS-Dokument: Word-Erstellung mit GreenOnion Corporate Design

Dieser Skill nimmt die Kapitel-MD-Dateien und iris_analyse_output.json von iris-analyse
und baut daraus ein druckfertiges Word-Dokument im GreenOnion-Design.

## GreenOnion Corporate Design (für dieses Dokument)

```
Primärfarben:
  Dunkelgrün (Hauptfarbe):  #003530  → Deckblatt, Überschriften H1
  Türkis (Akzentfarbe):     #4DC3BD  → Kapitelüberschriften H2, Tabellenköpfe, Linien
  Weiß:                     #FFFFFF  → Text auf Dunkelgrün
  Dunkelgrau:               #333333  → Fließtext
  Hellgrau:                 #F5F5F5  → Tabellenzeilen (ungerade)

Schrift: Tahoma (Word-Fallback für Gilroy)
  H1: Tahoma Bold, 24pt, #003530
  H2: Tahoma Bold, 18pt, #4DC3BD
  H3: Tahoma Bold, 14pt, #003530
  Body: Tahoma, 11pt, #333333

Seitenformat: A4, Ränder 2,5 cm (1417 DXA) rundum
```

## Ablauf im Überblick

```
Phase 0: Inputs laden & prüfen
  0a: iris_analyse_output.json laden
  0b: Alle 7 Kapitel-MD-Dateien lokalisieren und laden
  0c: Vollständigkeit prüfen → HARD STOP wenn Dateien fehlen

Phase 1: Visualisierungen generieren (Python + matplotlib)
  1a: 7 Charts als PNG-Dateien generieren
  1b: Qualitätsprüfung (Dateigröße > 0, lesbar)

Phase 2: Word-Dokument aufbauen (Node.js + docx-npm)
  2a: Deckblatt
  2b: Inhaltsverzeichnis
  2c: 7 Kapitel mit eingebetteten Charts
  2d: Anhang (Methodik-Erläuterung)

Phase 3: Validierung & Ausgabe
  3a: docx validieren
  3b: Datei in Ausgabeordner speichern
  3c: HARD STOP mit Ergebnis
```

---

## Phase 0: Inputs laden & prüfen

### 0a: iris_analyse_output.json laden

Suche in folgender Reihenfolge:
1. User-Angabe (wenn angegeben)
2. Aktuelles Verzeichnis / Workspace-Ordner
3. Supabase (Projekt `nvaipudveoaeoweglxig`):
```sql
SELECT ia.output_json, ip.berichtsjahr, k.firma
FROM iris_analyse ia
JOIN iris_projekte ip ON ip.id = ia.projekt_id
JOIN kunden k ON k.id = ip.kunden_id
WHERE k.firma ILIKE '%[FIRMA]%'
  AND ip.berichtsjahr = [JAHR]
ORDER BY ia.erstellt_am DESC LIMIT 1;
```

Validiere folgende Pflichtfelder:
- `meta.firma` — Firmenname für Dateiname und Deckblatt
- `scoring.esg_gesamt` — ESG-Gesamtscore
- `co2.gesamt_t_co2e` — CO₂-Wert
- `grafik_marker` — Array mit 7 Einträgen

### 0b: Kapitel-Dateien lokalisieren

Erwartete Dateien (aus `meta.kapitel_dateien` oder Standard-Namensschema):
```
[FIRMA]_iris_K1_Executive_Summary.md
[FIRMA]_iris_K2_Unternehmen.md
[FIRMA]_iris_K3_Risk.md
[FIRMA]_iris_K4_Impact.md
[FIRMA]_iris_K5_ESG.md
[FIRMA]_iris_K6_Naechste_Schritte.md
[FIRMA]_iris_K7_Beratungsbericht.md
```

Suche-Strategie: gleicher Ordner wie iris_analyse_output.json, dann aktuelles Verzeichnis.

### 0c: Vollständigkeit prüfen — HARD STOP

Zeige Status:
```
IRIS-DOCX INPUT-PRÜFUNG
══════════════════════════════════════════
iris_analyse_output.json: ✅ / ❌
K1 Executive Summary:     ✅ / ❌ [Dateiname]
K2 Unternehmen:           ✅ / ❌
K3 Risk:                  ✅ / ❌
K4 Impact:                ✅ / ❌
K5 ESG:                   ✅ / ❌
K6 Nächste Schritte:      ✅ / ❌
K7 Beratungsbericht:      ✅ / ❌
══════════════════════════════════════════
Bereit zum Erstellen? (JA / Nein + fehlende Datei nachliefern)
```

Bei fehlendem Kapitel: warte auf Datei oder Alternative (MD-Inhalt direkt eingefügt).

---

## Phase 1: Visualisierungen generieren

Alle 7 Charts werden als Python/matplotlib-Script generiert und als PNG-Dateien gespeichert.
Verwende die Daten aus `iris_analyse_output.json` — keine Phantasiezahlen.

### Setup

```bash
pip install matplotlib numpy --break-system-packages -q
```

Farbpalette als Konstanten definieren:
```python
DUNKELGRUEN = "#003530"
TUERKES = "#4DC3BD"
WEISS = "#FFFFFF"
DUNKELGRAU = "#333333"
HELLGRAU = "#F5F5F5"
GELB = "#F4C542"      # Warnung / mittlere Priorität
ROT = "#E05C3A"        # Hoch-Risiko
```

### Chart 1: Risikomatrix (scatter_2x2)

Datei: `chart_risikomatrix.png` (800×600px, 100 DPI)

```python
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

fig, ax = plt.subplots(figsize=(8, 6))
fig.patch.set_facecolor(WEISS)
ax.set_facecolor(HELLGRAU)

# Hintergrund-Quadranten
ax.add_patch(patches.Rectangle((0,0), 2.5, 2.5, color="#D4EDDA", alpha=0.5))  # grün
ax.add_patch(patches.Rectangle((2.5,0), 2.5, 2.5, color="#FFF3CD", alpha=0.5))  # gelb
ax.add_patch(patches.Rectangle((0,2.5), 2.5, 2.5, color="#FFF3CD", alpha=0.5))  # gelb
ax.add_patch(patches.Rectangle((2.5,2.5), 2.5, 2.5, color="#F8D7DA", alpha=0.5))  # rot

# Datenpunkte aus risiko_ranking
# Format: {"rang": 1, "bereich": "Talente sichern", "wahrscheinlichkeit": 4, "auswirkung": 4}
for item in risiko_ranking:
    jitter_x = np.random.uniform(-0.1, 0.1)
    jitter_y = np.random.uniform(-0.1, 0.1)
    x = item["wahrscheinlichkeit"] + jitter_x
    y = item["auswirkung"] + jitter_y
    color = ROT if (x * y) > 12 else (GELB if (x * y) > 6 else TUERKES)
    ax.scatter(x, y, s=200, color=color, zorder=5, edgecolors=DUNKELGRUEN, linewidth=1.5)
    ax.annotate(item["bereich"], (x, y), textcoords="offset points", xytext=(8, 4),
                fontsize=8, color=DUNKELGRUEN, fontweight="bold")

ax.set_xlim(0, 5.5)
ax.set_ylim(0, 5.5)
ax.set_xlabel("Eintrittswahrscheinlichkeit →", color=DUNKELGRUEN, fontsize=10)
ax.set_ylabel("Auswirkung →", color=DUNKELGRUEN, fontsize=10)
ax.set_title("Risikomatrix: 7 Erfolgshebel", color=DUNKELGRUEN, fontsize=12, fontweight="bold")
ax.grid(True, alpha=0.3, linestyle="--")
plt.tight_layout()
plt.savefig("chart_risikomatrix.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart 2: Impact-Potenziale (horizontal_bar)

Datei: `chart_impact_balken.png` (800×500px, 100 DPI)

```python
# Daten aus iris_analyse_output.json → impact.massnahmen
# Fallback: 6 Standardkategorien mit den berechneten EUR-Werten

kategorien = ["Mitarbeiterzufriedenheit", "Weiterbildung", "Kundenbindung",
              "Energieeffizienz", "Kreislaufwirtschaft", "Finanzierung"]
werte = [p1, p2, p3, p4, p5, p6]  # EUR/Jahr aus Phase 1

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(kategorien, werte, color=TUERKES, edgecolor=DUNKELGRUEN, linewidth=0.5)

# Größten Balken hervorheben
max_idx = werte.index(max(werte))
bars[max_idx].set_color(DUNKELGRUEN)

# Wert-Labels
for bar, wert in zip(bars, werte):
    ax.text(bar.get_width() + max(werte)*0.01, bar.get_y() + bar.get_height()/2,
            f"{wert:,.0f} EUR", va="center", ha="left", color=DUNKELGRAU, fontsize=9)

ax.set_xlabel("Jährliches Potenzial (EUR)", color=DUNKELGRAU, fontsize=10)
ax.set_title("Impact-Potenziale: Jährliche Wertschöpfung\n(konservative Schätzung)",
             color=DUNKELGRUEN, fontsize=12, fontweight="bold")
ax.set_facecolor(WEISS)
fig.patch.set_facecolor(WEISS)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("chart_impact_balken.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart 3: E-Score Gauge (gauge/donut)

Datei: `chart_e_score.png` (500×400px, 100 DPI)

```python
# Donut-Chart als Gauge
e_score = scoring["e_score"]  # 0-100

fig, ax = plt.subplots(figsize=(5, 4))
# Hintergrund-Ring (grau)
ax.pie([100], radius=1.2, colors=[HELLGRAU], startangle=90, counterclock=False,
       wedgeprops={"width": 0.4})
# Wert-Ring
farbe = TUERKES if e_score >= 60 else (GELB if e_score >= 35 else ROT)
ax.pie([e_score, 100-e_score], radius=1.2, colors=[farbe, "none"], startangle=90,
       counterclock=False, wedgeprops={"width": 0.4})

ax.text(0, 0, f"{e_score:.0f}%", ha="center", va="center",
        fontsize=28, fontweight="bold", color=DUNKELGRUEN)
ax.text(0, -0.3, "E-Score", ha="center", va="center", fontsize=12, color=DUNKELGRAU)
ax.set_title("Environmental Score", color=DUNKELGRUEN, fontsize=12, fontweight="bold", pad=10)
plt.tight_layout()
plt.savefig("chart_e_score.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart 4: S-Score Radar (radar)

Datei: `chart_s_score_radar.png` (500×500px, 100 DPI)

```python
# Radar/Spider Chart
achsen = ["Stabilität", "Lohnfairness", "Parität", "Sicherheit", "Entwicklung"]
# Werte aus scoring.s_score_komponenten (in % von Maximalwert der jeweiligen Komponente)
werte_normiert = [sk1/35*100, sk2/30*100, sk3/20*100, sk4/10*100, sk5/5*100]

N = len(achsen)
angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
werte_plot = werte_normiert + [werte_normiert[0]]  # Schließe Ring
angles += angles[:1]

fig, ax = plt.subplots(figsize=(5, 5), subplot_kw={"projection": "polar"})
ax.set_facecolor(WEISS)
fig.patch.set_facecolor(WEISS)

ax.fill(angles, werte_plot, alpha=0.25, color=TUERKES)
ax.plot(angles, werte_plot, color=TUERKES, linewidth=2)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(achsen, fontsize=9, color=DUNKELGRUEN)
ax.set_ylim(0, 100)
ax.set_yticks([25, 50, 75, 100])
ax.set_yticklabels(["25%", "50%", "75%", "100%"], fontsize=7, color=DUNKELGRAU)
ax.grid(color=DUNKELGRAU, alpha=0.3, linestyle="--")
ax.set_title(f"Social Score: {s_score:.0f}%", color=DUNKELGRUEN, fontsize=12,
             fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig("chart_s_score_radar.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart 5: G-Score Komponentenbalken (bar)

Datei: `chart_g_score.png` (600×400px, 100 DPI)

```python
# Horizontale Balken: Ist-Wert vs. Max-Wert pro Komponente
komponenten = ["Stakeholder-Prozesse\n(max. 40P)", "Struktur & Doku\n(max. 30P)",
               "Compliance\n(max. 20P)", "Transparenz\n(max. 10P)"]
ist_werte = [gk1, gk2, gk3, gk4]
max_werte = [40, 30, 20, 10]
ist_prozent = [i/m*100 for i, m in zip(ist_werte, max_werte)]

fig, ax = plt.subplots(figsize=(6, 4))
y = np.arange(len(komponenten))
ax.barh(y, [100]*4, color=HELLGRAU, edgecolor="none")
colors = [TUERKES if p >= 60 else (GELB if p >= 35 else ROT) for p in ist_prozent]
ax.barh(y, ist_prozent, color=colors, edgecolor=DUNKELGRUEN, linewidth=0.5)
ax.set_yticks(y)
ax.set_yticklabels(komponenten, fontsize=9, color=DUNKELGRAU)
ax.set_xlim(0, 110)
ax.set_xlabel("Erfüllungsgrad (%)", color=DUNKELGRAU, fontsize=9)
for i, (p, iv, mv) in enumerate(zip(ist_prozent, ist_werte, max_werte)):
    ax.text(p + 1, i, f"{iv}/{mv}P ({p:.0f}%)", va="center", fontsize=8, color=DUNKELGRAU)
ax.set_title(f"Governance Score: {g_score:.0f}%", color=DUNKELGRUEN, fontsize=12, fontweight="bold")
ax.set_facecolor(WEISS)
fig.patch.set_facecolor(WEISS)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("chart_g_score.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart 6: CO₂-Verteilung Pie (pie)

Datei: `chart_co2_pie.png` (500×500px, 100 DPI)

```python
# Nur Segmente > 0% anzeigen
labels_all = ["Diesel", "Benzin", "Erdgas", "Strom"]
werte_all = [co2["verteilung"]["diesel_prozent"], co2["verteilung"]["benzin_prozent"],
             co2["verteilung"]["erdgas_prozent"], co2["verteilung"]["strom_prozent"]]
colors_all = [DUNKELGRUEN, "#2d6b5e", TUERKES, "#a8dbd8"]

labels = [l for l, w in zip(labels_all, werte_all) if w > 0]
werte = [w for w in werte_all if w > 0]
colors = [c for c, w in zip(colors_all, werte_all) if w > 0]

fig, ax = plt.subplots(figsize=(5, 5))
wedges, texts, autotexts = ax.pie(werte, labels=labels, colors=colors, autopct="%1.1f%%",
                                   startangle=90, pctdistance=0.8,
                                   wedgeprops={"edgecolor": WEISS, "linewidth": 2})
for t in texts: t.set_color(DUNKELGRUEN); t.set_fontsize(11); t.set_fontweight("bold")
for at in autotexts: at.set_color(WEISS); at.set_fontsize(9)
ax.set_title(f"CO₂-Emissionen nach Quelle\nGesamt: {co2['gesamt_t_co2e']:.1f} t CO₂e",
             color=DUNKELGRUEN, fontsize=12, fontweight="bold")
fig.patch.set_facecolor(WEISS)
plt.tight_layout()
plt.savefig("chart_co2_pie.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart 7: CO₂ nach Scope Stacked Column (stacked_column)

Datei: `chart_co2_scopes.png` (500×400px, 100 DPI)

```python
# Scope-Aufschlüsselung: ein Balken mit Scope 1/2/3 gestapelt
fig, ax = plt.subplots(figsize=(5, 4))
scope1 = co2.get("scope1_t", 0)
scope2 = co2.get("scope2_t", 0)
scope3 = co2.get("scope3_t", 0)

ax.bar(["CO₂-Emissionen"], [scope1], color=DUNKELGRUEN, label=f"Scope 1: {scope1:.1f} t")
ax.bar(["CO₂-Emissionen"], [scope2], bottom=[scope1], color=TUERKES,
       label=f"Scope 2: {scope2:.1f} t")
ax.bar(["CO₂-Emissionen"], [scope3], bottom=[scope1+scope2], color="#a8dbd8",
       label=f"Scope 3: {scope3:.1f} t")

ax.set_ylabel("t CO₂-Äquivalente", color=DUNKELGRAU, fontsize=10)
ax.set_title(f"CO₂-Emissionen nach Scope\n{co2['gesamt_t_co2e']:.1f} t CO₂e gesamt",
             color=DUNKELGRUEN, fontsize=12, fontweight="bold")
ax.legend(loc="upper right", fontsize=9, framealpha=0.9)
ax.set_facecolor(WEISS)
fig.patch.set_facecolor(WEISS)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("chart_co2_scopes.png", dpi=100, bbox_inches="tight", facecolor=WEISS)
plt.close()
```

### Chart-Generierungs-Script (vollständig)

Schreibe alle 7 Charts in einem einzigen Python-Script. Lade alle Werte aus
`iris_analyse_output.json` bevor die Charts gezeichnet werden. Speichere alle
PNG-Dateien in das gleiche Verzeichnis wie die Eingabedateien.

Nach der Generierung prüfen:
```bash
ls -la chart_*.png
```
Alle 7 Dateien müssen vorhanden und > 1KB sein.

---

## Phase 2: Word-Dokument aufbauen

Verwende `docx` npm-Paket (docx-js). Installiere wenn nötig: `npm install -g docx`

### Dokumentstruktur

```
1. Deckblatt (dark green background)
2. Leerseite
3. Inhaltsverzeichnis
4. Kapitel 1: Executive Summary
5. Kapitel 2: Das Unternehmen (2.1 + 2.2 + 2.3)
6. Kapitel 3: Risk (Risikomatrix + Chart)
7. Kapitel 4: Impact Chancen (+ Impact-Balken-Chart)
8. Kapitel 5: Nachhaltigkeitsperformance (ESG-Scores + Charts + CO₂)
9. Kapitel 6: Die nächsten Schritte
10. Kapitel 7: Beratungsbericht
11. Anhang: GreenOnion Methodik
```

### 2a: Setup und Stile

```javascript
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
        ImageRun, Header, Footer, AlignmentType, HeadingLevel, BorderStyle,
        WidthType, ShadingType, VerticalAlign, PageBreak, LevelFormat,
        PageNumber, NumberFormat } = require('docx');
const fs = require('fs');
const path = require('path');

// Farbkonstanten
const DUNKELGRUEN = "003530";
const TUERKES = "4DC3BD";
const DUNKELGRAU = "333333";
const HELLGRAU = "F5F5F5";

// Seitenmaße A4 in DXA (1440 DXA = 1 inch, 1 cm ≈ 567 DXA)
const SEITE_BREITE = 11906;
const SEITE_HOEHE = 16838;
const RAND = 1417;  // 2,5 cm
const INHALT_BREITE = SEITE_BREITE - (RAND * 2);  // 9072 DXA

// Hilfsfunktionen
function para(text, opts = {}) {
  return new Paragraph({
    children: [new TextRun({
      text,
      font: "Tahoma",
      size: opts.size || 22,  // 11pt
      bold: opts.bold || false,
      color: opts.color || DUNKELGRAU,
      italics: opts.italic || false,
    })],
    spacing: { before: opts.spaceBefore || 120, after: opts.spaceAfter || 120 },
    alignment: opts.align || AlignmentType.JUSTIFIED,
  });
}

function h1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    children: [new TextRun({ text, font: "Tahoma", size: 48, bold: true, color: DUNKELGRUEN })],
    spacing: { before: 400, after: 200 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: TUERKES, space: 4 } },
  });
}

function h2(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_2,
    children: [new TextRun({ text, font: "Tahoma", size: 36, bold: true, color: TUERKES })],
    spacing: { before: 300, after: 150 },
  });
}

function h3(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_3,
    children: [new TextRun({ text, font: "Tahoma", size: 28, bold: true, color: DUNKELGRUEN })],
    spacing: { before: 200, after: 100 },
  });
}

function bildEinfuegen(dateiPfad, breite = INHALT_BREITE, hoehe = 4500) {
  const imgData = fs.readFileSync(dateiPfad);
  return new Paragraph({
    children: [new ImageRun({ data: imgData, transformation: { width: breite, height: hoehe } })],
    spacing: { before: 200, after: 200 },
    alignment: AlignmentType.CENTER,
  });
}

function seitenumbruch() {
  return new Paragraph({ children: [new PageBreak()] });
}

function infoBox(text, farbe = TUERKES) {
  // Farbige Info-Box als einzeilige Tabelle
  return new Table({
    width: { size: INHALT_BREITE, type: WidthType.DXA },
    columnWidths: [INHALT_BREITE],
    rows: [new TableRow({ children: [
      new TableCell({
        width: { size: INHALT_BREITE, type: WidthType.DXA },
        shading: { fill: farbe === TUERKES ? "E8F8F7" : "F0F5F4", type: ShadingType.CLEAR },
        borders: {
          left: { style: BorderStyle.SINGLE, size: 12, color: farbe },
          top: { style: BorderStyle.NIL }, bottom: { style: BorderStyle.NIL },
          right: { style: BorderStyle.NIL },
        },
        margins: { top: 80, bottom: 80, left: 180, right: 180 },
        children: [new Paragraph({
          children: [new TextRun({ text, font: "Tahoma", size: 20, color: DUNKELGRUEN })],
        })],
      })
    ]})]
  });
}
```

### 2b: Deckblatt

```javascript
// Dunkelgrünes Deckblatt-Konzept über eine Tabelle (Sektion mit Hintergrundfarbe)
// Da docx-js keine echte Seitenhintergrundfarbe unterstützt, bauen wir eine
// vollseitige dunkle Tabelle als Deckblatt.

function deckblatt(firma, berichtsjahr) {
  // Deckblatt als fullpage Tabelle mit dunklem Hintergrund
  return new Table({
    width: { size: INHALT_BREITE, type: WidthType.DXA },
    columnWidths: [INHALT_BREITE],
    rows: [
      new TableRow({ height: { value: 8000, rule: "exact" }, children: [
        new TableCell({
          width: { size: INHALT_BREITE, type: WidthType.DXA },
          shading: { fill: DUNKELGRUEN, type: ShadingType.CLEAR },
          verticalAlign: VerticalAlign.CENTER,
          margins: { top: 600, bottom: 600, left: 720, right: 720 },
          borders: {
            top: { style: BorderStyle.NIL }, bottom: { style: BorderStyle.NIL },
            left: { style: BorderStyle.NIL }, right: { style: BorderStyle.NIL },
          },
          children: [
            new Paragraph({
              alignment: AlignmentType.LEFT,
              children: [new TextRun({
                text: "IRIS",
                font: "Tahoma", size: 96, bold: true, color: "4DC3BD",
              })],
              spacing: { after: 100 },
            }),
            new Paragraph({
              alignment: AlignmentType.LEFT,
              children: [new TextRun({
                text: "Individual Risk Impact & Sustainability",
                font: "Tahoma", size: 28, color: "FFFFFF",
              })],
              spacing: { after: 600 },
            }),
            new Paragraph({
              alignment: AlignmentType.LEFT,
              children: [new TextRun({
                text: firma,
                font: "Tahoma", size: 52, bold: true, color: "FFFFFF",
              })],
              spacing: { after: 200 },
            }),
            new Paragraph({
              alignment: AlignmentType.LEFT,
              children: [new TextRun({
                text: `Nachhaltigkeits- und Risikoanalyse ${berichtsjahr}`,
                font: "Tahoma", size: 28, color: "4DC3BD",
              })],
              spacing: { after: 600 },
            }),
            new Paragraph({
              alignment: AlignmentType.LEFT,
              children: [new TextRun({
                text: `Erstellt von GreenOnion | ${new Date().toLocaleDateString("de-AT")}`,
                font: "Tahoma", size: 20, color: "9ECFCC",
              })],
            }),
          ],
        })
      ]}),
    ],
  });
}
```

### 2c: Markdown → DOCX-Konvertierung

Die 7 Kapitel-MD-Dateien müssen in docx-Elemente umgewandelt werden.

**MD-Parser-Logik (JavaScript):**

```javascript
function mdZuDocx(mdText) {
  const zeilen = mdText.split('\n');
  const elemente = [];

  for (const zeile of zeilen) {
    const trimmed = zeile.trim();
    if (!trimmed) {
      elemente.push(new Paragraph({ spacing: { before: 60, after: 60 } }));
      continue;
    }

    // Überschriften
    if (trimmed.startsWith('#### ')) {
      elemente.push(new Paragraph({
        children: [new TextRun({ text: trimmed.slice(5), font: "Tahoma",
          size: 24, bold: true, color: DUNKELGRAU })],
        spacing: { before: 180, after: 80 },
      }));
    } else if (trimmed.startsWith('### ')) {
      elemente.push(h3(trimmed.slice(4)));
    } else if (trimmed.startsWith('## ')) {
      elemente.push(h2(trimmed.slice(3)));
    } else if (trimmed.startsWith('# ')) {
      elemente.push(h1(trimmed.slice(2)));
    }
    // Grafik-Marker → wird durch tatsächliches Bild ersetzt
    else if (trimmed.startsWith('[GRAFIK:')) {
      const grafik_id = extrahiereGrafikId(trimmed);
      if (grafik_id && fs.existsSync(`chart_${grafik_id}.png`)) {
        elemente.push(bildEinfuegen(`chart_${grafik_id}.png`));
      }
    }
    // Bullet-Punkte
    else if (trimmed.startsWith('- ')) {
      elemente.push(new Paragraph({
        numbering: { reference: "bullets", level: 0 },
        children: [new TextRun({ text: trimmed.slice(2), font: "Tahoma",
          size: 22, color: DUNKELGRAU })],
      }));
    }
    // Normale Absätze
    else {
      // Inline-Fettdruck: **text** → bold TextRun
      const runs = parseInlineFormatierung(trimmed);
      elemente.push(new Paragraph({
        children: runs,
        spacing: { before: 80, after: 80 },
        alignment: AlignmentType.JUSTIFIED,
      }));
    }
  }
  return elemente;
}

function extrahiereGrafikId(marker) {
  // "[GRAFIK: Risikomatrix ...]" → "risikomatrix"
  const map = {
    "Risikomatrix": "risikomatrix",
    "Impact-Potenziale": "impact_balken",
    "E-Score": "e_score",
    "S-Score": "s_score_radar",
    "G-Score": "g_score",
    "CO₂-Verteilung": "co2_pie",
    "CO₂ nach Scope": "co2_scopes",
  };
  for (const [key, val] of Object.entries(map)) {
    if (marker.includes(key)) return val;
  }
  return null;
}

function parseInlineFormatierung(text) {
  // Verarbeite **bold** und *italic* in normalen Textzeilen
  const runs = [];
  const teile = text.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/);
  for (const teil of teile) {
    if (teil.startsWith('**') && teil.endsWith('**')) {
      runs.push(new TextRun({ text: teil.slice(2,-2), font: "Tahoma",
        size: 22, bold: true, color: DUNKELGRAU }));
    } else if (teil.startsWith('*') && teil.endsWith('*')) {
      runs.push(new TextRun({ text: teil.slice(1,-1), font: "Tahoma",
        size: 22, italics: true, color: DUNKELGRAU }));
    } else if (teil) {
      runs.push(new TextRun({ text: teil, font: "Tahoma",
        size: 22, color: DUNKELGRAU }));
    }
  }
  return runs;
}
```

### 2d: Vollständiges Document-Objekt

```javascript
const doc = new Document({
  numbering: {
    config: [{
      reference: "bullets",
      levels: [{ level: 0, format: LevelFormat.BULLET, text: "•",
        alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 360 } } } }]
    }]
  },
  styles: {
    default: { document: { run: { font: "Tahoma", size: 22 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal",
        run: { size: 48, bold: true, font: "Tahoma", color: DUNKELGRUEN },
        paragraph: { spacing: { before: 400, after: 200 }, outlineLevel: 0 }},
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal",
        run: { size: 36, bold: true, font: "Tahoma", color: TUERKES },
        paragraph: { spacing: { before: 300, after: 150 }, outlineLevel: 1 }},
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal",
        run: { size: 28, bold: true, font: "Tahoma", color: DUNKELGRUEN },
        paragraph: { spacing: { before: 200, after: 100 }, outlineLevel: 2 }},
    ]
  },
  sections: [
    // Sektion 1: Deckblatt (kein Header/Footer)
    {
      properties: {
        page: { size: { width: SEITE_BREITE, height: SEITE_HOEHE },
          margin: { top: RAND, right: RAND, bottom: RAND, left: RAND } }
      },
      children: [
        deckblatt(firma, berichtsjahr),
        seitenumbruch(),
      ]
    },
    // Sektion 2: Hauptdokument mit Header/Footer
    {
      properties: {
        page: { size: { width: SEITE_BREITE, height: SEITE_HOEHE },
          margin: { top: RAND, right: RAND, bottom: RAND + 500, left: RAND } }
      },
      headers: {
        default: new Header({
          children: [new Table({
            width: { size: INHALT_BREITE, type: WidthType.DXA },
            columnWidths: [INHALT_BREITE - 2000, 2000],
            rows: [new TableRow({ children: [
              new TableCell({
                width: { size: INHALT_BREITE - 2000, type: WidthType.DXA },
                borders: { top: { style: BorderStyle.NIL }, bottom: {
                  style: BorderStyle.SINGLE, size: 4, color: TUERKES },
                  left: { style: BorderStyle.NIL }, right: { style: BorderStyle.NIL }},
                children: [new Paragraph({ children: [
                  new TextRun({ text: `IRIS | ${firma} | ${berichtsjahr}`,
                    font: "Tahoma", size: 16, color: DUNKELGRAU })
                ]})]
              }),
              new TableCell({
                width: { size: 2000, type: WidthType.DXA },
                borders: { top: { style: BorderStyle.NIL }, bottom: {
                  style: BorderStyle.SINGLE, size: 4, color: TUERKES },
                  left: { style: BorderStyle.NIL }, right: { style: BorderStyle.NIL }},
                children: [new Paragraph({
                  alignment: AlignmentType.RIGHT,
                  children: [new TextRun({ text: "GreenOnion",
                    font: "Tahoma", size: 16, bold: true, color: TUERKES })]
                })]
              }),
            ]})]
          })]
        })
      },
      footers: {
        default: new Footer({
          children: [new Paragraph({
            alignment: AlignmentType.CENTER,
            children: [
              new TextRun({ text: "Seite ", font: "Tahoma", size: 18, color: DUNKELGRAU }),
              new PageNumber({ format: NumberFormat.DECIMAL }),
              new TextRun({ text: " | Vertraulich | GreenOnion",
                font: "Tahoma", size: 18, color: DUNKELGRAU }),
            ]
          })]
        })
      },
      children: [
        // Kapitel zusammensetzen
        ...kap1_elemente,  // Executive Summary
        seitenumbruch(),
        ...kap2_elemente,  // Das Unternehmen
        seitenumbruch(),
        ...kap3_elemente,  // Risk
        seitenumbruch(),
        ...kap4_elemente,  // Impact Chancen
        seitenumbruch(),
        ...kap5_elemente,  // Nachhaltigkeitsperformance
        seitenumbruch(),
        ...kap6_elemente,  // Nächste Schritte
        seitenumbruch(),
        ...kap7_elemente,  // Beratungsbericht
        seitenumbruch(),
        // Anhang: Methodik
        h1("Anhang: GreenOnion-Methodik"),
        para("Der IRIS-Bericht basiert auf der GreenOnion-Analyse-Methodik, die drei Phasen umfasst."),
        ...anhang_methodik(),
      ]
    }
  ]
});
```

### Anhang: Methodik-Template

```javascript
function anhang_methodik() {
  return [
    h2("Phase 1: Datenaufbereitung"),
    para("Im Rahmen der Datenaufbereitung wurden alle relevanten Unternehmensdaten strukturiert erfasst. Dies umfasst Stammdaten, Finanzkennzahlen, VSME-Basisdaten (B1–B11) sowie den CO₂-Fußabdruck nach GHG Protocol."),
    h2("Phase 2: IRIS-Analyse"),
    para("Die IRIS-Analyse umfasst die Berechnung von ESG-Scores, CO₂-Fußabdruck, Impact-Potenzialen und Risikobewertungen auf Basis branchenspezifischer Benchmarks."),
    h2("Scoring-Methodik"),
    para("Der ESG-Score setzt sich aus drei gleichgewichteten Teilbereichen zusammen: Environmental (E), Social (S) und Governance (G), jeweils auf einer Skala von 0–100%."),
    infoBox("Diese Analyse wurde auf Basis der zum Zeitpunkt der Erstellung vorliegenden Unternehmensdaten erstellt. Die Impact-Potenziale stellen konservative Schätzungen bei moderaten Verbesserungen dar und erheben keinen Anspruch auf Vollständigkeit. GreenOnion FlexCo | office@greenonion.at"),
  ];
}
```

### Dokument speichern

```javascript
const dateiname = `${firma.replace(/\s+/g, "_").replace(/[^a-zA-Z0-9_]/g, "")}_IRIS_${berichtsjahr}.docx`;
const ausgabepfad = path.join(process.cwd(), dateiname);

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync(ausgabepfad, buffer);
  console.log(`Dokument erstellt: ${ausgabepfad}`);
  console.log(`Dateigröße: ${(buffer.length / 1024).toFixed(1)} KB`);
});
```

---

## Phase 3: Validierung & Ausgabe

### 3a: DOCX validieren

```bash
python scripts/office/validate.py [DATEINAME].docx
```

Falls validate.py nicht verfügbar:
```bash
# Prüfe ob Datei valide ZIP-Struktur hat (DOCX = ZIP)
python3 -c "import zipfile; z=zipfile.ZipFile('[DATEI]'); print('OK:', len(z.namelist()), 'Dateien')"
```

### 3b: Datei in Ausgabeordner

Speichere in `/sessions/.../mnt/Claude/` damit der User die Datei direkt öffnen kann.
Erstelle auch einen Ausgabe-Link.

### 3c: HARD STOP — Fertigmeldung

```
IRIS-DOCX ABGESCHLOSSEN — [FIRMA]
══════════════════════════════════════════
✅ 7 Charts generiert (chart_*.png)
✅ Word-Dokument erstellt
✅ Validierung: OK

Dokument: [FIRMA]_IRIS_[JAHR].docx
Dateigröße: ~[X] MB
Seiten: ~[N] Seiten (geschätzt)

Struktur:
  Deckblatt (dunkelgrün)
  7 Kapitel mit eingebetteten Grafiken
  Anhang: Methodik
  Header: IRIS | [Firma] | [Jahr]
  Footer: Seitenummern | Vertraulich | GreenOnion
══════════════════════════════════════════
```

---

## Fehlerbehebung

### "Chart-Datei fehlt"
→ Charts werden pro Aufruf neu generiert. Prüfe matplotlib-Installation.
→ Falls CO₂-Daten = 0: Co₂-Pie-Chart zeigt "Keine Emissionsdaten vorhanden" statt leerem Chart.

### "Kapitel-MD-Datei nicht gefunden"
→ Prüfe Schreibweise: Firmennamen-Sonderzeichen können Dateinamen-Probleme verursachen.
→ Alternative: MD-Inhalt direkt als String übergeben.

### "DOCX öffnet sich nicht"
→ validate.py ausführen. Häufige Ursache: ungültige Bild-Einbettung oder fehlerhafte TableCell-Konfiguration.
→ ImageRun braucht `data` als Buffer (fs.readFileSync), nicht als Base64-String.

### "Charts sehen falsch aus"
→ Prüfe ob alle Werte aus iris_analyse_output.json korrekt geladen wurden.
→ Achte auf 0-Werte bei Scope 2 (Ökostrom) — kein Segment im Pie-Chart, kein Balken im Scope-Chart.

---

## Verbindung zu anderen Skills

- **Input kommt von:** iris-analyse (7 Kapitel-MD-Dateien + iris_analyse_output.json)
- **Output:** [FIRMA]_IRIS_[JAHR].docx — druckfertig, GreenOnion Corporate Design
- **Ergänzend:** nachhaltigkeitsbericht-vsme-docx (separater Skill für VSME-Berichte)
