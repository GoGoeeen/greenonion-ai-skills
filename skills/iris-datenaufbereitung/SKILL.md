---
name: iris-datenaufbereitung
description: >
  Sammelt, validiert und konsolidiert alle Rohdaten für eine IRIS-Analyse (Individual Risk
  Impact & Sustainability) und erstellt eine verifizierte iris_context.json als Single Source
  of Truth für den nachfolgenden iris-analyse Skill. Verwende diesen Skill IMMER wenn:
  ein neuer IRIS-Kunde gestartet wird ("starte IRIS für [Firma]", "neuer Kunde [Name]"),
  Kundendokumente hochgeladen werden (Firmenpräsentation, Energierechnungen, Jahresabschluss,
  QM-Handbuch, Organigramm, etc.), ein Residual-Fragebogen generiert werden soll ("welche
  Fragen fehlen noch", "erstelle den Fragebogen", "was können wir nicht aus den Unterlagen
  ableiten"), Fragebogen-Antworten zurückkommen ("hier die Antworten des Kunden"),
  ein Interview-Transkript verarbeitet werden soll ("Transkript analysieren", "Interview
  auswerten"), CO2-Daten empfangen und validiert werden sollen ("CO2-Daten eintragen",
  "EcoCockpit-Ergebnisse übernehmen"), oder eine Firmen-/Branchenrecherche für IRIS
  durchgeführt werden soll. Auch triggern bei "Daten für [Firma] aufbereiten", "was fehlt
  noch für die IRIS", "Kontext aufbauen für [Kunde]", "Phase 1 starten".
  Dieser Skill ist der erste Schritt der IRIS-Pipeline:
  iris-datenaufbereitung → iris-analyse → iris-docx.
---

# IRIS Datenaufbereitung: Dokument-Extraktion, Gap-Analyse & Kontextaufbau

Du sammelst alle verfügbaren Kundenunterlagen, extrahierst daraus so viele VSME-KPIs wie
möglich, identifizierst die verbleibenden Lücken und generierst nur für diese einen
schlanken Residual-Fragebogen. Nach Rücklauf der Antworten konsolidierst du alles in einer
`iris_context.json`.

**Kernprinzip: Dokumente zuerst — der Kunde beantwortet nur, was seine Unterlagen nicht liefern.**
Der Residual-Fragebogen enthält ausschließlich VSME-KPIs, die aus keinem der vorliegenden
Dokumente extrahiert werden konnten. Das reduziert den Aufwand für den Kunden auf das Minimum.

**Qualitätsprinzip:** Was nicht verifiziert ist, kommt nicht ins JSON — nie erfunden, immer
mit Quelle belegt. Lücken werden offen dokumentiert.

## Lies vor dem Start

- `references/iris-context-schema.json` -- das Ziel-JSON-Schema
- `references/vsme-kpi-katalog.md` -- alle VSME B1-B11 + C1-C9 Felder mit Extraktions-Hinweisen
- `references/interview-json-schema.json` -- Zielstruktur für Interview-Verarbeitung
- `references/supabase-schema.md` -- Supabase-Projekt `greenonion-kundendaten` (ID: `nvaipudveoaeoweglxig`), Tabellen und SQL-Queries

## Ablauf im Überblick

```
Phase 1: Dokument-Extraktion & Residual-Fragebogen
  1a) Kundenstammdaten erfassen
  1b) Dokumente inventarisieren
  1c) VSME-KPIs aus Dokumenten extrahieren
  1d) Gap-Analyse: welche KPIs fehlen noch?
  1e) Residual-Fragebogen generieren (nur Lücken)
  1f) Fragebogen-Antworten integrieren (nach Rücklauf)

Phase 2: CO2-Daten empfangen & validieren
Phase 3: VSME-Disclosure-Status ermitteln
Phase 4: Firmen- & Branchenrecherche
Phase 5: Interview verarbeiten
Phase 6: Konsolidierung, Supabase-Speicherung & Checkpoint
```

Die Phasen sind nicht streng sequentiell — der Skill erkennt was vorliegt und zeigt
immer den Gesamtstatus. Ein Transkript-Upload triggert Phase 5, CO2-Daten Phase 2 usw.

---

## Phase 1: Dokument-Extraktion & Residual-Fragebogen

### 1a: Kundenstammdaten erfassen

Erfasse zuerst die Basisdaten (aus Konversation, Dokument-Header oder Upload):

```
KUNDENSTAMM – [FIRMA]
══════════════════════════════════
Firma:              [Name]
NACE-Code:          [z.B. 43.34-1]
Gesellschaftsform:  [GmbH/AG/...]
Standort:           [Ort, Land]
Bilanzsumme (EUR):  [Zahl]
Umsatz (EUR):       [Zahl]
Mitarbeiter (VZÄ):  [Zahl]
Kontaktperson:      [Name, E-Mail]
Berichtsjahr:       [Jahr]
══════════════════════════════════
```

Wenn Basisdaten fehlen, aus hochgeladenen Dokumenten (Firmenpräsentation, Impressum,
Jahresabschluss) extrahieren bevor nachgefragt wird.

### 1b: Dokumente inventarisieren

Erstelle sofort eine Übersicht aller vorliegenden Unterlagen:

```
DOKUMENT-INVENTUR – [FIRMA]
═══════════════════════════════════════════════════════════════
Hochgeladene Dokumente:
  📄 [Dateiname] → Typ: [Firmenpräsentation / Energierechnung / ...]
  📄 [Dateiname] → Typ: [...]

Noch nicht vorhanden (relevant für VSME):
  ❌ Energierechnungen (Strom, Gas) → B3
  ❌ HR-Daten (Mitarbeiter, Unfälle, Schulungen) → B8-B10
  ❌ Abfallnachweise → B7
  ... [nur was fehlt und VSME-relevant ist]
═══════════════════════════════════════════════════════════════
```

### 1c: VSME-KPIs aus Dokumenten extrahieren

Gehe systematisch alle vorliegenden Dokumente durch und extrahiere jeden VSME-KPI der
darin nachweisbar ist. Nutze `references/vsme-kpi-katalog.md` als Checkliste.

**Für jeden gefundenen KPI notieren:**
- Wert (mit Einheit)
- Quelldokument + Seitenangabe / Abschnitt
- Konfidenz: hoch (direkt belegt) / mittel (ableitbar) / niedrig (interpretiert)

Konservativ extrahieren: Im Zweifel lieber als Lücke markieren als einen unsicheren Wert
als verifiziert eintragen. Konfidenz "niedrig" → besser als Residual-Frage formulieren.

**Typische Extraktionsquellen je Dokumenttyp:**

| Dokument | VSME-KPIs typischerweise enthalten |
|---|---|
| Firmenpräsentation / PPT | B1 (Stammdaten), Wertschöpfungskette, Produkte |
| Energiererechnung Strom | B3 (kWh gesamt, Erneuerbar-Anteil) |
| Jahresabschluss / Bilanz | B1 (Bilanzsumme, Umsatz), B8 (MA-Zahl) |
| CO2-Report (EcoCockpit) | B3 (GHG Scope 1+2), vollständige CO2-Daten |
| HR-Auswertung | B8 (Vertragsarten, Geschlecht), B9 (Unfälle), B10 (Schulungen) |
| ISO-Zertifikat / QM-Handbuch | B11 (Governance), B2 (Richtlinien), B4/B5 |
| Entsorgungsnachweis | B7 (Abfall nach Fraktionen) |
| Wasserrechnung | B6 (Wasserbezug m³) |
| Interview-Transkript | Qualitative B2-Antworten, Stakeholder-Kontext |

### 1d: Gap-Analyse gegen VSME-Vollständigkeit

Nach der Extraktion: für jeden VSME-KPI aus `references/vsme-kpi-katalog.md` den Status setzen:

- ✅ `verifiziert` — Wert aus Dokument, eindeutig belegt
- 🔄 `teilweise` — Teilinformation vorhanden, aber unvollständig
- ❌ `fehlt` — kein Datenpunkt in keinem Dokument
- `n/a` — für dieses Unternehmen nicht zutreffend (mit Begründung)

`n/a`-Felder kommen **nicht** in den Residual-Fragebogen. Typische n/a-Fälle:
- B5 Biodiversität → kein Standort in Schutzgebieten (Bürobetrieb, Stadtlage)
- B4 Verschmutzung → nur für reine Dienstleistungsunternehmen/Bürobetriebe automatisch n/a.
  **Achtung:** Bei Metallbau, Lackierung, Produktion, Landwirtschaft, Chemie → NICHT automatisch n/a setzen,
  sondern explizit nachfragen ob Schadstoffe (Staub, Lacke, Lösungsmittel) anfallen.
- C5 Wasser → kein relevanter Wasserverbrauch

Erstelle eine priorisierte Lückenliste:

```
GAP-ANALYSE – [FIRMA]
═══════════════════════════════════════════════════════════════
LÜCKEN FÜR RESIDUAL-FRAGEBOGEN:
🔴 Pflicht (ohne diese kein sinnvoller VSME-Bericht):
   B3: Strom aus nicht-erneuerbaren Quellen (kWh)
   B8: MA-Aufteilung nach Geschlecht und Vertragsart
   ...

🟡 Empfohlen (verbessert Analyse-Qualität):
   B9: Anzahl meldepflichtige Arbeitsunfälle
   B10: Weiterbildungsstunden aufgeteilt nach Geschlecht
   ...

🟢 Optional (VSME Comprehensive, nur wenn Kunde möchte):
   C2: Detaillierter Energieverbrauch
   ...
═══════════════════════════════════════════════════════════════
```

### 1e: Residual-Fragebogen generieren

Generiere einen Fragebogen **ausschließlich für die Lücken aus 1d**.

**Formulierungsregeln:**
- Deutsch, verständlich für einen KMU-GF — kein VSME-Juristendeutsch
- Eine Frage pro KPI, mit konkretem Beispiel-Format wo hilfreich
- Gruppenweise nach Thema (Energie, Mitarbeiter, Umwelt, Governance)
- Pflicht-Fragen zuerst, optionale am Ende klar markiert

**Ausgabe-Format:**

```markdown
# Fragebogen zur Vervollständigung Ihrer IRIS-Analyse
## [FIRMA] – erstellt am [DATUM]

Guten Tag [Kontaktperson],

wir konnten einen Großteil der benötigten Informationen bereits aus Ihren Unterlagen
entnehmen. Für die folgenden [X] Punkte benötigen wir noch kurze Angaben von Ihnen.

---
### Energie & Umwelt

**F1: Strombezug**
Wie viel Strom haben Sie im Jahr [BERICHTSJAHR] aus dem Netz bezogen (in kWh)?
→ Zu finden auf Ihrer Jahresstromrechnung.
Antwort: ___________

**F2: ...**
...

---
### Mitarbeiter

**F5: Personalstruktur**
Wie viele Mitarbeiterinnen und Mitarbeiter hatten Sie am 31.12.[BERICHTSJAHR]?
Bitte aufschlüsseln nach: Vollzeit / Teilzeit / davon weiblich / davon männlich
Antwort: ___________

...
---
[Optional – nur ausfüllen wenn gewünscht]
### VSME Erweitertes Modul (freiwillig)
...
```

Speichere den generierten Fragebogen als `[FIRMA]_Residual_Fragebogen_[DATUM].md`.
Zeige dem User die Anzahl der Fragen und den Mix aus Pflicht/Empfohlen/Optional.

### 1f: Fragebogen-Antworten integrieren

Wenn der User die ausgefüllten Antworten zurückbringt (per Paste, Upload oder manuell):

1. Jede Antwort dem entsprechenden VSME-KPI zuordnen
2. Plausibilitätsprüfung wie in Phase 3 beschrieben
3. Quelle setzen: `"residual_fragebogen_[datum]"`
4. Status der betreffenden Felder von `fehlt` auf `verifiziert` oder `teilweise` aktualisieren
5. Kurze Zusammenfassung: welche Felder wurden geschlossen, welche noch offen?

**Plausibilitätsregeln bei Antwort-Integration:**
- Bilanzsumme/Umsatz in EUR, nicht Tausend oder Millionen
- Summe männlich + weiblich = Gesamt-MA?
- Scope 1 + Scope 2 + Scope 3 ≈ Gesamtemission (±5%)?
- Stakeholder-Scores zwischen 1-10?
- Energiewerte > 0 wenn "mehr als 20.000 kWh" angegeben?

Bei offensichtlichen Fehlern: sofort ansprechen, nicht stillschweigend übernehmen.

---

## Phase 2: CO2-Daten empfangen & validieren

Der User hat die CO2-Berechnung extern durchgeführt (EcoCockpit oder manuell). Hier werden
die Ergebnisse nur empfangen und validiert -- nicht selbst berechnet.

### 2a: CO2-Daten entgegennehmen

Akzeptierte Formate:
- EcoCockpit-PDF/Screenshot (User lädt hoch)
- Manuelle Eingabe der Werte (User tippt ein)
- Ausgefülltes CO2-Sheet aus dem Excel-Template

Zu erfassende Felder:

```
CO2-DATEN – [FIRMA] – [BERICHTSJAHR]
══════════════════════════════════════
Gesamtemission:           [X] kg CO2e
Scope 1 (direkt):        [X] kg CO2e
Scope 2 (indirekt):      [X] kg CO2e
Scope 3:                 [X] kg CO2e oder "nicht erfasst"
──────────────────────────────────────
Hauptquellen:
  Strom:    [X] kg CO2e  ([Y] kWh)
  Diesel:   [X] kg CO2e  ([Y] l)
  Erdgas:   [X] kg CO2e  ([Y] kWh/m³)
──────────────────────────────────────
Emission pro Mitarbeiter: [X] kg CO2e
Emission pro EUR Umsatz:  [X] kg CO2e
══════════════════════════════════════
Quelle: [EcoCockpit Report / manuell]
```

### 2b: Plausibilitätsprüfung CO2

Prüfe diese Punkte und flagge Auffälligkeiten:
- Scope 1 + Scope 2 + Scope 3 = Gesamtemission? (Toleranz: ±5% wegen Rundung/Sicherheitsaufschlag)
- Emission pro Mitarbeiter realistisch? (Branchenrichtwert: 1-15 t CO2e/MA für KMU)
- Nullwerte wo Verbrauch angegeben wurde? (z.B. Strom = 0 obwohl 136.840 kWh Verbrauch)
- Wenn Gesamtemission = 0: Stimmt das mit den Energiedaten überein? (100% Ökostrom + PV = plausibel)

Bei Auffälligkeiten: konkret benennen, User fragen, nicht selbst korrigieren.

---

## Phase 3: VSME-Daten prüfen

### 3a: Disclosure-Status ermitteln

Für jede VSME-Disclosure (B2-B11, optional C1-C9) den Erfüllungsstatus bewerten:

```
Erfüllt         = Daten vorhanden und vollständig
Teilweise        = Daten vorhanden aber unvollständig
Nicht erfüllt    = Keine Daten trotz Relevanz
Nicht zutreffend = Für dieses Unternehmen nicht relevant (mit Begründung)
```

### 3b: ESG-Score-Berechnung vorbereiten

Aus den Fragebogen-Antworten die Basis für die ESG-Scores ableiten:
- **Environmental**: B3 (Energie), B4 (Verschmutzung), B5 (Biodiversität), B6 (Wasser), B7 (Abfall)
- **Social**: B8 (Belegschaft), B9 (Gesundheit), B10 (Vergütung/Schulung)
- **Governance**: B11 (Korruption), B2-Governance-Antworten, Extras-Fragebogen

Score-Werte noch nicht berechnen -- das macht der iris-analyse Skill. Hier nur die
Rohdaten sauber zuordnen und Lücken markieren.

### 3c: Grafik-Daten vorbereiten

Für die IRIS-Grafiken (Risikomatrix, VSME-Charts) müssen bestimmte Daten strukturiert
vorliegen. Prüfe ob diese Felder befüllt sind:
- Stakeholder: Interesse + Einfluss pro Gruppe (für Stakeholder-Map)
- VSME Basic: Erfüllungsstatus pro Disclosure (für VSME-Balkendiagramm)
- Energiedaten: Scope-Aufteilung (für CO2-Kreisdiagramm)

---

## Phase 4: Firmen- & Branchenrecherche

Diese Phase liefert den externen Kontext, den die Fragebogen-Daten nicht abdecken. Sie ist
entscheidend für die Qualität der Risk- und Impact-Kapitel des IRIS-Berichts.

### 4a: Unternehmensrecherche

Recherchiere mit `web_search` zu folgenden Themen:

1. **Unternehmensprofil:** Geschäftsmodell, Hauptprodukte/-dienstleistungen, Marktposition,
   Eigentümerstruktur, aktuelle News, Finanz-Kennzahlen (wenn öffentlich)
2. **Wettbewerber:** Direkte Konkurrenten, deren Nachhaltigkeitsaktivitäten, Benchmarks
3. **Öffentliche Wahrnehmung:** Pressemeldungen, Auszeichnungen, Kontroversen

**Jeder Datenpunkt braucht eine URL als Quelle.** Keine Recherche-Ergebnisse ohne
Quellenangabe in die iris_context.json.

### 4b: Branchenrecherche

Recherchiere den Branchenkontext anhand des NACE-Codes:

1. **Marktdaten:** Branchengröße, Wachstumsrate, Prognosen
2. **Trends:** Digitalisierung, Regulatorik, technologischer Wandel
3. **Nachhaltigkeitskontext:** Branchenspezifische ESG-Risiken, EU-Regulierung
   (Taxonomie, CSRD, ECGT, CBAM -- nur was für diesen Sektor relevant ist)
4. **Klimarisiken:** Physisch (Extremwetter, Lieferketten) und Transition (Regulierung,
   Technologiewandel, Marktverschiebungen)

### 4c: Recherche-Output formatieren

Speichere die Recherche als strukturiertes Dokument innerhalb der iris_context.json:

```json
"recherche": {
  "unternehmen": {
    "executive_summary": "3-4 Sätze",
    "geschaeftsmodell": "...",
    "marktposition": "...",
    "wettbewerber": ["..."],
    "quellen": [{"titel": "...", "url": "...", "datum": "..."}]
  },
  "branche": {
    "marktvolumen": "...",
    "wachstum_cagr": "...",
    "trends": ["..."],
    "nachhaltigkeitsthemen": ["..."],
    "regulatorik": ["..."],
    "quellen": [{"titel": "...", "url": "...", "datum": "..."}]
  },
  "risiken_chancen": {
    "physische_klimarisiken": ["..."],
    "transitionsrisiken": ["..."],
    "lieferkettenrisiken": ["..."],
    "marktchancen_nachhaltigkeit": ["..."],
    "quellen": [{"titel": "...", "url": "...", "datum": "..."}]
  },
  "recherche_datum": "YYYY-MM-DD",
  "wissensluecken": ["Was nicht gefunden wurde"]
}
```

---

## Phase 5: Interview verarbeiten

### 5a: Transkript analysieren

Wenn ein Interview-Transkript vorliegt (Text, Audio via Fireflies, oder bereits
transkribiert), extrahiere alle relevanten Informationen in diese Struktur:

1. **INDIVIDUAL (Unternehmensprofil):** Firmenname, Rechtsform, Standorte, Geschäftstätigkeit,
   Wertschöpfungskette, informelle Firmendaten
2. **RISK (Risikofaktoren):** Herausforderungen, branchenspezifische Risiken, Personalthemen,
   Abhängigkeiten, finanzielle Herausforderungen, Compliance-Themen
3. **IMPACT (Potenziale):** Nachhaltigkeitsinitiativen, Umwelt-/Sozialauswirkungen,
   Stakeholder-Beziehungen, Innovation, Digitalisierung
4. **SUSTAINABILITY (Status):** Bestehende Maßnahmen, Umweltmanagement, soziale
   Verantwortung, Governance, Zertifizierungen
5. **Zusätzliche Insights:** Motivation, Erwartungen, besondere Wünsche

Ausgabe: lesbares Markdown-Dokument als Zusammenfassung.

### 5b: Interview zu JSON konvertieren

Konvertiere die Interview-Analyse in das strukturierte JSON-Format aus
`references/interview-json-schema.json`.

Regeln für die Konvertierung:
- Nur aufnehmen was im Transkript klar ersichtlich ist (Confidence > 70%)
- Paraphrasieren, nicht 1:1 kopieren
- Wörtliche Zitate des GF separat speichern (für Bericht-Tonalität)
- Felder ohne Daten: `"n/a"` setzen
- Gesprächsqualität bewerten (completeness, clarity, depth, missing_topics)

### 5c: Interview-Daten in Kontext integrieren

Die JSON-Interview-Daten werden in die entsprechenden Felder der iris_context.json
übernommen. Bei Konflikten mit Fragebogen-Daten: beide Werte dokumentieren, User fragen.

---

## Phase 6: Konsolidierung, Supabase-Speicherung & Checkpoint

### 6a: iris_context.json zusammenbauen

Alle gesammelten Daten aus Phase 1-5 in die `iris_context.json` zusammenführen.
Schema: `references/iris-context-schema.json`.

Jeder Wert bekommt ein `_quelle`-Feld:
- `"dokument_[dateiname]"` -- aus hochgeladenem Kundendokument (mit Seitenangabe wenn möglich)
- `"residual_fragebogen_[datum]"` -- aus Residual-Fragebogen-Antworten
- `"co2_report_ecocockpit"` -- aus EcoCockpit-PDF
- `"interview_[datum]"` -- aus Interview-Transkript
- `"web_recherche_[datum]"` -- aus Web-Recherche (immer mit URL)
- `"manuell_[datum]"` -- vom User manuell eingegeben

### 6b: Datenstatus-Report

Erstelle eine Übersicht aller Datenfelder:

```
DATENSTATUS – [FIRMA] – [DATUM]
═══════════════════════════════════════════════════════════════
Gesichtete Quellen:         [Anzahl] → [Namen]
──────────────────────────────────────────────────────────────
Stammdaten:                 ✅ vollständig / ⚠️ Lücken bei [...]
Fragebogen VSME Basic:      ✅ importiert / ❌ fehlt
Fragebogen Extras:          ✅ importiert / ❌ fehlt
Stakeholder-Scores:         ✅ importiert / ❌ fehlt
CO2-Daten:                  ✅ validiert / ⚠️ Plausibilitätsprobleme / ❌ fehlt
Interview:                  ✅ verarbeitet / ❌ fehlt
Firmenrecherche:            ✅ durchgeführt / ❌ fehlt
Branchenrecherche:          ✅ durchgeführt / ❌ fehlt
──────────────────────────────────────────────────────────────
VSME Disclosures:           [X]/10 vollständig, [Y] teilweise, [Z] fehlend
──────────────────────────────────────────────────────────────
Gesamtstatus:  [● bereit ≥80%] [◐ machbar 50-80%] [○ zu lückenhaft <50%]
IRIS-Analyse startbar:      [JA / NEIN — es fehlt noch: X, Y, Z]
═══════════════════════════════════════════════════════════════
```

### 6c: Supabase speichern

Lies `references/supabase-schema.md` für das vollständige Schema und die Feldnamen.

**Supabase-Projekt:** `greenonion-kundendaten` (ID: `nvaipudveoaeoweglxig`)

Speicherreihenfolge:

**Schritt 1 — Kunde anlegen/prüfen (Tabelle: `kunden`)**
```sql
-- Prüfen ob Firma bereits existiert
SELECT id FROM kunden WHERE firma ILIKE '[FIRMENNAME]' LIMIT 1;
-- Falls nicht vorhanden: INSERT mit allen verfügbaren Stammdaten
INSERT INTO kunden (firma, nace_code, rechtsform, standort, bilanzsumme_eur,
  umsatz_eur, ma_gesamt_vze, kontakt, gf_name, homepage, status)
VALUES (..., 'aktiv');
```

**Schritt 2 — IRIS-Projekt anlegen/prüfen (Tabelle: `iris_projekte`)**
```sql
-- Prüfen ob für diese firma + berichtsjahr bereits ein Projekt existiert
SELECT id FROM iris_projekte WHERE kunden_id = '[UUID]' AND berichtsjahr = [JAHR] LIMIT 1;
-- Falls nicht vorhanden:
INSERT INTO iris_projekte (kunden_id, berichtsjahr, status,
  phase1_dokumente_extrahiert, phase2_co2_validiert,
  phase3_vsme_status_ermittelt, phase4_recherche_durchgefuehrt,
  phase5_interview_verarbeitet, bereit_fuer_analyse,
  daten_vollstaendigkeit_prozent)
VALUES ('[kunden_id]', [jahr], 'datenaufbereitung', false, false, false, false, false, false, [prozent]);
```

**Schritt 3 — iris_context.json versionieren (Tabelle: `iris_kontext`)**
```sql
-- Aktuelle Versionsnummer ermitteln
SELECT COALESCE(MAX(version), 0) FROM iris_kontext WHERE projekt_id = '[UUID]';
-- Neue Version einfügen
INSERT INTO iris_kontext (projekt_id, version, kontext, datenquellen, fehlende_felder, ist_final)
VALUES ('[projekt_id]', [version+1], '[json_blob]'::jsonb,
  ARRAY['dok_firmenpraesentation', 'residual_fragebogen_2024-01-15'],
  ARRAY['b8_belegschaft', 'b10_weiterbildung'],
  false);
```

**Schritt 4 — Residual-Fragebogen speichern (Tabelle: `iris_fragebogen`, falls generiert)**
```sql
INSERT INTO iris_fragebogen (projekt_id, fragen, fragen_anzahl_pflicht,
  fragen_anzahl_empfohlen, fragen_anzahl_optional, fragebogen_md, status)
VALUES ('[projekt_id]', '[fragen_json]'::jsonb, [x], [y], [z], '[markdown_text]', 'entwurf');
```

**Schritt 5 — Phase-Flags aktualisieren**
Nach jeder abgeschlossenen Phase das entsprechende Flag auf `true` setzen:
```sql
UPDATE iris_projekte SET
  phase1_dokumente_extrahiert = true,  -- nach Phase 1
  phase2_co2_validiert = true,         -- nach Phase 2
  phase3_vsme_status_ermittelt = true, -- nach Phase 3
  phase4_recherche_durchgefuehrt = true, -- nach Phase 4
  phase5_interview_verarbeitet = true, -- nach Phase 5
  daten_vollstaendigkeit_prozent = [zahl]
WHERE id = '[projekt_id]';
```

Nach erfolgreichem Speichern bestätigen:
> "Daten für [Firma] in Supabase gespeichert. Kunden-ID: [uuid], Projekt-ID: [uuid], Kontext-Version: [N]."

Falls Supabase nicht verfügbar oder kein MCP-Zugriff: iris_context.json lokal als Datei
`[FIRMA]_iris_context_v[N]_[DATUM].json` speichern und User auf manuelle Supabase-Speicherung hinweisen.

### 6d: Checkpoint — HARD STOP

Zeige den Datenstatus-Report und stelle explizit die Frage:

> "Datenstatus: [bereit/machbar/lückenhaft].
>
> Optionen:
> **A)** iris_context.json finalisieren — IRIS-Analyse kann starten
> **B)** Zuerst [fehlende Daten] nachliefern
> **C)** Recherche vertiefen für [Thema]
>
> Was möchtest du tun?"

