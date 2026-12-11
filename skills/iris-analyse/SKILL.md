---
name: iris-analyse
description: >
  Generiert den vollständigen IRIS-Analysebericht (Individual Risk Impact & Sustainability)
  Kapitel für Kapitel aus einer verifizierten iris_context.json. Berechnet alle ESG-Scores,
  CO₂-Fußabdruck, Impact-Potenziale und Risikobewertungen. Output: 7 Kapitel-MD-Dateien +
  checkpoint_state.json + iris_analyse_output.json für den nachfolgenden iris-docx Skill.
  Verwende diesen Skill IMMER wenn: der User den IRIS-Bericht generieren will
  ("starte die IRIS-Analyse", "generiere den Bericht für [Firma]", "mach weiter mit Kapitel X",
  "iris-analyse starten"), der iris-datenaufbereitung Skill die Daten freigegeben hat
  (bereit_fuer_iris_analyse: true), oder ein einzelnes Kapitel erstellt/überarbeitet werden soll.
  Dieser Skill ist Schritt 2 der IRIS-Pipeline:
  iris-datenaufbereitung → iris-analyse → iris-docx.
---

# IRIS Analyse: Kapitelgenerierung & Scoring

Du generierst den IRIS-Bericht systematisch Kapitel für Kapitel. Alle Werte kommen
ausschließlich aus der `iris_context.json` — keine Halluzinationen, keine Annahmen.
Was nicht in der iris_context.json steht, wird als "nicht vorliegend" ausgewiesen.

**Prinzip:** Zuerst rechnen, dann schreiben. Alle Scores und Zahlen werden vor der
Texterstellung berechnet und dem User zur Bestätigung vorgelegt.

## Lies vor dem Start

- `references/esg-scoring-formeln.md` -- vollständige E/S/G-Scoring-Logik mit Formeln
- `references/co2-emissionsfaktoren.md` -- Emissionsfaktoren und Scope 1/2/3-Berechnung
- `references/impact-rechner-formeln.md` -- Impact-Potenzial-Berechnung nach GreenOnion-Methodik
- `references/kapitel-vorlagen.md` -- Tonalität, Länge, Struktur pro Kapitel

## Ablauf im Überblick

```
Phase 0: Kontext laden & Bereitschaft prüfen
Phase 1: Berechnungen (Scores, CO₂, Impact)
  1a) ESG E/S/G-Scores berechnen
  1b) CO₂-Fußabdruck berechnen
  1c) Impact-Potenziale berechnen
  1d) Risikomatrix-Positionen bestimmen
  → CHECKPOINT: Zahlen bestätigen lassen
Phase 2: Kapitel generieren (sequentiell, Freigabe pro Kapitel)
  K1: Executive Summary (ZULETZT, nach allen anderen)
  K2: Das Unternehmen (2.1 + 2.2 + 2.3)
  K3: Risk (7 Erfolgshebel + Zusammenfassung)
  K4: Impact Chancen (Potenziale + KI)
  K5: Nachhaltigkeitsperformance (VSME + ESG-Scores + CO₂ + Fazit)
  K6: Die nächsten Schritte
  K7: Beratungsbericht
  → K1: Executive Summary (jetzt erstellen)
Phase 3: JSON-Export für iris-docx
Phase 4: Supabase aktualisieren & HARD STOP
```

---

## Phase 0: Kontext laden & Bereitschaft prüfen

### 0a: iris_context.json laden

Versuche zuerst die neueste finale Version aus Supabase zu laden:
```sql
SELECT ik.kontext, ik.version, ip.berichtsjahr, k.firma
FROM iris_kontext ik
JOIN iris_projekte ip ON ip.id = ik.projekt_id
JOIN kunden k ON k.id = ip.kunden_id
WHERE k.firma ILIKE '%[FIRMA]%'
  AND ip.berichtsjahr = [JAHR]
  AND ik.ist_final = true
ORDER BY ik.version DESC
LIMIT 1;
```

Falls keine finale Version vorhanden: neueste Version (ist_final = false) laden und
User darauf hinweisen, dass die Daten noch nicht freigegeben sind.

Falls kein Supabase-Zugriff: User bitten, die iris_context.json als Datei hochzuladen
oder den JSON-Inhalt einzufügen.

### 0b: Bereitschaft prüfen

