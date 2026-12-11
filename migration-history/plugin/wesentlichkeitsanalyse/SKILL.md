---
name: wesentlichkeitsanalyse
description: >
  Führt eine vollständige doppelte Wesentlichkeitsanalyse (Double Materiality Analysis) für
  KMU-Kunden nach CSRD/ESRS-Standard durch. Verwende diesen Skill immer dann, wenn der User
  eine Wesentlichkeitsanalyse, Double Materiality, Materialitätsanalyse, ESG-Analyse,
  Nachhaltigkeitsanalyse oder CSRD-Analyse für ein Unternehmen durchführen möchte — auch wenn
  der User nur sagt "mach eine Wesentlichkeit für [Firma]" oder "starte die DMA für [Kunde]"
  oder "wir brauchen eine Materialitätsanalyse". Der Skill produziert zwei Outputs: ein
  professionelles Word-Dokument (Themen + priorisierte Ziele) und ein vollständiges
  Markdown-Quelldokument mit allen Zwischenergebnissen. Dieser Skill ist Bestandteil einer
  größeren Plugin-Suite zur automatisierten Erstellung von Nachhaltigkeitsberichten.
---

# Doppelte Wesentlichkeitsanalyse (Double Materiality Analysis)

Arbeitsmappe und Kundendaten in der freigegebenen lokalen Arbeitsumgebung bereitstellen. Siehe [Excel-Nutzung](references/excel-usage.md).

Du führst eine vollständige Double Materiality Analysis (DMA) für einen KMU-Kunden durch,
die alle CSRD/ESRS-Anforderungen erfüllt und in ein Word-Dokument + Markdown-Quelldokument
mündet.

## Ablauf auf einen Blick

1. **Input sammeln** – Firmendaten, Dokumente, harte Kennzahlen klären (Schritt 0)
2. **17 Analyseschritte** sequentiell durchführen (jeder baut auf dem vorherigen auf)
3. **Kontext-Checkpoint** nach Schritt 7 – sichert Kontinuität für alle weiteren Schritte
4. **Aktiver Konsistenz-Check** vor dem Word-Dokument
5. **Beide Dateien** dem User bereitstellen

Lies vor dem Start:
→ `references/prompts.md` (alle Analyse-Prompts mit Platzhaltern)
→ `references/scoring-criteria.md` (Bewertungsskalen + ESRS-Mapping)

---

## Phase 0: Input sammeln

Frage gezielt nach was fehlt – keine Annahmen treffen.

**Pflichtangaben:**
- `FIRMA`: Name des Unternehmens
- `BRANCHE`: Sektor (so spezifisch wie möglich: nicht "Produktion" sondern "Aufzugbau")
- `DATUM`: Aktuelles Datum (für Zeithorizonte)

**Unternehmens-Anker** – diese Zahlen sind entscheidend für die Realismus-Kalibrierung
aller späteren Ziele und Maßnahmen. Frage explizit danach, wenn nicht in Dokumenten:
- Mitarbeiterzahl (Größenordnung: <20 / 20-100 / 100-500 / >500)
- Jahresumsatz (Größenordnung: <2M / 2-10M / 10-50M / >50M)
- Standorte (Anzahl, Länder)
- Bestehendes ESG/Nachhaltigkeits-Know-how (0 = keines, 3 = strukturiert)
- Bereits vorhandene Kennzahlen (CO₂-Bilanz, Kununu-Score, etc.)

**Unternehmensdokumente (hochladen lassen):**
Primär:
- Status Quo Bericht / Situationsanalyse
- Organigramm oder Unternehmensstruktur
- Bestehende Kennzahlen und Berichte

Sekundär (wenn verfügbar):
- Jahresbericht / Geschäftsbericht
- Nachhaltigkeitsdaten, Kununu-Bewertung, Branchenberichte

**Wenn keine Dokumente vorhanden:** Schritt 1 (Web-Recherche) wird zur Hauptdatenbasis –
explizit dokumentieren dass die Analyse auf externen Quellen basiert.

**Vorab identifizierte Stakeholder:** Falls der Kunde bereits eine Stakeholderanalyse hat,
diese als Input für Schritt 3 nutzen und nur erweitern, nicht von Null starten.

