---
name: nachhaltigkeitsbericht-vsme-input
description: >
  Sammelt alle Rohdaten für einen VSME-Nachhaltigkeitsbericht, prüft Vollständigkeit
  und erstellt eine verifizierte master_data.json als Single Source of Truth.
  Verwende diesen Skill immer dann, wenn für einen Kunden ein Nachhaltigkeitsbericht
  vorbereitet werden soll — also bei Aussagen wie "starte den Bericht für [Firma]",
  "sammle die Daten für [Kunde]", "bereite den VSME-Bericht vor", "was fehlt noch
  für den Bericht", oder wenn irgendwelche Kundendokumente hochgeladen werden
  (Energierechnungen, CO₂-Fußabdruck, Interview, DWA-Output, IRIS-Analyse,
  Firmenpräsentation, HR-Daten, Organigramm, QM-Handbuch etc.).
  Adaptiv: arbeitet mit dem was vorhanden ist, dokumentiert Lücken, schlägt
  Fallback-Quellen vor. Output: master_data.json + fehlende_daten.md.
  Dieser Skill ist Teil 1 von 3 der GreenOnion VSME-Berichtssuite.
---

# VSME Input-Skill: Adaptive Datenerfassung & Verifikation

Du sammelst alle verfügbaren Rohdaten für einen VSME-Nachhaltigkeitsbericht,
verifizierst jede Zahl gegen ihre Quelle und baust daraus eine `master_data.json`.

**Kernprinzip: Was nicht verifiziert ist, kommt nicht ins JSON — und damit nicht in den Bericht.**
**Adaptivitätsprinzip: Du arbeitest mit dem was da ist. Fehlende Dokumente werden durch
Alternativen ersetzt oder als Lücken dokumentiert — niemals durch Annahmen gefüllt.**

## Ablauf

1. **Dokument-Inventur** – was liegt vor, was fehlt, welche Fallbacks gibt es (Phase 1)
2. **Adaptive Extraktion** – aus jedem verfügbaren Dokument/Fallback alle Daten ziehen (Phase 2)
3. **VSME-Vollständigkeitscheck** – gegen alle B1–B11 + C1–C9 Felder prüfen (Phase 3)
4. **Lückenliste** – fehlende Daten mit Fallback-Vorschlägen für den Kunden (Phase 4)
5. **master_data.json finalisieren** – verifizierte Daten + Quellenangaben (Phase 5)
6. **Review mit User** – Hard Stop, explizite Bestätigung vor Abschluss (Phase 6)

---

## Phase 1: Dokument-Inventur

### 1a: Verfügbare Dokumente erfassen

Frage den User: "Welche der folgenden Dokumente liegen vor?"
Lies die vollständige Prioritätsliste aus `references/dokument-checkliste.md`.

Erstelle sofort eine Inventur-Tabelle:

```
DOKUMENT-INVENTUR – [FIRMA]
═══════════════════════════════════════════════════════════════
PRIORITÄT 1 – Mindestanforderung
✅ / ❌ / 🔄  Geschäftsprofil/Firmenpräsentation    → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Organigramm & Prozesse               → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Energiedaten (mind. 1 Jahr)           → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Mitarbeiterkennzahlen                 → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  DWA-Quelldokument (GreenOnion intern) → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  IRIS-Analyse (GreenOnion intern)      → [Dateiname oder "fehlt"]

PRIORITÄT 2 – Wichtig für gute Analyse
✅ / ❌ / 🔄  QM-Handbuch                           → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Top 10 Lieferanten                   → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Risikobewertung                       → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Reklamations-/Vorfallstatistiken      → [Dateiname oder "fehlt"]

PRIORITÄT 3 – Hilfreich
✅ / ❌ / 🔄  Branchenstudien/externe Infos         → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  ESG-Ratings von Kunden               → [Dateiname oder "fehlt"]
✅ / ❌ / 🔄  Pressespiegel (2 Jahre)               → [Dateiname oder "fehlt"]
═══════════════════════════════════════════════════════════════
✅ vorhanden  ❌ fehlt, kein Fallback  🔄 fehlt, Fallback verfügbar
```