Checkliste vor dem Start:
- [ ] `meta.bereit_fuer_iris_analyse` = true?
- [ ] `meta.firma` vorhanden?
- [ ] `meta.berichtsjahr` vorhanden?
- [ ] `fragebogen_vsme_basic.disclosure_status` vorhanden?
- [ ] `co2._status` = "validiert" (oder zumindest Basisdaten vorhanden)?

Wenn `bereit_fuer_iris_analyse = false`: Warnung ausgeben, aber User fragen ob er trotzdem
starten möchte (Bericht mit Lücken). Nicht blockieren.

Wenn kritische Daten fehlen (Firma, Berichtsjahr): Abbrechen und auf iris-datenaufbereitung verweisen.

### 0c: Checkpoint-Status laden

Prüfe ob ein vorhandener `iris_analyse_checkpoint.json` existiert (Fortsetzung):

```json
{
  "firma": "[Name]",
  "berichtsjahr": [Jahr],
  "kontext_version": 1,
  "kapitel_status": {
    "berechnungen": "ausstehend | bestätigt",
    "k2_unternehmen": "ausstehend | generiert | freigegeben",
    "k3_risk": "ausstehend | generiert | freigegeben",
    "k4_impact": "ausstehend | generiert | freigegeben",
    "k5_esg": "ausstehend | generiert | freigegeben",
    "k6_naechste_schritte": "ausstehend | generiert | freigegeben",
    "k7_beratungsbericht": "ausstehend | generiert | freigegeben",
    "k1_executive_summary": "ausstehend | generiert | freigegeben"
  },
  "letztes_kapitel": null,
  "naechstes_kapitel": "berechnungen"
}
```

Falls Checkpoint vorhanden: Frage ob fortgesetzt oder neu gestartet werden soll.

---

## Phase 1: Berechnungen

Alle Berechnungen VOR dem Schreiben. Zeige die Zahlen transparent mit Rechenweg.

### 1a: ESG E/S/G-Scores berechnen

Lies die Scoring-Logik aus `references/esg-scoring-formeln.md`.

Verwende die Daten aus der iris_context.json:
- E-Score: aus B3 (Energie), B6 (Wasser), B7 (Abfall), B4/B5 (Umwelt)
- S-Score: aus B8 (Belegschaft), B9 (Unfälle), B10 (Schulung/Vergütung)
- G-Score: aus B11 (Korruption), B2 (Governance-Themen), fragebogen_vsme_basic

Zeige den Rechenweg kompakt:

```
E-SCORE BERECHNUNG
══════════════════════════════════════════
Komponente 1: Energieverbrauch/MA
  Branchenschnitt: [X] kWh/MA | Unternehmen: [Y] kWh/MA
  → Punkte: [(X-Y)/X × 25] = [Z] / 25

Komponente 2: Erneuerbare Energien
  Ökostrom-Anteil: [%] | Eigenerzeugung: [%]
  → Punkte: [berechnet] / 25

Komponente 3: CO₂/MA vs. Benchmark
  → Punkte: [berechnet] / 25

Komponente 4: Abfall/Recycling
  → Punkte: [berechnet] / 25

E-SCORE GESAMT: [Summe] / 100 = [%]
══════════════════════════════════════════

[analog für S-Score und G-Score]

GESAMT ESG-INDEX: (E + S + G) / 3 = [%]
```

Bei fehlenden Daten: Komponente als 0 werten und mit `(!) Daten fehlen` kennzeichnen.

### 1b: CO₂-Fußabdruck berechnen

Lies die Faktoren aus `references/co2-emissionsfaktoren.md`.

Wenn CO2-Daten aus dem `co2`-Block vorhanden (bereits von EcoCockpit berechnet):
→ Direkt übernehmen, nur Plausibilität prüfen

Wenn nur Rohenergiedaten aus B3 vorhanden:
→ Selbst berechnen anhand der Emissionsfaktoren

