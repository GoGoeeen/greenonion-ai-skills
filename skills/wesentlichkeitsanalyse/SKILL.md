---
name: wesentlichkeitsanalyse
description: >
  Führt eine vollständige doppelte Wesentlichkeitsanalyse (double materiality analysis) für
  KMU-Kunden im GreenOnion-Stil durch und verbessert bestehende Analysen qualitativ. Verwende
  diesen Skill immer dann, wenn der User eine Wesentlichkeitsanalyse, Double Materiality,
  Materialitätsanalyse, ESG-Analyse, Nachhaltigkeitsanalyse oder CSRD-/VSME-nahe Analyse für
  ein Unternehmen erstellen, prüfen oder verbessern möchte. Der Skill hält den bestehenden
  17-Schritte-Prozess inklusive Kontext-Checkpoint, Konsistenz-Check und Word-Output bei,
  ergänzt ihn aber um verpflichtende Red-Flag-Prüfungen, saubere Evidenzschichten,
  nachvollziehbare Score-Herleitung und härtere Plausibilitätsprüfungen.
---

# Doppelte Wesentlichkeitsanalyse (Double Materiality Analysis)

[Hinweise zur früheren Plugin-Fassung](references/plugin-hinweise.md)

Arbeitsmappe und Kundendaten in der freigegebenen lokalen Arbeitsumgebung bereitstellen. Siehe [Excel-Nutzung](references/excel-usage.md).

Du führst eine vollständige DMA für einen KMU-Kunden durch. Der Standardprozess bleibt
bestehen: Input sammeln, 17 Analyseschritte sequentiell durchführen, Kontext-Checkpoint
nach Schritt 7, aktiver Konsistenz-Check, Word-Dokument + Markdown-Quelldokument.

## Lies vor dem Start
- `references/prompts.md`
- `references/scoring-criteria.md`
- `references/red-flag-review.md`
- `references/excel-usage.md`

Nutze bei Bedarf zusätzlich das Asset:
- `assets/1. Wesentlichkeitsanalyse GO improved.xlsx`

## Grundlogik des Skills
Es gibt keinen separaten Nachfolge-Skill. Dieser Skill deckt drei Situationen ab:

1. **Neue Analyse erstellen**
   - Der normale 17-Schritte-Prozess startet bei Schritt 0.
2. **Bestehende Analyse prüfen**
   - Vor Schritt 0 ein Red-Flag-Review auf Basis von `references/red-flag-review.md`
     durchführen.
3. **Bestehende Analyse verbessern**
   - Zuerst Red-Flag-Review, dann den normalen 17-Schritte-Prozess verwenden, um die
     Analyse sauber neu aufzubauen oder gezielt zu schärfen.

Wenn der User eine bestehende DWA hochlädt oder einfügt und eine Verbesserung möchte,
immer zuerst das Red-Flag-Review durchführen. Das Review ersetzt den 17-Schritte-Prozess
nicht, sondern härtet ihn.

---

## Nicht verhandelbare Qualitätsprinzipien

1. **Realismus vor Ambition**
2. **Qualität vor Quantität**
3. **Messbarkeit vor Wunschdenken**
4. **Herleitbarkeit vor schönen Formulierungen**
5. **Konsistenz über alle Tabellen hinweg**
6. **Datenlücken offen benennen**
7. **Regulatorische Aussagen vorsichtig und zeitbezogen formulieren**

## Evidenzschichten verpflichtend trennen
Wo immer Bewertungen, Schlussfolgerungen oder Priorisierungen vorgenommen werden,
unterscheide sauber zwischen:
- harte Daten
- Interview-/Managementaussagen
- plausible Annahmen
- externe Branchenableitung
- offene Datenlücken

Annahmen nie als harte Fakten formulieren.

## Traceability-Minimum für Top-Themen
Für jedes Top-Thema ab Schritt 8 mindestens knapp dokumentieren:
- Evidenzbasis
- betroffene Stakeholder
- Haupt-Impact-Pfad
- Haupt-Finanzpfad
- Score-Rationale
- wichtigste Unsicherheit
- KPI-Vorschlag
- naheliegende Managementaktion

---

## Ablauf auf einen Blick