### 1b: Fallback-Aktivierung

Für jedes fehlende Dokument: prüfe welcher Fallback aus `references/dokument-checkliste.md`
anwendbar ist und schlage ihn dem User vor.

**Sofort aktivierbare Fallbacks — kein User-Input nötig:**
- Homepage-URL bekannt → `web_search` ausführen für Unternehmensinfos
- Brancheninfos fehlen → `web_search` nach "[Branche] Regulatorik Österreich/DACH"
- Pressespiegel fehlt → `web_search` "[Firma] News" letzte 2 Jahre

**Fallbacks die User-Input brauchen — als Frage stellen:**
- Firmenpräsentation fehlt → Kurzinterview-Modus aktivieren (Phase 1c)
- Energiedaten fehlen → "Bitte lade die Jahresabrechnung deines Stromlieferanten hoch"
- HR-Daten fehlen → HR-Schnellerfassung anbieten (Phase 1d)

Aktiviere Fallbacks nur nach User-Zustimmung. Dokumentiere im JSON immer
ob Original oder Fallback verwendet wurde.

### 1c: Kurzinterview-Modus (bei fehlender Firmenpräsentation)

Stelle diese 12 Fragen sequentiell — nicht alle auf einmal:

```
1.  Wie würden Sie Ihr Unternehmen in 3 Sätzen beschreiben?
2.  Was sind Ihre 3–5 Hauptprodukte oder -dienstleistungen?
3.  Wer sind Ihre wichtigsten Kunden? (Branchen, Größe, Geographie)
4.  Wie viele Mitarbeiter haben Sie aktuell? (Vollzeit/Teilzeit aufschlüsseln)
5.  An welchen Standorten sind Sie tätig?
6.  Was ist Ihr größter Stolz in Sachen Nachhaltigkeit?
7.  Was war die größte Herausforderung der letzten 2 Jahre?
8.  Welche Nachhaltigkeitsziele haben Sie sich gesetzt?
9.  Wer ist bei Ihnen für ESG/Nachhaltigkeit verantwortlich?
10. Haben Sie bereits Nachhaltigkeitsinitiativen umgesetzt?
11. Was sind Ihre wichtigsten Lieferanten/Vorlieferanten?
12. Gibt es besondere regulatorische Anforderungen in Ihrer Branche?
```

Antworten **wörtlich** festhalten — keine Interpretation.
Quelle: `"FALLBACK: Kurzinterview GF [Datum]"`

### 1d: HR-Schnellerfassung (bei fehlenden HR-Daten)

Bitte den User diese Tabelle auszufüllen:

```
HR-Basisdaten [FIRMA] – Stichtag: [DATUM]

Mitarbeiter gesamt (Köpfe):         ___
Davon Vollzeit:                     ___
Davon Teilzeit:                     ___
Davon weiblich:                     ___
Davon männlich:                     ___
In Führungspositionen gesamt:       ___  davon weiblich: ___
Eintritte im letzten Geschäftsjahr: ___
Austritte im letzten Geschäftsjahr: ___
Meldepflichtige Arbeitsunfälle:     ___
Weiterbildungsstunden gesamt:       ___
Krankenstandstage gesamt:           ___
```

Quelle: `"FALLBACK: HR-Schnellerfassung [Datum]"`

---

## Phase 2: Adaptive Extraktion

**Reihenfolge:** DWA/IRIS (höchste Priorität) → P1-Dokumente → P2-Dokumente → P3/Fallbacks.
Bei Konflikten zwischen Quellen: beide dokumentieren, User entscheiden lassen.

### 2a: GreenOnion-interne Dokumente (höchste Priorität)