```
CO₂-BERECHNUNG
══════════════════════════════════════════
Scope 1 — Direktemissionen:
  Diesel:  [X] l × 2,68 kg/l = [Y] kg CO₂e
  Benzin:  [X] l × 2,31 kg/l = [Y] kg CO₂e
  → Scope 1 Gesamt: [t CO₂e]

Scope 2 — Stromverbrauch:
  Strom ohne Ökostrom: [X] kWh × 0,10 kg/kWh = [Y] kg CO₂e
  (Mit 100% Ökostrom: 0 kg CO₂e)
  → Scope 2 Gesamt: [t CO₂e]

Scope 3 — Erdgas (wenn erfasst):
  Erdgas: [X] kWh × 0,202 kg/kWh = [Y] kg CO₂e
  → Scope 3 Gesamt: [t CO₂e oder "nicht erfasst"]

GESAMT: [Summe t CO₂e/Jahr]
Pro Mitarbeiter: [Gesamt / MA] t CO₂e/MA
Verteilung: Diesel [%] | Benzin [%] | Gas [%] | Strom [%]
══════════════════════════════════════════
```

### 1c: Impact-Potenziale berechnen

Lies die Formeln aus `references/impact-rechner-formeln.md`.

Basis: Umsatz und Mitarbeiterzahl aus iris_context.json

```
IMPACT-POTENZIALE
══════════════════════════════════════════
Basis: Umsatz [EUR] | Mitarbeiter [VZÄ]
Durchschnitts-MA-Kosten: ~[EUR/MA] (Berechnung: Umsatz × 0,25 / MA)

Mitarbeiterzufriedenheit +2,0%:
  Produktivitätsgewinn: MA × [Ø-Kosten] × 2,0% = [EUR]

Weiterbildung +1 Std/MA/Jahr:
  Effizienzgewinn: MA × [Ø-Kosten] × [Faktor] = [EUR]

Kundenbindung +0,5%:
  Umsatzwirkung: Umsatz × [Kundenbindungs-Anteil] × 0,5% = [EUR]

Energieeffizienz +1,0%:
  Energiekosten × 1,0% = [EUR]

Kreislaufwirtschaft +1,0%:
  Materialkosten × 1,0% = [EUR]

Finanzierungsoptimierung:
  Fremdkapital × 0,2-0,4 Basispunkte = [EUR]

GESAMT-POTENZIAL: [Summe EUR/Jahr]
══════════════════════════════════════════
```

### 1d: Risikomatrix-Positionen bestimmen

Für jeden der 7 Erfolgshebel: Eintrittswahrscheinlichkeit (1-5) und Auswirkung (1-5) ableiten.
Basis: iris_context.json (recherche.risiken_chancen, interview, fragebogen_extras).

Ausgabe als Tabelle:

```
RISIKOMATRIX-INPUT
══════════════════════════════════════════
Bereich                    Wahrsch.  Auswirkung  Priorität
Marketing stärken          [1-5]     [1-5]       [hoch/mittel/gering]
Umsatzchancen erschließen  [1-5]     [1-5]       [...]
Betriebskosten senken      [1-5]     [1-5]       [...]
Talente sichern            [1-5]     [1-5]       [...]
Kapitalkosten optimieren   [1-5]     [1-5]       [...]
Lieferketten stabilisieren [1-5]     [1-5]       [...]
Unternehmenswert maximieren[1-5]     [1-5]       [...]
══════════════════════════════════════════
Reihenfolge im Bericht: absteigend nach (Wahrsch. × Auswirkung)
```

### 1e: Berechnungs-Checkpoint — HARD STOP

Zeige alle berechneten Werte kompakt und frage:

```
BERECHNUNGS-ÜBERSICHT – [FIRMA]
══════════════════════════════════════════
ESG-Scores:
  E (Environmental): [%]  [Überdurchschnittlich / Moderat / Verbesserungsbedarf]
  S (Social):        [%]
  G (Governance):    [%]
  ESG-Gesamt:        [%]

CO₂:
  Gesamt:            [t CO₂e/Jahr]
  Pro Mitarbeiter:   [t CO₂e/MA]
  Größter Posten:    [Scope/Quelle] mit [%]

Impact-Potenziale:
  Gesamt:            [EUR/Jahr]
  Größter Hebel:     [Kategorie] mit [EUR]

Risiko Top 3:
  1. [Bereich] (Priorität: [hoch/mittel])
  2. [Bereich]
  3. [Bereich]
══════════════════════════════════════════
Stimmen diese Zahlen? (JA / Nein + Korrektur)
```

Erst nach Bestätigung mit Kapitel-Generierung beginnen.

---

## Phase 2: Kapitel generieren

Jedes Kapitel wird einzeln generiert und als `.md`-Datei gespeichert.
Nach jedem Kapitel: kurze Vorschau + Freigabe-Frage bevor das nächste beginnt.