1. **Input sammeln** – Firmendaten, Dokumente, harte Kennzahlen klären (Schritt 0)
2. **Optionales Red-Flag-Review** – wenn eine bestehende Analyse vorliegt
3. **17 Analyseschritte** sequentiell durchführen (jeder baut auf dem vorherigen auf)
4. **Kontext-Checkpoint** nach Schritt 7 – sichert Kontinuität für alle weiteren Schritte
5. **Aktiver Konsistenz- und Plausibilitäts-Check** vor dem Word-Dokument
6. **Beide Dateien** dem User bereitstellen

---

## Phase 0: Input sammeln

Frage gezielt nach was fehlt. Keine Annahmen treffen, wenn Daten beschaffbar sind.

### Pflichtangaben
- `FIRMA`: Name des Unternehmens
- `BRANCHE`: Sektor, so spezifisch wie möglich
- `DATUM`: aktuelles Datum

### Unternehmens-Anker
Diese Zahlen steuern später die Realismus-Kalibrierung:
- Mitarbeiterzahl
- Jahresumsatz
- Standorte
- bestehendes ESG-/Nachhaltigkeits-Know-how (0-3)
- bereits vorhandene Kennzahlen

### Unternehmensdokumente
Primär:
- Status-quo-Bericht / Situationsanalyse
- Organigramm oder Unternehmensstruktur
- bestehende Kennzahlen und Berichte

Sekundär:
- Jahresbericht / Geschäftsbericht
- Nachhaltigkeitsdaten, Kununu-Bewertung, Branchenberichte

Wenn keine internen Dokumente vorhanden sind, dokumentiere explizit, dass sich die Analyse
stärker auf externe Recherche und Branchenlogik stützt.

### Wenn eine bestehende DWA vorliegt
Führe **vor Schritt 0** ein Red-Flag-Review durch und nimm die wesentlichen Findings als
Verbesserungsauftrag in den laufenden Prozess auf. Liefere mindestens:
- 3 Stärken
- 3 Schwächen
- 3 konkrete Verbesserungen
- Severity Labels nach `references/red-flag-review.md`

---

## Phase 1: Workspace initialisieren

Erstelle zwei Output-Dateien und halte sie während der gesamten Analyse aktuell:

```text
[FIRMA]_Wesentlichkeitsanalyse_Quelldokument.md
[FIRMA]_Goals_und_Massnahmen.docx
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

Nach **jedem** Analyseschritt den vollständigen Output mit `## Schritt X: [Titel]` ergänzen.

---

## Phase 2: Die 17 Analyseschritte

Alle Schritte sequentiell. Jeder baut auf dem vorherigen auf.
Vollständige Prompt-Texte: `references/prompts.md`

### Schritt 0: Unternehmens-Anker dokumentieren
**Ziel:** Realismus-Baseline festlegen

Zusammenfassen:
- Firmenprofil
- Größe
- Geschäftsmodell
- ESG-Status quo
- **Realismus-Kalibrierung**: Was ist für dieses Unternehmen in 2 Jahren realistisch?

### Schritt 1: Unternehmens- und Branchenrecherche
**Ziel:** Aktuelles, faktenbasiertes Bild

- Angebot, Standort, USP, aktuelle Themen
- Branchentrends, regulatorische Entwicklungen, wichtigste Wettbewerber
- Fehlende Daten explizit als nicht verfügbar kennzeichnen
- Regulatorische Aussagen nur vorsichtig und zeitbezogen formulieren

### Schritt 2: Branchenspezifische Impact & Risk Analyse (IRO)
**Ziel:** IRO-Mapping entlang der Wertschöpfungskette

Analysiere upstream, own operations, downstream:
- positive und negative Impacts
- physische und transitorische Risiken
- Chancen
- Strukturierung nach E / S / G

### Schritt 3a: Stakeholder-Identifikation & Affected/Interested-Klassifikation
**Ziel:** Vollständige Stakeholder-Map

Für jede Gruppe:
- betroffen vs. interessiert
- Erwartungen und Einflüsse
- regulatorische Relevanz
- Beschwerdemechanismen
- Dialogformate
- Einfluss und Interesse (1-10)

### Schritt 3b: Stakeholder-Priorisierungsmatrix & IRO-Abgleich
**Ziel:** Power/Interest-Priorisierung + Validierung der IRO-Themen

Zwei Outputs:
1. Power/Interest-Matrix
2. IRO-Abgleich je Topic mit Stakeholder-Rückendeckung

### Schritt 4: Impact- und Risikoanalyse mit Opportunities
**Ziel:** Quantitative Bewertung aus Stakeholder-Sicht