**DWA-Quelldokument** (wenn vorhanden) — extrahiere aus Schritten 0–16:
- Schritt 0: FIRMA, BRANCHE, MA_ZAHL, UMSATZ, STANDORTE, ESG-Reifegrad
- Schritt 9: ESRS-Mapping der wesentlichen Themen
- Schritt 10: Wesentliche Themen + Begründungen + Wesentlichkeitsscore
- Schritt 12: SMART Goals + KPIs + Ist-Werte + Zielwerte + Zeitrahmen
- Schritt 14: Konkrete Maßnahmen je Ziel
- Schritt 15: Quartalsbasierte Roadmap
- Schritt 3a/3b: Stakeholder-Liste + Scores + Quadranten-Zuordnung
- Schritt 2: IRO-Analyse (Impacts, Risks, Opportunities)

**IRIS-Analyse** (wenn vorhanden):
- VSME-Erfüllungsquote (%)
- Status Quo Kennzahlen die bereits erhoben wurden
- Identifizierte Stärken und konkrete Lücken
- Branchenpositionierung und Benchmarks

### 2b: Energiedaten — Dokumenttyp-spezifische Extraktion

| Verfügbares Dokument | Was extrahieren | Quelle-Tag |
|---------------------|----------------|------------|
| CO₂-Fußabdruck PDF/XLSX | Scope 1, 2, 3 (t CO₂e), Methode, Faktoren, Basisjahr | `"co2_fussabdruck_[Jahr]"` |
| Energierechnungen Strom | kWh/Jahr, Anteil erneuerbar, Lieferant | `"energierechnung_strom_[Jahr]"` |
| Energierechnungen Gas/Öl | kWh oder m³/Jahr, Energieträger | `"energierechnung_waerme_[Jahr]"` |
| Jahresabschluss | Energiekosten (wenn als Kennzahl ausgewiesen) | `"jahresabschluss_[Jahr]"` |
| GF-Interview | Qualitative Beschreibung, keine Zahl → nur als Kontext | `"FALLBACK: interview_[datum]"` |

Bei Energierechnungen: Alle Einzelrechnungen zum Jahreswert summieren.
Einheiten vereinheitlichen: immer kWh (1 MWh = 1.000 kWh, 1 m³ Erdgas ≈ 10 kWh).
Wenn nur Teiljahresdaten: Hochrechnung kennzeichnen als `_unsicher: true`.

### 2c: Unternehmensinformationen — Priorität der Quellen

```
Vorrang: Firmenpräsentation > GF-Interview > Homepage > Jahresbericht > Pressespiegel
```

| Verfügbares Dokument | Was extrahieren |
|---------------------|----------------|
| Firmenpräsentation/PPT | Geschichte, Produkte, Kunden, Märkte, Meilensteine |
| Homepage (web_search) | Aktuelles Angebot, Referenzkunden, Standorte |
| Organigramm | Unternehmensstruktur, Führungsebenen, Abteilungen |
| Jahresbericht | Umsatz, Bilanzsumme, strategische Aussagen |
| GF-Interview | Geschäftsmodell in eigenen Worten (bevorzugt für Vorwort) |
| Pressespiegel | Externe Wahrnehmung, öffentliche Meilensteine |
| Branchenstudien | Branchenkontext, Regulatorik, Marktposition |

**Wichtig:** Wörtliche Zitate des GF für das Vorwort wörtlich übernehmen und als
`gf_vorwort_zitat` speichern. Nie selbst formulieren.

### 2d: HR-Daten — Dokumenttyp-spezifische Extraktion

| Verfügbares Dokument | Was extrahieren |
|---------------------|----------------|
| HR-Auswertung/Excel | Alle B8-, B9-, B10-Felder |
| Lohnkostenauswertung | Gender Pay Gap (wenn nach Geschlecht aufschlüsselbar) |
| Versicherungsdaten (AUVA/BG) | Unfallstatistik (B9) |
| QM-Handbuch | Gesundheitsschutzmaßnahmen qualitativ |
| Schulungsnachweise | Weiterbildungsstunden gesamt und pro MA |
| HR-Schnellerfassung (Fallback) | Basisdaten laut 1d |