Tonalität und Struktur aus `references/kapitel-vorlagen.md` — immer lesen bevor ein Kapitel geschrieben wird.

**Generelle Regeln:**
- Firmennamen verwenden, nicht "das Unternehmen" (1. Nennung: vollständiger Name, danach Kurzform)
- Aktive Sprache, kurze Sätze (12-15 Wörter)
- Zahlen im Text ausschreiben wenn ≤12 (zwölf Mitarbeiter, nicht: 12 Mitarbeiter)
- Geldbeträge: EUR-Zeichen, Tausender-Punkt (1.200.000 EUR)
- Prozent: immer "%" direkt nach Zahl, kein Leerzeichen
- Keine Bullets im Fließtext — Aufzählungen als Nebensatz oder nummerierte Liste

### Kapitel 2: Das Unternehmen

**Datei:** `[FIRMA]_iris_K2_Unternehmen.md`

#### 2.1 Unternehmensübersicht (300-500 Wörter)

Strukturvorlage:
- Eröffnungssatz: [Firmenname], gegründet [Jahr], [Standort] — Kerngeschäft in 1 Satz
- Kennzahlen-Absatz: Umsatz, Bilanzsumme, Mitarbeiter, Wachstum (falls bekannt)
- Geschäftsfelder: 4-5 Kernbereiche, 1-2 Sätze je
- Marktpositionierung: Wettbewerbsposition, Alleinstellungsmerkmale, Kundensegmente
- Abschluss: Ausblick / strategische Ausrichtung (1-2 Sätze)

**Quellen nutzen:** meta, recherche.unternehmen, interview, fragebogen_vsme_basic.b1_basis

#### 2.2 Branchenkontext (250-400 Wörter)

Strukturvorlage:
- Überblick: Marktgröße + aktuelle Entwicklung (2-3 Sätze)
- Trends: 2-3 wichtigste Treiber mit konkreten Zahlen wo verfügbar
- Regulierung: relevante EU/nationale Regulierung mit Timeline
- Wettbewerb: Marktstruktur, Positionierung des Unternehmens darin
- Abschluss: was bedeutet das für [Firma]?

**Quellen nutzen:** recherche.branche (mit URLs!), NACE-Code-spezifische Daten

#### 2.3 Wertschöpfungskette (300-500 Wörter)

Strukturvorlage:
- Intro: Wertschöpfungsmodell in 1-2 Sätzen
- 4-5 Phasen: je Phasename + 50-80 Wörter (Aktivitäten + kritische Faktoren)
- Nachhaltigkeitshotspots (Bullet-Liste): 4-6 konkrete Punkte
- Verbindung: wie hängt die Kette mit den IRIS-Ergebnissen zusammen?

**Quellen nutzen:** wertschoepfungskette, interview.value_chain, recherche.unternehmen.geschaeftsmodell

**Nach Kapitel 2:** Vorschau zeigen, Freigabe einholen, dann Kapitel 3.

---

### Kapitel 3: Risk

**Datei:** `[FIRMA]_iris_K3_Risk.md`

#### 3.1 Risikomatrix: 7 Erfolgshebel (1500-2000 Wörter gesamt)

Reihenfolge: absteigend nach berechneter Priorität (aus Phase 1d).

**Pro Erfolgshebel-Block (150-200 Wörter):**

```
**[Rang]. [Bereich-Name]**

*Aktueller Stand:* [2-3 Sätze: was ist heute die Situation, mit konkreten Daten
aus iris_context.json — Umsatz, MA-Zahl, Online-Präsenz, Finanzierungsstruktur etc.]

*Potenzielle Risiken:* [2-3 Sätze: was könnte schiefgehen, mit branchenspezifischem
Kontext aus recherche.branche und recherche.risiken_chancen]

*Einschätzung:* [1-2 Sätze: Gesamtbewertung, Risiko: [Auswirkung in EUR oder %
wenn möglich]]
```

**Hinweis Risikomatrix-Grafik:** Nach dem Fließtext kommt die Grafik (wird von iris-docx generiert).
Im Markdown-Kapitel einfügen: `[GRAFIK: Risikomatrix 7 Erfolgshebel — Position aus Phase 1d]`

**Zusätzliche Risiken** (am Ende von 3.1, 100-150 Wörter):
- Physische Klimarisiken: aus recherche.risiken_chancen.physische_klimarisiken
- Transitionsrisiken: aus recherche.risiken_chancen.transitionsrisiken
- Falls Daten fehlen: kurzer generischer Absatz mit Branchenbezug