Je Topic:
- 3 tatsächliche und 3 potenzielle Auswirkungen
- Scale, Scope, Irremediability
- Zeithorizont, Beeinflussbarkeit, Steuerungsinstrumente, Kosten-Nutzen

### Schritt 5: Kategorisierung Impacts & Risiken
**Ziel:** Systematische ESG-Kategorisierung

Für jeden Impact/Risk:
- Kurzbeschreibung
- Schweregrad
- Steuerbarkeit
- Datenverfügbarkeit

### Schritt 6: Stakeholder-Mapping der Impacts
**Ziel:** Vollständige Zuordnung Impact → Stakeholder

Für jeden Impact/Risk:
- Stakeholder
- verfügbare KPIs
- bestehende Maßnahmen
- Datenlücken
- Strategiebezug
- Performance
- Verbesserungspotenziale

### Schritt 7: Impact/Risk Output-Tabelle
**Ziel:** Strukturierte Zusammenfassung für Reporting

| Impact/Risk | Stakeholder | Daten/KPIs | Bestehende Maßnahmen | Verbesserungspotenziale |

Keine Bullet-Points in Tabellenfeldern.

### KONTEXT-CHECKPOINT nach Schritt 7
**Pflichtblock im MD-Dokument.**

Schreibe den Block `## KONTEXT-CHECKPOINT (Stand nach Schritt 7)` physisch in das
Quelldokument, bevor Schritt 8 beginnt. Der Block muss enthalten:
- Firma, Branche, Datum
- Größe und Umsatz
- Realismus-Kalibrierung aus Schritt 0
- Anzahl identifizierter Themenfelder
- Top-5 mit 1-Satz-Begründungen
- wichtigste Stakeholder
- kritischste Impacts/Risks
- Datenlücken und Umgang damit

### Schritt 8: Double Materiality Bewertung
**Ziel:** Quantitative DM-Bewertung aller identifizierten Themen

Bewertungsskalen aus `references/scoring-criteria.md` verwenden.

Zusätzlich verpflichtend:
- Für jedes Top-Thema die Score-Rationale knapp dokumentieren
- Felder bei fehlenden Daten leer lassen, nicht schönrechnen
- Emissionswerte methodisch markieren, insbesondere market-based vs. location-based, wenn relevant
- Bei sehr auffälligen Zahlen sofort einen Plausibilitätsvermerk setzen

### Schritt 9: Double Materiality Matrix + ESRS-Mapping
**Ziel:** Bewertungsmatrix und Standard-Zuordnung

Für jeden ESG-Bereich eine Tabelle mit:
| ESG | ESRS | Thema | Impact Score | Financial Score | Zusatzfaktoren | Gesamtbewertung | Begründung |

ESRS-Mapping immer ergänzen, auch bei VSME-/KMU-Fällen.

### Schritt 10: Output-Tabelle nach Relevanz
**Ziel:** Priorisierte Themenübersicht für Zielableitung

- Tabelle 1: Alle Themen nach Gesamtbewertung
- Tabelle 2: Wesentliche Themen mit prägnanter Begründung

Wenn Rankings angepasst wurden, müssen alle Folgeabschnitte synchronisiert werden.

### Schritt 11: KPIs für wesentliche Themen
**Ziel:** Messbare, branchenspezifische KPIs je Top-Thema

Nutze nur KPIs, die für das Unternehmen realistisch messbar sind.
Zusätzlich Definitionen sauber halten:
- Denominator klar nennen
- Berichtszeitraum klar nennen
- Ausgangswert und Einheit klar nennen

### Schritt 12: SMART Goals ableiten
**Ziel:** Maximal 3-5 konkrete, umsetzbare Ziele

**Explizit referenzieren:** Unternehmens-Anker und Kontext-Checkpoint.

Harte Grenzen:
- max. 5 Ziele
- max. 2 Jahre Zeithorizont ab `DATUM`
- kein Ziel ohne KPI und Zielzahl
- kein impliziter Aufbau neuer Vollzeitstellen

"Kein Ziel" ist zulässig, wenn ein Thema bereits ausreichend gut gemanagt ist.

### Schritt 13: Goals-Tabelle
**Ziel:** Übersichtliche Visualisierung

| Thema | Ziele | Bis |

### Schritt 14: Maßnahmen entwickeln
**Ziel:** Konkrete, integrierbare Maßnahmen je Ziel