---

## Phase 1: Workspace initialisieren

Erstelle zwei Output-Dateien und halte sie während der gesamten Analyse aktuell:

```
[FIRMA]_Wesentlichkeitsanalyse_Quelldokument.md   ← alle Zwischenoutputs
[FIRMA]_Goals_und_Massnahmen.docx                  ← finales Word-Dokument (am Ende)
```

MD-Kopfzeile:
```markdown
# Wesentlichkeitsanalyse: [FIRMA]
**Datum:** [DATUM] | **Branche:** [BRANCHE] | **Framework:** GreenOnion DMA v2

## Unternehmens-Anker
- Mitarbeiterzahl: [ZAHL]
- Jahresumsatz: [GRÖSSENORDNUNG]
- Standorte: [ANZAHL / LÄNDER]
- ESG-Reifegrad: [0-3]
- Vorhandene Kennzahlen: [LISTE]

---
```

Nach **jedem** Analyseschritt: Ergänze das MD-Dokument mit dem vollständigen Output,
gegliedert mit `## Schritt X: [Titel]`.

---

## Phase 2: Die 17 Analyseschritte

Alle Schritte **sequentiell** – jeder baut auf dem vorherigen auf.
Vollständige Prompt-Texte: `references/prompts.md`

---

### Schritt 0: Unternehmens-Anker dokumentieren
**Ziel:** Realism-Baseline festlegen bevor die Analyse beginnt

Fasse die gesammelten Unternehmens-Eckdaten strukturiert zusammen:
- Firmenprofil: Name, Branche, Standort(e), Gründungsjahr
- Größe: MA-Zahl, Umsatz, Standortanzahl
- Geschäftsmodell: Wertschöpfung, Kernprodukt/-dienstleistung, Zielkunden
- ESG-Status Quo: Vorhandene Daten, Zertifizierungen, bekannte Risiken
- **Realismus-Kalibrierung:** Was ist für ein Unternehmen dieser Größe in dieser
  Branche in 2 Jahren tatsächlich umsetzbar? (1-2 Sätze als Orientierung)

Dieser Anker wird bei Schritt 12 und 14 explizit referenziert.

---

### Schritt 1: Unternehmens- und Branchenrecherche (Web)
**Ziel:** Aktuelles, faktenbasiertes Bild von Firma, Branche, Wettbewerb

- Recherchiere: Angebot, Standort, USP, aktuelle News zu [FIRMA]
- Recherchiere: Branchentrends, regulatorische Entwicklungen (inkl. CSRD/ESRS-Status für
  diese Branche), wichtigste Wettbewerber
- Output: Strukturiertes Profil – (1) Unternehmen, (2) Branche, (3) Wettbewerb

> Nutze WebSearch/WebFetch. Falls kein Zugang: hochgeladene Dokumente + Branchenwissen.
> Fehlende Daten explizit als "nicht verfügbar" kennzeichnen – keine Annahmen als Fakten ausgeben.

---

### Schritt 2: Branchenspezifische Impact & Risk Analyse (IRO)
**Ziel:** IRO-Mapping entlang der vollständigen Wertschöpfungskette

Analysiere upstream (Lieferkette), own operations, downstream:
- Positive und negative Impacts auf Umwelt, Gesellschaft, Wirtschaft
- Physische und transitorische Risiken
- Chancen (Effizienz, Regulatorik, Marktposition)
- Strukturierung nach E / S / G

---

### Schritt 3a: Stakeholder-Identifikation & Affected/Interested-Klassifikation
**Ziel:** Vollständige Stakeholder-Map mit VSME-konformer Affected/Interested-Unterscheidung

Starte mit branchentypischen Stakeholdergruppen für [BRANCHE] als Ausgangsliste.
Für jede Gruppe:
- Klassifikation: **Betroffen** (direkte Auswirkung der Unternehmenstätigkeit auf sie) vs.
  **Interessiert** (haben Stake, sind aber nicht direkt betroffen)
- Erwartungen und Einflüsse (1-2 Sätze)
- Regulatorische Relevanz
- Zugang zu Beschwerdemechanismen
- Bestehende Dialogformate
- Bewertung: Einfluss (1-10) + Interesse (1-10)