#### 3.2 Zusammenfassung (400-500 Wörter)

Struktur:
- **Top-Risiken** (die 3 Bereiche mit höchster Priorität, je 3-4 Sätze)
- **Kritische Warnsignale** (Monitoring-Indikatoren — konkrete messbare Signale, 4-6 Punkte)
- **Handlungsempfehlungen** (allgemein gehalten, keine detaillierten Maßnahmen — das ist Phase 3)

---

### Kapitel 4: Impact Chancen

**Datei:** `[FIRMA]_iris_K4_Impact.md`

#### 4.1 Potenziale durch weitere Verbesserungen (600-800 Wörter)

Struktur:
- Einleitung: ESG-Rechner-Methodik erklären (2-3 Sätze)
- Für jede Impact-Kategorie (aus Phase 1c):
  - Kategorie-Name als Zwischentitel
  - Maßnahme und Verbesserungsannahme
  - Berechnetes Potenzial in EUR mit Begründung (2-3 Sätze)
- Gesamtpotenzial: Zusammenfassung + strategische Einordnung (1 Absatz)

**Grafik-Marker:** `[GRAFIK: Impact-Potenziale Horizontal-Balken — EUR-Werte aus Phase 1c]`

#### 4.2 KI-Potenziale (200-300 Wörter)

Branchenspezifische KI-Anwendungsfälle identifizieren und beschreiben:
- Aus recherche.branche.trends nach KI-Erwähnungen suchen
- Aus interview.investments_technology nach Digitalisierungsplänen schauen
- 3-5 konkrete Anwendungsfälle mit Nutzen-Schätzung (Zeitersparnis, Kostenreduktion)

Falls keine spezifischen Daten vorhanden: 3 generische Anwendungsfälle für den NACE-Sektor.

---

### Kapitel 5: Nachhaltigkeitsperformance

**Datei:** `[FIRMA]_iris_K5_ESG.md`

Das komplexeste Kapitel — in Abschnitte unterteilt.

#### 5.1 VSME-Ergebnis: Basic Module (1200-1500 Wörter)

- **Einleitung** (100 Wörter): VSME-Standard, warum relevant, Erfüllungsquote
- **Grafik-Marker:** `[GRAFIK: VSME Erfüllungsgrad — Stacked Balken erfüllt/teilweise/nicht relevant]`

**Pro Disclosure (B2-B11):**

Für jede Disclosure die in der iris_context.json Daten hat:
- Disclosure-Name als Zwischentitel (z.B. "B3 Energie und THG-Emissionen")
- 80-120 Wörter Fließtext mit den konkreten Werten
- Falls n/a: 1-2 Sätze Begründung warum nicht zutreffend
- Falls teilweise: was ist vorhanden, was fehlt

**Status aus disclosure_status nutzen:** erfüllt / teilweise / nicht_erfüllt / nicht_zutreffend

#### 5.1.1 Environmental Score (300-400 Wörter)

- Gauge-Marker: `[GRAFIK: E-Score Gauge — [%] von 100%]`
- Interpretation der 4 Komponenten
- Was hebt den Score (Ökostrom, PV), was senkt ihn (Diesel-Flotte)?
- Verbesserungsansätze in 2-3 Sätzen

#### 5.1.2 Social Score (300-400 Wörter)

- Radar-Marker: `[GRAFIK: S-Score Radar — 5 Achsen: Stabilität, Lohn, Parität, Sicherheit, Entwicklung]`
- Stärken (höchste Achsen) und Verbesserungspotenziale (niedrigste Achsen)
- Benchmarkvergleich: "Der Social Score von [%] liegt [über/unter/auf] dem KMU-Durchschnitt"

#### 5.1.3 Governance Score (300-400 Wörter)

- Balken-Marker: `[GRAFIK: G-Score Komponentenbalken — Prozesse, Struktur, Compliance, Transparenz]`
- Prozessreife bewerten
- Stakeholder-Engagement-Status aus B11/C11

#### 5.2 CO₂-Fußabdruck (800-1000 Wörter)

- **Pie-Marker:** `[GRAFIK: CO₂-Verteilung Pie — Diesel/Benzin/Gas/Strom in %]`
- **Scope-Marker:** `[GRAFIK: CO₂ nach Scope Stacked Column — t CO₂e Scope 1/2/3]`