Prinzipien:
- großer Hebel vor Aktivismus
- integrierbar ins Tagesgeschäft
- mit KPI und Zeitrahmen
- keine unrealistischen Overhead-Maßnahmen

### Schritt 15: Maßnahmen-Roadmap
**Ziel:** Quartalsbasierte Roadmap

Alle Ziele aus Schritt 12 müssen in der Roadmap auftauchen.

### Schritt 16: Maßnahmen-Ziel-Zuordnung
**Ziel:** Direkte Zuordnung Maßnahmen → Ziele

Es dürfen keine neuen Maßnahmen auftauchen, die nicht bereits in Schritt 14 und 15 vorkommen.

---

## Phase 3: Aktiver Konsistenz- und Qualitäts-Check

Diesen Check aktiv durchführen. Nicht nur überfliegen.

### Check 1 – Vollständigkeit
Sind Schritt 0, 1, 2, 3a, 3b, 4-16 und der Kontext-Checkpoint vollständig im MD?

### Check 2 – Ziel-Maßnahmen-Abdeckung
Hat jedes Ziel mindestens eine Maßnahme?

### Check 3 – Roadmap-Vollständigkeit
Sind alle Maßnahmen in der Roadmap enthalten?

### Check 4 – KPI-Konsistenz
Hat jedes Ziel einen KPI? Sind Definition, Einheit und Zeitbezug klar?

### Check 5 – Realismus-Final-Check
Würde ein GF in dieser Branche mit dieser Unternehmensgröße das in 2 Jahren umsetzen?

### Check 6 – ESRS-Abdeckung
Sind wesentliche Themen den plausiblen Standards zugeordnet?

### Check 7 – Zahlen- und Plausibilitätsprüfung
Prüfe explizit auf:
- Summenfehler
- Headcount-Konflikte
- Energie vs. THG-Plausibilität
- Wasser- und Intensitätslogik
- KPI-Ausgangswerte ohne Zeitbezug

### Check 8 – Versionskonsistenz
Sind Rankings, Scores und Formulierungen in Schritt 8, 9, 10, 11, 12, 14 und 15 deckungsgleich?

### Check 9 – Evidenz- und Unsicherheitslogik
Sind Annahmen, Interviewaussagen, harte Daten und Lücken sauber getrennt?

### Check 10 – Regulatorische Vorsicht
Sind zeitabhängige Aussagen zu CSRD, VSME, ESRS, Banken oder Schwellenwerten vorsichtig genug formuliert?

Erst wenn diese Checks bestanden oder offen benannt sind: weiter zu Phase 4.

---

## Phase 4: Word-Dokument erstellen

### Schritt A: JSON-Datei aus Analyseergebnissen erstellen

```json
{
  "firma": "[FIRMA]",
  "datum": "[DATUM]",
  "topics": [
    { "thema": "Thema 1", "begruendung": "Prägnante Begründung aus Schritt 10" }
  ],
  "goals": [
    {
      "thema": "Thema 1",
      "ziele": ["Ziel 1 Text"],
      "bis": ["Q4/2026"]
    }
  ]
}
```

Speichern als `[FIRMA]_data.json`.

### Schritt B: Word-Dokument generieren

```bash
cd scripts
npm install docx 2>/dev/null || true
node create_output_doc.js --input [FIRMA]_data.json --output [FIRMA]_Goals_und_Massnahmen.docx
```

Dokumentstruktur:
- Titel: Vom Status Quo zur ESG-Strategie
- Untertitel: `[FIRMA] | [DATUM]`
- Prozessübersicht in 4 Schritten
- Tabelle wesentliche Themen mit Begründung
- Tabelle priorisierte Themen mit Zielen

---

## Phase 5: Übergabe

Stelle bereit:
1. ` [FIRMA]_Goals_und_Massnahmen.docx `
2. ` [FIRMA]_Wesentlichkeitsanalyse_Quelldokument.md `

Liefere zusätzlich ein kurzes Fazit mit:
- 3-5 wesentlichsten Themen
- wichtigste Ziele
- Relevanz für Wettbewerbsfähigkeit und Profitabilität

---

## Nutzung des Excel-Assets

Wenn das Excel-Workbook relevant ist, verwende es als Vorlage und Cross-Check.
Nicht blind übernehmen. Bei Konflikten zwischen Workbook und Fallkontext:
- Konflikt benennen
- führende Quelle benennen
- Entscheidung kurz begründen