Die Betroffen/Interessiert-Unterscheidung ist die VSME-Dokumentationsbasis für die
Wesentlichkeitsentscheidung.

---

### Schritt 3b: Stakeholder-Priorisierungsmatrix & IRO-Abgleich
**Ziel:** Power/Interest-Priorisierung + Validierung der IRO-Themen aus Schritt 2

Zwei Outputs:
1. **Power/Interest-Matrix** mit 4 Quadranten:
   - Eng managen (hoch/hoch), Zufriedenstellen (hoch/niedrig),
     Informieren (niedrig/hoch), Beobachten (niedrig/niedrig)
2. **IRO-Abgleich:** Für jedes in Schritt 2 identifizierte Topic – welche Stakeholder
   sind direkt betroffen? Gibt es Topics ohne betroffene Stakeholder? → Materialitätsbasis
   schwach, Begründung erforderlich.

Ergebnis: validierte Topic-Liste für Schritt 4, mit Stakeholder-Rückendeckung.

---

### Schritt 4: Impact & Risikoanalyse mit Opportunities (Stakeholder-Perspektive)
**Ziel:** Quantitative Bewertung aus Stakeholder-Sicht

Je Topic:
- 3 tatsächliche + 3 potenzielle Auswirkungen (positiv + negativ)
- Quantitative Bewertung: Scale (0-5), Scope (0-5), Irremediability (0-5)
- Zeithorizont, Beeinflussbarkeit, Steuerungsinstrumente, Kosten-Nutzen

Abschluss: Priorisierung mit Verbindung zu bestehenden Managementsystemen,
Handlungsempfehlungen für kritische Themen, Vorschlag für Monitoring-Indikatoren.

---

### Schritt 5: Kategorisierung Impacts & Risiken
**Ziel:** Systematische ESG-Kategorisierung

Für jeden Impact/Risk: Kurzbeschreibung (1 Satz), Schweregrad (niedrig/mittel/hoch),
Steuerbarkeit, E/S/G-Klassifikation.

---

### Schritt 6: Stakeholder-Mapping der Impacts
**Ziel:** Vollständige Zuordnung Impacts → Stakeholder

Für jeden Impact/Risk:
- Kurze Beschreibung
- Relevante Stakeholder
- Verfügbare Daten/KPIs (bestehende und fehlende)
- Bestehende Maßnahmen bei [FIRMA]
- Datenlücken
- Verbindung zur Unternehmensstrategie
- Aktuelle Performance + Verbesserungspotenziale

---

### Schritt 7: Impact/Risk Output-Tabelle
**Ziel:** Strukturierte Zusammenfassung für Reporting

| Impact/Risk | Stakeholder | Daten/KPIs | Bestehende Maßnahmen | Verbesserungspotenziale |

Keine Bullet-Points innerhalb der Tabellenfelder.

---

### ⚡ KONTEXT-CHECKPOINT (Pflichtabschnitt – Output-Schritt)

> ❌ **HARD STOP:** Schritt 8 darf NICHT beginnen, bevor dieser Block als eigenständige
> Überschrift `## KONTEXT-CHECKPOINT (Stand nach Schritt 7)` ins MD-Quelldokument
> geschrieben wurde. Kein impliziter Check, keine mentale Zusammenfassung — der Block
> muss physisch im Dokument stehen.

**Schreibe jetzt wörtlich diesen Abschnitt als nächsten Block ins MD-Quelldokument
(ersetze alle Platzhalter mit echten Werten aus der bisherigen Analyse):**

```markdown
## KONTEXT-CHECKPOINT (Stand nach Schritt 7)

**Firma:** [FIRMA] | **Branche:** [BRANCHE] | **Datum:** [DATUM]
**Größe:** [MA-ZAHL] MA | **Umsatz:** [UMSATZ]

**Identifizierte Themenfelder gesamt:** [N] Topics
**Top-5 nach bisheriger Einschätzung:**
1. [Thema] – [1-Satz-Begründung]
2. [Thema] – [1-Satz-Begründung]
3. [Thema] – [1-Satz-Begründung]
4. [Thema] – [1-Satz-Begründung]
5. [Thema] – [1-Satz-Begründung]

**Wichtigste Stakeholdergruppen:** [Top 3-4, kommagetrennt]
**Kritischste Impacts/Risks:** [Top 3, kommagetrennt]
**Datenlücken & Umgang:** [Was fehlt / wie kompensiert]
**Realismus-Kalibrierung (Wiederholung):** [Was ist für diese Firma in 2 Jahren machbar – direkt aus Schritt 0]
```