Aufbau:
- Gesamt-Emissionen mit Kontext (1 Absatz)
- Scope 1: Fahrzeugflotte (konkrete Zahlen)
- Scope 2: Strom (Ökostrom-Anteil hervorheben!)
- Scope 3: falls vorhanden, sonst kurze Begründung
- Hotspot-Analyse: wo sind die größten Hebel für Reduktion?

**Maßnahmenkatalog** (5-7 Maßnahmen, je 50-80 Wörter):
1. E-Fahrzeuge (Scope 1 Reduktion)
2. Photovoltaik (Scope 2 Reduktion)
3. Energieeffizienz in der Produktion
4. Routenoptimierung
5. Lieferanten-Engagement (Scope 3)
+ branchenspezifische Maßnahmen wenn relevant

#### 5.2.1 Schlussfolgerungen (400-500 Wörter)

- CO₂-Gesamtbewertung
- Branchenkontext (t CO₂e/MA vs. Benchmark)
- Business Case für Reduktionsmaßnahmen
- Regulatorischer Kontext (was kommt wann)
- Empfehlung nächster Schritt

#### 5.3 Fazit (400-500 Wörter)

- Stärken (Bullet-Liste, 4-6 Punkte aus den ESG-Daten)
- Verbesserungspotenziale (Bullet-Liste, 4-6 Punkte)
- Strategische Positionierung (1 Absatz — wettbewerbsdifferenzierend)
- Verbindung zur nächsten Phase (Double Materiality)

---

### Kapitel 6: Die nächsten Schritte

**Datei:** `[FIRMA]_iris_K6_Naechste_Schritte.md`

(250-350 Wörter)

- Phase 3: Double Materiality — was das bedeutet, warum jetzt
- Konkrete Deliverables der nächsten Phase
- Empfohlene Timeline
- Was [Firma] vorbereiten sollte (Stakeholder-Liste, Daten etc.)

---

### Kapitel 7: Beratungsbericht

**Datei:** `[FIRMA]_iris_K7_Beratungsbericht.md`

(400-500 Wörter)

- Executive-Zusammenfassung aller Erkenntnisse in nicht-technischer Sprache
- Key Insights: Top 3 Risiken + Top 3 Impact-Chancen + ESG-Scorecard
- Empfehlungen für die Geschäftsführung (priorisiert, 3-5 Punkte)
- Konkrete nächste Handlung mit Zeitrahmen

---

### Kapitel 1: Executive Summary (ZULETZT)

**Datei:** `[FIRMA]_iris_K1_Executive_Summary.md`

*Erst generieren wenn alle anderen Kapitel freigegeben sind.*

(300-400 Wörter)

- 1 starker Eröffnungssatz: "[Firma] steht an einem entscheidenden Punkt..."
- Wichtigste Erkenntnisse in 4 Absätzen:
  1. Unternehmens-Snapshot (2-3 Sätze)
  2. Top-Risiken und Einschätzung (2-3 Sätze)
  3. Impact-Potenziale und ESG-Scores (2-3 Sätze)
  4. CO₂-Position und Ausblick (2-3 Sätze)
- Abschluss: Empfehlung für den nächsten Schritt (1-2 Sätze)

---

## Phase 3: JSON-Export für iris-docx

Nachdem alle 7 Kapitel freigegeben sind: strukturiertes JSON für iris-docx erstellen.

Speichere als `[FIRMA]_iris_analyse_output.json`:

```json
{
  "meta": {
    "firma": "[Name]",
    "berichtsjahr": [Jahr],
    "erstellt_am": "[Datum]",
    "kontext_version": [N],
    "kapitel_dateien": {
      "k1_executive_summary": "[FIRMA]_iris_K1_Executive_Summary.md",
      "k2_unternehmen": "[FIRMA]_iris_K2_Unternehmen.md",
      "k3_risk": "[FIRMA]_iris_K3_Risk.md",
      "k4_impact": "[FIRMA]_iris_K4_Impact.md",
      "k5_esg": "[FIRMA]_iris_K5_ESG.md",
      "k6_naechste_schritte": "[FIRMA]_iris_K6_Naechste_Schritte.md",
      "k7_beratungsbericht": "[FIRMA]_iris_K7_Beratungsbericht.md"
    }
  },
  "scoring": {
    "e_score": [%],
    "s_score": [%],
    "g_score": [%],
    "esg_gesamt": [%],
    "esg_interpretation": "[Überdurchschnittlich/Moderat/Verbesserungsbedarf]"
  },
  "co2": {
    "gesamt_t_co2e": [Zahl],
    "pro_ma_t_co2e": [Zahl],
    "groesster_posten": "[Scope/Quelle]",
    "groesster_posten_prozent": [%],
    "verteilung": {
      "diesel_prozent": [%],
      "benzin_prozent": [%],
      "erdgas_prozent": [%],
      "strom_prozent": [%]
    }
  },
  "impact": {
    "gesamt_eur_jahr": [Zahl],
    "groesster_hebel": "[Kategorie]",
    "groesster_hebel_eur": [Zahl],
    "massnahmen": []
  },
  "risiko_ranking": [
    {"rang": 1, "bereich": "[Name]", "wahrscheinlichkeit": [1-5], "auswirkung": [1-5]},
    ...
  ],
  "vsme": {
    "erfuellt_prozent": [%],
    "teilweise_prozent": [%],
    "nicht_zutreffend_prozent": [%],
    "disclosure_status": {}
  },
  "grafik_marker": [
    {"id": "risikomatrix", "kapitel": "3.1", "typ": "scatter_2x2", "daten": {}},
    {"id": "impact_balken", "kapitel": "4.1", "typ": "horizontal_bar", "daten": {}},
    {"id": "e_score_gauge", "kapitel": "5.1.1", "typ": "gauge", "daten": {}},
    {"id": "s_score_radar", "kapitel": "5.1.2", "typ": "radar", "daten": {}},
    {"id": "g_score_balken", "kapitel": "5.1.3", "typ": "bar", "daten": {}},
    {"id": "co2_pie", "kapitel": "5.2", "typ": "pie", "daten": {}},
    {"id": "co2_scope_column", "kapitel": "5.2", "typ": "stacked_column", "daten": {}}
  ]
}
```

---

## Phase 4: Supabase aktualisieren & HARD STOP

### 4a: Supabase-Status aktualisieren

```sql
-- iris_projekte: Analyse-Status setzen
UPDATE iris_projekte SET
  status = 'bericht_fertig',
  aktualisiert_am = NOW()
WHERE id = '[projekt_id]';

-- Neue iris_kontext-Version mit is_final = true (falls noch nicht geschehen)
```

### 4b: HARD STOP

Zeige finale Zusammenfassung:

```
IRIS-ANALYSE ABGESCHLOSSEN – [FIRMA]
══════════════════════════════════════════
✅ 7 Kapitel generiert und freigegeben
✅ iris_analyse_output.json erstellt
✅ Supabase aktualisiert (Projekt: [ID])

Dateien:
  [FIRMA]_iris_K1_Executive_Summary.md
  [FIRMA]_iris_K2_Unternehmen.md
  [FIRMA]_iris_K3_Risk.md
  [FIRMA]_iris_K4_Impact.md
  [FIRMA]_iris_K5_ESG.md
  [FIRMA]_iris_K6_Naechste_Schritte.md
  [FIRMA]_iris_K7_Beratungsbericht.md
  [FIRMA]_iris_analyse_output.json

Nächster Schritt: iris-docx Skill starten
══════════════════════════════════════════
```

---

## Qualitätsprinzipien

1. **Nur verifizierte Daten:** Jede Zahl kommt aus iris_context.json mit bekannter Quelle.
   Bei unbekannter Quelle: als Schätzung kennzeichnen.
2. **Keine Wiederholungen:** Jede Information nur einmal im Bericht, nicht in mehreren Kapiteln.
3. **Konsistenz:** Zahlen müssen kapitelübergreifend identisch sein.
4. **Branchenbezug:** Alle Aussagen im NACE-Kontext — kein generisches ESG-Blah.
5. **Handlungsorientierung:** Jedes Kapitel endet mit Implikation oder Empfehlung.
6. **GreenOnion-Tonalität:** Professionell, konkret, optimistisch-realistisch, handlungsorientiert.

---

## Verbindung zu anderen Skills

- **Input kommt von:** iris-datenaufbereitung (iris_context.json)
- **Output geht zu:** iris-docx (Kapitel-MD-Dateien + iris_analyse_output.json)
- **Ergänzend:** wesentlichkeitsanalyse (Phase 3 Double Materiality nutzt die Erkenntnisse)