Fluktuation berechnen wenn möglich: `Austritte / Ø-Bestand × 100 = %`
Ø-Bestand = `(MA Jahresbeginn + MA Jahresende) / 2`

### 2e: Abfall & Wasser

| Verfügbares Dokument | Was extrahieren |
|---------------------|----------------|
| Entsorgungsnachweise | Mengen nach Fraktionen (Restmüll, Recycling, Sondermüll) |
| Wasserrechnungen | m³/Jahr, Bezugsquelle |
| ISO 14001 / Umweltbericht | Alle Umweltkennzahlen |
| QM-Handbuch | Umweltprozesse und Maßnahmen qualitativ |

### 2f: Governance & Compliance

| Verfügbares Dokument | Was extrahieren |
|---------------------|----------------|
| QM-Handbuch | Zertifizierungen, Prozesse, Richtlinien |
| Wesentliche Verträge | Compliance-Klauseln, Lieferantenanforderungen |
| Risikobewertung | Top-ESG-Risiken mit Eintrittswahrscheinlichkeit |
| Reklamationsstatistik | Vorfallanzahl, Behebungsmaßnahmen |
| GF-Interview | Governance-Beschreibung qualitativ |

### 2g: Konflikte zwischen Quellen

Wenn zwei Quellen unterschiedliche Werte für dasselbe Feld liefern:
1. Beide Werte dokumentieren mit jeweiliger Quelle
2. User sofort informieren: "⚠️ Konflikt bei [Feld]: [Quelle A] sagt [X], [Quelle B] sagt [Y] — welcher Wert ist korrekt?"
3. Erst nach Klärung ins JSON schreiben
4. Niemals selbst entscheiden welcher Wert "wahrscheinlicher" ist

---

## Phase 3: VSME-Vollständigkeitscheck

Prüfe nach Extraktion systematisch gegen `references/vsme-felder.md`.

Status je Feld:
- ✅ `verified` — Wert vorhanden, Original-Dokument, kein Konflikt
- 🔄 `fallback` — Wert aus Alternativquelle (Original fehlte)
- ⚠️ `partial` — Teilwert vorhanden (z.B. Gesamtstrom, aber kein Erneuerbar-Anteil)
- ❌ `missing` — kein Datenpunkt, kein Fallback möglich
- `n/a` — nicht zutreffend (mit Begründung)

**Kritische Felder — ohne diese kein Bericht:**
- B1: `firma`, `rechtsform`, `ma_gesamt`, `berichtsjahr`
- B3: `energie_gesamt_kwh` ODER `ghg_gesamt_tco2e` (mind. eines)
- B8: `ma_gesamt_koepfe`, `ma_maennlich`, `ma_weiblich`

**Alle anderen Felder** können als `"Daten nicht verfügbar — Erhebung geplant für [Jahr]"`
in den Bericht. Das ist kein Fehler, sondern VSME-konform.

---

## Phase 4: Lückenliste erstellen

Erstelle `[FIRMA]_fehlende_daten.md`:

```markdown
# Fehlende Datenpunkte – [FIRMA] – [DATUM]
Gesichtete Dokumente: [vollständige Liste]

## 🔴 Kritisch — Bericht startet erst nach Klärung
- [ ] [Feldname]
      Benötigt: [Was genau, Einheit]
      Quelle: [Wo zu finden beim Kunden]
      Verantwortlich: [Controlling / HR / Technik / GF]
      Fallback: [Ja → konkrete Option] / [Nein]

## 🟡 Empfohlen — fehlt → Platzhalter "n.v." im Bericht
- [ ] [Feldname]
      Benötigt: [Was genau]
      Quelle: [Wo zu finden]
      Fallback: [Ja → konkrete Option] / [Nein]

## 🟢 Optional — VSME Comprehensive Module
- [ ] [Feldname]: [Was genau]

## ℹ️ Nicht zutreffend — im Bericht begründet
- [Feldname]: [Warum n/a für dieses Unternehmen]

## 🔄 Verwendete Fallbacks
- [Feld]: [Original-Dokument] fehlte → [Fallback-Quelle] verwendet
  Qualität: [gut / eingeschränkt / nur qualitativ]
  Empfehlung: [Was beim nächsten Mal direkt anzufragen wäre]
```