Erst wenn dieser Block im Dokument steht: weiter mit Schritt 8.

---

### Schritt 8: Double Materiality Bewertung
**Ziel:** Quantitative DM-Bewertung ALLER identifizierten Themen

Starte mit dem Kontext-Checkpoint von oben als explizite Referenz.
Bewertungsskalen: `references/scoring-criteria.md`

- Impact Score = (Scale + Scope + Irremediability) / 3
- Financial Score = (Likelihood + Magnitude) / 2
- Gesamtbewertung inkl. Zusatzfaktoren (Datenverfügbarkeit, Beeinflussbarkeit,
  Strategische Relevanz, Stakeholder-Druck)

⚠️ Qualität > Geschwindigkeit. Diese Bewertung entscheidet über alle weiteren Prioritäten.
Bei fehlenden Daten: Felder leer lassen, nicht schätzen.

---

### Schritt 9: Double Materiality Matrix + ESRS-Mapping
**Ziel:** Bewertungsmatrix für Präsentation + CSRD-Zuordnung

Für jeden ESG-Bereich (E, S, G) eine Tabelle:
| ESG | ESRS | Thema | Impact Score | Financial Score | Zusatzfaktoren | Gesamtbewertung | Begründung |

**ESRS-Mapping** (Spalte "ESRS") – ordne jedes Thema dem relevantesten Standard zu:

*Environmental:* E1 (Klimawandel) | E2 (Umweltverschmutzung) | E3 (Wasser/Meeresressourcen) |
E4 (Biodiversität) | E5 (Ressourcennutzung/Kreislaufwirtschaft)

*Social:* S1 (Eigene Belegschaft) | S2 (Belegschaft Lieferkette) | S3 (Betroffene Gemeinschaften) |
S4 (Verbraucher/Endnutzer)

*Governance:* G1 (Unternehmensführung, Korruption, Lobbying)

Für KMUs ohne CSRD-Pflicht: ESRS-Mapping trotzdem eintragen – es zeigt dem Kunden
wo Regulierungsdruck mittelfristig entstehen wird.

---

### Schritt 10: Output-Tabelle nach Relevanz
**Ziel:** Priorisierte Themenübersicht für Zielableitung

Tabelle 1: Alle Themen sortiert nach Gesamtbewertung (absteigend)
Tabelle 2: Wesentliche Themen | Begründung (prägnant, 1-2 Sätze, für Kundendokument)

Wesentlichkeitsschwelle: Impact Score ≥ 2,5 **oder** Financial Score ≥ 2,5

---

### Schritt 11: KPIs für wesentliche Themen
**Ziel:** Messbare, branchenspezifische KPIs je Topic

Sortierung: Höchste Materialität zuerst.
Format: `[Thema]: [Kurzbeschreibung]`
`– [KPI-Name]: [Formel/Beschreibung] | Warum relevant für [FIRMA] in [BRANCHE]`

Fokus auf KPIs die mit den vorhandenen Ressourcen von [FIRMA] tatsächlich messbar sind.
Lieber 2 robuste KPIs als 6 schwache.

---

### Schritt 12: SMART Goals ableiten ⚠️ KRITISCHER SCHRITT
**Ziel:** Maximal 3-5 konkrete, umsetzbare Ziele

**Referenziere explizit:** Unternehmens-Anker aus Schritt 0 und Kontext-Checkpoint.
Die Größe und das ESG-Reifegrad der Firma bestimmen, was realistisch ist.

**Harte Grenzen:**
- Max. 5 Ziele gesamt – wenn nur 2 wirklich stark sind, dann nur 2
- Max. 2 Jahre Zeithorizont ab [DATUM]
- Kein Ziel ohne messbaren KPI mit konkreter Zielzahl
- Kein Mehraufwand der neue Vollzeitstellen erfordert