Erst nach expliziter User-Bestätigung:
- `bereit_fuer_iris_analyse: true` setzen
- iris_context.json finalisieren (und in Supabase versionieren, falls 6c noch nicht geschehen)
- Status in `iris_projekte` auf `'analyse_bereit'` aktualisieren
- Zusammenfassung an User ausgeben

---

## Qualitätsprinzipien

1. **Null Halluzinationen:** Jeder Datenpunkt hat eine Quelle. Keine Quelle → `null`.
2. **Plausibilität vor Übernahme:** Offensichtliche Fehler sofort ansprechen.
3. **Quellen immer mit URL:** Recherche-Ergebnisse ohne URL kommen nicht rein.
4. **Adaptivität:** Mit dem arbeiten was da ist. Lieber ehrliche Lücken als gefüllte Fantasie.
5. **Konflikte transparent machen:** Bei widersprüchlichen Quellen nie selbst entscheiden.
6. **Einheitenkonsistenz:** EUR, kWh, kg CO2e, m³, Anzahl, % -- nie mischen.

---

## Verbindung zu nachgelagerten Skills

Die `iris_context.json` wird konsumiert von:
- **iris-analyse** (Skill 2): Generiert den IRIS-Bericht Kapitel für Kapitel
- **iris-docx** (Skill 3): Baut das finale Word-Dokument

Sie kann auch als Input dienen für:
- **wesentlichkeitsanalyse**: Nutzt Firmen-/Branchendaten und Stakeholder-Scores
- **nachhaltigkeitsbericht-vsme-input**: Nutzt VSME-Daten und CO2-Werte

Daher ist die Datenqualität hier entscheidend -- Fehler in Phase 1 propagieren durch
die gesamte Pipeline.