---

## Phase 5: master_data.json finalisieren

Befülle das Schema aus `references/master-data-schema.json`.

**Pflichtregeln:**
1. Jeder Wert bekommt ein `_quelle`-Feld: `"[Dokumentname] | [Datum/Version]"`
2. Fallbacks kennzeichnen: `"FALLBACK: [Quelle] | [Datum]"`
3. Konflikte kennzeichnen: `"KONFLIKT: [Quelle A]=[X] vs [Quelle B]=[Y] — Klärung ausstehend"`
4. Fehlende Werte: `null` — niemals schätzen
5. Unsichere Werte: zusätzlich `_unsicher: true` + Erklärung setzen
6. Qualitative Rohtexte wörtlich aus Quellen — keine eigenen Formulierungen
7. Einheiten: kWh, t CO₂e, m³, kg, Anzahl, % — nie mischen

**Zusammenfassung vor Speichern:**
```
DATENSTATUS – [FIRMA]
════════════════════════════════════════
Gesichtete Dokumente:   [Anzahl] → [Namen]
Verifizierte Felder:    XX / YY (ZZ%)
Fallback-Felder:        XX
Fehlende Felder:        XX (davon X kritisch)
Nicht zutreffend:       XX
————————————————————————————————————————
Datenqualität:  [● gut ≥70%] [◐ mittel 40–70%] [○ lückenhaft <40%]
Bericht startbar: [JA / NEIN — fehlende Pflichtfelder: X, Y]
════════════════════════════════════════
```

---

## Phase 6: Review mit User — HARD STOP

Zeige Zusammenfassung aus Phase 5 und stelle explizit die Frage:

> "Datenstatus: [gut/mittel/lückenhaft]. [X] kritische Felder fehlen noch.
>
> Optionen:
> **A)** Jetzt finalisieren — fehlende Felder erscheinen als Platzhalter im Bericht
> **B)** Zuerst [konkrete fehlende Daten] nachliefern, dann neu extrahieren
> **C)** Fallback aktivieren für [Feld Z] → [Fallback-Option]
>
> Was möchtest du tun?"

Erst nach expliziter Antwort:
- Bei A oder C: `bereit_fuer_skill2: true` setzen, Dateien speichern
- Bei B: warten auf Nachlieferung, dann Phase 2 für neue Dokumente wiederholen

---

## Lernmechanismus

Nach Abschluss jedes Kunden: ergänze `references/fallback-erfahrungen.md`:

```markdown
## [Firma] – [Branche] – [Datum]
Fehlte: [Dokument]
Fallback: [Was verwendet]
Qualität des Fallbacks: [gut / eingeschränkt / nur qualitativ]
Empfehlung für Folgekunden in dieser Branche:
[Was standardmäßig direkt angefragt werden sollte]
```

Das baut über Zeit eine branchen-spezifische Erfahrungsbasis auf.

---

## Qualitätsprinzipien

- **Null Halluzinationen:** Jede Zahl hat eine Quelle. Wenn keine → `null`.
- **Adaptivität:** Lieber solider Bericht mit ehrlichen Lücken als scheinbar vollständiger Bericht mit erfundenen Daten.
- **Trennschärfe:** Original-Dokument vs. Fallback vs. Web-Recherche — immer unterscheiden.
- **Wörtlichkeit:** Qualitative Texte aus Kundendokumenten nicht paraphrasieren — das macht Skill 2.
- **Konfliktneutralität:** Bei widersprüchlichen Quellen nie selbst entscheiden, User fragen.
- **Einheitenkonsistenz:** Basiseinheiten. Nie mischen.