**Negativbeispiele – diese Ziele NIEMALS vorschlagen** (gilt für alle Branchen):
- "Entwicklung einer internen digitalen Nachhaltigkeitsplattform" → viel zu teuer/komplex
- "Steigerung der Mitarbeiterschulungen von 2h auf 20h/Jahr" → unrealistisch ohne Wachstum
- "Erreichung von Klimaneutralität bis 2026" → in 2 Jahren nicht machbar für KMUs
- Ziele die externe Berater oder neue Vollzeitstellen voraussetzen

**Branchenspezifische Realismus-Check:** Würde ein GF in [BRANCHE] mit [MA-Zahl] MA
dieses Ziel in 2 Jahren tatsächlich umsetzen, ohne sein Kerngeschäft zu gefährden?
Wenn nein → streichen oder skalieren.

**"Kein Ziel" ist ein valides Ergebnis:** Wenn ein wesentliches Thema bereits gut
gemanagt wird und keine sinnvollen Verbesserungsziele existieren, explizit dokumentieren
warum und den Fokus auf andere Themen lenken.

Format:
```
[Thema 1]
Jetztstand: [Ist-Zustand mit konkreter Zahl/Referenz]
- Ziel 1: [KPI] von [Ist] auf [Soll] bis [Q/Jahr]
- Ziel 2: [KPI] um [X%/Einheit] steigern bis [Q/Jahr]
Begründung: [Warum genau diese Ziele, Bezug auf DM-Score und Unternehmenssituation]
```

---

### Schritt 13: Goals-Tabelle
**Ziel:** Übersichtliche Visualisierung für den GF

| Thema | Ziele (ohne Zeitangabe) | Bis |

---

### Schritt 14: Maßnahmen entwickeln ⚠️ KRITISCHER SCHRITT
**Ziel:** Konkrete, integrierbare Maßnahmen je Ziel

**Referenziere explizit:** Unternehmens-Anker aus Schritt 0.
Eine Maßnahme muss mit den vorhandenen Ressourcen ([MA-Zahl] MA, [Umsatz]) umsetzbar sein.

**Prinzipien:**
- Großer Hebel > viele kleine Aktionen
- Integrierbar in bestehenden Tagesablauf – keine neuen Stellen
- Alle Maßnahmen mit KPI und Zeitrahmen
- 1 starke Maßnahme ist besser als 3 schwache

**Negativbeispiele – niemals vorschlagen:**
- "Aufbau einer internen ESG-Reporting-Abteilung"
- "Entwicklung einer eigenen CO₂-Tracking-Software"
- "Jährliche externe Nachhaltigkeitsaudits für alle Lieferanten" (bei KMUs unrealistisch)

Alle Maßnahmen quartalsweise einordnen (Referenz: [DATUM]).

---

### Schritt 15: Maßnahmen-Roadmap
**Ziel:** Quartalsbasierte Roadmap für den GF

Format:
```
[JAHR]
Q1-Q2: [Maßnahme A] / [Maßnahme B]
Q3-Q4: [Maßnahme C]
→ Ziele erreicht Ende [JAHR]: [Ziel X] ✓

[Nächstes Jahr...]
```

Sicherstellen: Alle Ziele aus Schritt 12 erscheinen in der Roadmap.

---

### Schritt 16: Maßnahmen-Ziel-Zuordnung
**Ziel:** Direkte Zuordnung Maßnahmen → Ziele für Reporting

Exakt dieselben Maßnahmen wie in Schritt 15 (keine neuen!), nur anders strukturiert:
```
[Ziel 1 mit KPI + Zeithorizont]
  → Maßnahme X (bis Q/Jahr)
  → Maßnahme Y (bis Q/Jahr)
```

---

## Phase 3: Aktiver Konsistenz-Check ⚠️

**Führe diesen Check aktiv durch** – nicht nur als Checkliste durchlesen, sondern
die Verbindungen tatsächlich nachverfolgen.

**Check 1 – Vollständigkeit MD-Dokument:**
Sind alle 18 Schritte (Schritt 0, 1, 2, 3a, 3b, 4–16 + Kontext-Checkpoint) mit vollständigem Output im MD?

**Check 2 – Ziel-Maßnahmen-Abdeckung:**
Für jedes Ziel aus Schritt 12: Gibt es mindestens eine Maßnahme in Schritt 14 und 15?
→ Fehlende Zuordnung: ergänzen oder Ziel streichen

**Check 3 – Roadmap-Vollständigkeit:**
Sind alle Maßnahmen aus Schritt 14 in der Roadmap (Schritt 15) enthalten?
→ Fehlende Maßnahmen: ergänzen

**Check 4 – KPI-Konsistenz:**
Hat jedes Ziel einen KPI? Hat jede Maßnahme einen Erfolgsmesser?
→ Fehlende KPIs: ergänzen

**Check 5 – Realismus-Final-Check:**
Würde ein GF in [BRANCHE] mit [MA-Zahl] MA diese Goals und Maßnahmen
in den gesetzten Zeitrahmen tatsächlich umsetzen können?
→ Wenn nicht: anpassen, nicht einfach stehen lassen

**Check 6 – ESRS-Abdeckung:**
Sind die wesentlichen Themen den korrekten ESRS-Standards zugeordnet?
→ Korrekturen direkt in der Matrix vornehmen

Erst wenn alle 6 Checks bestanden: weiter zu Phase 4.

---

## Phase 4: Word-Dokument erstellen

### Schritt A: JSON-Datei aus Analyseergebnissen erstellen

```json
{
  "firma": "[FIRMA]",
  "datum": "[DATUM z.B. März 2026]",
  "topics": [
    { "thema": "Thema 1", "begruendung": "Prägnante Begründung aus Schritt 10" },
    { "thema": "Thema 2", "begruendung": "..." }
  ],
  "goals": [
    {
      "thema": "Thema 1",
      "ziele": ["Ziel 1 Text (ohne Zeitangabe)", "Ziel 2 Text (ohne Zeitangabe)"],
      "bis": ["Q2/2026", "Q4/2026"]
    }
  ]
}
```

Speichere als `[FIRMA]_data.json`.

### Schritt B: Word-Dokument generieren

```bash
cd scripts
npm install docx 2>/dev/null || true
node create_output_doc.js --input [FIRMA]_data.json --output [FIRMA]_Goals_und_Massnahmen.docx
```

**Dokumentstruktur:**

Titel: "Vom Status Quo zur ESG-Strategie"
Untertitel: [FIRMA] | [DATUM]

Prozessübersicht (Fließtext, 4 Schritte):
1. Stakeholderanalyse → 2. Wesentlichkeitsanalyse → 3. Priorisierung → 4. Zielsetzung
Abschluss: "Die gute Nachricht: All das haben wir für Ihr Unternehmen bereits gemacht!"

Tabelle 1 – Wesentliche Themen mit Begründung (aus Schritt 10)
Tabelle 2 – Priorisierte Themen mit Zielen (aus Schritt 13)

---

## Phase 5: Übergabe

Stelle dem User bereit:
1. **Word-Dokument** (`[FIRMA]_Goals_und_Massnahmen.docx`) – für Kundenpräsentation
2. **MD-Quelldokument** (`[FIRMA]_Wesentlichkeitsanalyse_Quelldokument.md`) – vollständige Analyse

**Kurzes Fazit** (2-3 Sätze): Die 3-5 wesentlichsten Themen, deren Ziele, und was das
für die Wettbewerbsfähigkeit von [FIRMA] konkret bedeutet.

---

## Philosophie (gilt für alle Entscheidungen im gesamten Prozess)

1. **Realismus > Ambition** – Was kann ein GF in dieser Branche mit diesen Ressourcen wirklich?
2. **Qualität > Quantität** – 3 starke Ziele schlagen 8 schwache jedes Mal
3. **Messbarkeit** – Kein Ziel ohne KPI, kein KPI ohne Datenbasis
4. **Rentabilität** – Nachhaltigkeit als Treiber von Profitabilität und Unternehmenswert, nicht als Selbstzweck
5. **Integration** – Alles muss ins Tagesgeschäft passen, kein Overhead, keine neuen Stellen
6. **Transparenz bei Datenlücken** – Fehlende Daten kennzeichnen, nicht mit Schätzungen füllen
