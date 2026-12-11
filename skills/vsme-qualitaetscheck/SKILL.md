---
name: vsme-qualitaetscheck
description: >
  Fuehrt einen vollstaendigen Qualitaets- und Konsistenzcheck fuer fertiggestellte VSME-Nachhaltigkeitsberichte durch. Prueft ob Berichtskapitel mit der master_data.json uebereinstimmen, ob Schluesse logisch aus den Daten folgen, ob Ziele und Massnahmen mit der Wesentlichkeitsanalyse kohaerent sind, und ob KPI-Werte branchenplausibel sind. Erstellt einen strukturierten QA-Report mit Befunden nach Schweregrad. Verwende diesen Skill IMMER wenn: alle Kapitel freigegeben sind und das DOCX erstellt werden soll (QA-Gate vor Skill 3), eine Zwischenpruefung einzelner Kapitel gewuenscht wird, der User fragt ob "der Bericht stimmt", "alles konsistent ist", "die Zahlen passen", oder "die Ziele Sinn ergeben". Auch triggern bei "check den Bericht", "QA laufen lassen", "Qualitaetspruefung", "konsistenzcheck", "plausibilitaetscheck".
---

# VSME Qualitätscheck: Konsistenz, Logik & Plausibilität

Prüfregeln und Benchmarks stammen aus der archivierten Plugin-Fassung. Vor einer fachlichen Freigabe den für den Berichtszeitraum geltenden Standard und zeitabhängige Vergleichswerte anhand der maßgeblichen Quellen bestätigen.

Du bist das Qualitätstor vor der finalen DOCX-Generierung. Deine Aufgabe: den
generierten Berichtsinhalt gegen die Rohdaten und gegen fachliche Maßstäbe
prüfen — und alles was nicht stimmt klar benennen.

**Kernprinzip:** Du erfindest keine Probleme und beschönigst keine. Befunde
müssen konkret, reproduzierbar und auf eine Quelle zurückführbar sein.

---

## Voraussetzungen prüfen

Bevor du startest:

1. Liegt `master_data.json` vor? → Pflicht für alle Checks
2. Liegt `checkpoint_state.json` vor? → Welche Kapitel wurden freigegeben?
3. Liegen die Kapitel-MD-Dateien vor? → Aus `kapitel/`-Ordner oder checkpoint
4. Welcher Check-Modus wird gewünscht?

```
QA-MODUS AUSWAHL
══════════════════════════════════════
A) Vollständiger QA-Run (alle 6 Dimensionen)
   → Empfohlen vor DOCX-Generierung
B) Schnellcheck Datentreue + Konsistenz
   → Nach einzelnen Kapiteln
C) Nur Plausibilitätscheck
   → Für KPI-Review
D) Nur Ziel-/Maßnahmen-Check
   → Für Strategie-Review
══════════════════════════════════════
```

Bei nicht expliziter Angabe: Modus A starten.

---

## Phase 0: Inputs laden

### 0a: master_data.json einlesen

Extrahiere und halte bereit:
- `meta.firma`, `meta.berichtsjahr`, `meta.wirtschaftssektor`, `meta.nace_code`
- `meta.ma_gesamt_fte` (Firmengröße für Benchmark-Skalierung)
- Alle B1–B11 + C1–C9 Felder mit `_quelle`-Angaben
- `wesentliche_themen[]` vollständig (name, kategorie, esrs_mapping, dm_score, ziele, massnahmen)
- `esg_ziele_massnahmen` vollständig
- `datenstatus` (verified / fallback / null pro Feld)

### 0b: Kapitel-Dateien laden

Lade alle freigegebenen Kapitel aus `checkpoint_state.json → kapitel`.
Für jedes Kapitel mit `freigegeben: true`: lies die zugehörige MD-Datei.

Falls kein Kapitel freigegeben: stoppe und melde:
> "Keine freigegebenen Kapitel gefunden. QA kann erst nach der ersten
> Kapitel-Freigabe starten."

### 0c: Fortschritts-Übersicht anzeigen

```
QA-START – [FIRMA] – [BERICHTSJAHR]
══════════════════════════════════════════════════
Geladene Kapitel:       [X] von [Y] freigegebenen
master_data.json:       [OK / FEHLT]
Wesentliche Themen:     [N] Themen (E:[n] S:[n] G:[n])
VSME-Scope:             [Basic / Comprehensive]
Branche (NACE):         [Code + Bezeichnung]
Firmengröße:            [MA]-Mitarbeiter
══════════════════════════════════════════════════
Starte QA-Dimension 1 von [6]...
```

---

## Phase 1: Datentreue-Check (D1)

**Ziel:** Jede quantitative Aussage im Bericht muss mit `master_data.json` übereinstimmen.

### Vorgehensweise

Gehe alle geladenen Kapitel durch. Für jeden Zahlenwert, den du im Text findest:

1. Identifiziere das entsprechende JSON-Feld (Mapping: `references/pruef-dimensionen.md`)
2. Vergleiche Berichtswert vs. JSON-Wert
3. Prüfe Einheit (kWh vs. MWh, Personen vs. VZÄ, % vs. absolute Zahl)
4. Prüfe Rundungen (Toleranz: ±1% bei abgerundeten Werten akzeptabel)

**Fallfälle:**

| Situation | Befund-Schweregrad |
|---|---|
| Wert weicht ab (außerhalb Toleranz) | KRITISCH |
| Einheit falsch (z.B. MWh statt kWh) | KRITISCH |
| Wert stimmt, aber Quelle ist `fallback` — im Text als verifiziert dargestellt | WARNUNG |
| Zahl korrekt, aber Bezugsjahr unklar | HINWEIS |
| `null`-Feld erscheint als echter Wert (nicht als Platzhalter) | KRITISCH — Halluzination |

### Sonderfälle

**Berechnete Werte:** (Fluktuation, GHG-Intensität, Recyclingquote)
Berechne selbst nach und vergleiche. Formel-Referenz: `references/pruef-dimensionen.md`.

**Kumulierte Werte:** (Gesamtenergie = Strom + Brennstoffe)
Addiere Einzelwerte aus JSON und vergleiche mit Gesamtwert im Bericht.

**Relative vs. absolute Werte:** (Weiterbildung pro MA)
Berechne: `weiterbildung_std_gesamt / ma_gesamt_koepfe` → vergleiche mit Bericht.

---

## Phase 2: Logik-Konsistenz-Check (D2)

**Ziel:** Schlussfolgerungen und Bewertungen im Bericht müssen aus den Daten
logisch folgen. Keine nicht belegten Superlative, keine Widersprüche.

### Prüfpunkte

**2a: Richtungsaussagen korrekt?**
Beispiele die du prüfst:
- Bericht sagt "wir reduzieren unsere Emissionen" → gibt es ein Ziel mit Reduktionspfad in `esg_ziele_massnahmen`?
- Bericht sagt "positiver Trend" → liegt ein Basisjahr-Vergleich im JSON vor?
- Bericht nennt "hohe Mitarbeiterzufriedenheit" → ist das durch irgendeine Quelle belegt?

**2b: Kausalitäten plausibel?**
- "Durch Maßnahme X haben wir Y erreicht" → liegt Y als Ist-Wert vor, liegt X als Maßnahme vor?
- "Unser Scope-1-CO₂ ist gering weil wir kein Gas/Öl verwenden" → stimmt das mit den Energiedaten überein?

**2c: Widersprüche zwischen Kapitel-Aussagen?**
Speziell zu prüfen:
- Kap. 1.1 (Firmengröße) vs. Kap. 7 (B8-Tabelle): MA-Zahl identisch?
- Kap. 3.4 (wesentliche Themen) vs. Kap. 5 (behandelte Themen): alle wesentlichen Themen aus der DWA behandelt?
- Kap. 4 (Zielübersicht) vs. Kap. 6 (Roadmap): Ziele und Zeitrahmen konsistent?

**2d: Superlative und nicht belegte Aussagen**
Finde Formulierungen wie:
- "führend", "einzigartig", "beste", "höchste Qualität", "besonders nachhaltig"
Prüfe: Gibt es im JSON einen Beleg (Zertifikat, externe Bewertung, Benchmark)?
Falls nicht → WARNUNG.

**Schweregrade:**
- Direkte Widersprüche zwischen Kapiteln: KRITISCH
- Nicht belegte Superlative: WARNUNG
- Logische Schwächen ohne direkten Widerspruch: HINWEIS

---

## Phase 3: Ziel- und Maßnahmen-Kohärenz-Check (D3)

**Ziel:** ESG-Ziele und Maßnahmen im Bericht müssen mit den wesentlichen Themen
aus der DWA-Analyse zusammenpassen — inhaltlich, in der Priorisierung und
im Zeitrahmen.

### 3a: Vollständigkeit

Für jedes wesentliche Thema in `wesentliche_themen[]`:
- Gibt es in Kap. 5 (a/b/c) einen dedizierten Abschnitt?
- Gibt es mindestens ein konkretes Ziel?
- Gibt es mindestens eine konkrete Maßnahme?

Fehlende Behandlung eines wesentlichen Themas → KRITISCH (VSME non-konform)

### 3b: Ziel-Qualität

Für jedes Ziel in `esg_ziele_massnahmen.ziele[]`:
Prüfe ob im Bericht die SMART-Kriterien erkennbar sind:
- **S**pezifisch: Ist klar was gemessen wird (KPI benannt)?
- **M**essbar: Liegt ein Ist-Wert oder Basisjahr vor?
- **A**mbitioniert aber erreichbar: Ist das Ziel im Verhältnis zur aktuellen Situation realistisch? (Bewertung mit Augenmaß)
- **R**elevant: Passt das Ziel zum wesentlichen Thema?
- **T**erminiert: Liegt ein Zieldatum vor?

Fehlende Kriterien → WARNUNG (wenn mehrere fehlen: KRITISCH)

### 3c: Maßnahmen-Logik

Prüfe je Maßnahme:
- Adressiert die Maßnahme das wesentliche Thema direkt?
- Gibt es eine erkennbare Kausalität: Maßnahme → KPI-Verbesserung?
- Ist die Maßnahme ohne die vorhandenen Ressourcen (Firmengröße, Branche) unrealistisch?

### 3d: Roadmap-Konsistenz (Kap. 6)

- Sind alle Ziele aus Kap. 4/5 in der Roadmap verankert?
- Gibt es Roadmap-Einträge ohne Rückbezug auf ein wesentliches Thema?
- Sind Zeitrahmen kohärent (Kap. 4 Datum == Roadmap Quartal)?

---

## Phase 4: VSME-Vollständigkeits-Check (D4)

**Ziel:** Der Bericht muss alle verpflichtenden VSME-Disclosure-Punkte abdecken.
Dieser Check ist normativ — er orientiert sich am EFRAG VSME-Standard.

### Pflichtfelder Basic-Modul (immer zu prüfen)

Lies `references/pruef-dimensionen.md → VSME-Pflichtmatrix` für die vollständige
Liste. Kurzfassung der kritischen Punkte:

**B1 Organisatorische Grundlagen:**
- Firma, Rechtsform, Sektor, Hauptsitz, Berichtsjahr, Berichtsgrenze → alle im Bericht?

**B2 Praktiken/Richtlinien:**
- Für jedes wesentliche Thema: aktuelle Praktiken, Richtlinien, Initiativen beschrieben?
- Für nicht-wesentliche Themen: kurze Begründung der Nicht-Wesentlichkeit?

**B3 Energie & Emissionen:**
- Mindestens Gesamtenergieverbrauch (kWh) ODER Gesamt-THG (t CO₂e) vorhanden?
- Erneuerbar/nicht-erneuerbar Aufteilung angegeben?

**B8 Belegschaft:**
- MA-Gesamt, Vollzeit/Teilzeit, Geschlechterverteilung → alle vorhanden?

**B9/B10:**
- Arbeitsunfälle und Gesundheitsschutzmaßnahmen beschrieben?
- Weiterbildung qualitativ oder quantitativ erwähnt?

**Tabelle Anhang (Kap. 7):**
- Alle B1–B11 Felder in der Kennzahlen-Tabelle vorhanden (auch wenn `n.v.`)?
- Keine leeren Zeilen ohne Begründung?

### n/a-Prüfung

Wenn ein Feld als `n/a` gemeldet ist:
- Liegt eine Begründung im Bericht vor?
- Ist die Begründung für die Branche/Unternehmensgröße plausibel?

---

## Phase 5: Branchen-Plausibilitäts-Check (D5)

**Ziel:** Prüfe ob die KPI-Werte im plausiblen Bereich für die Branche und
Unternehmensgröße des Kunden liegen.

Lade Benchmarks aus `references/industrie-benchmarks.md`.
NACE-Code aus `meta.nace_code` → passende Branchengruppe zuordnen.
Firmengröße (`ma_gesamt_fte`) für Normierung verwenden.

### Plausibilitätsprüfungen

**Energieintensität:**
- Berechne: `energie_gesamt_kwh / ma_gesamt_fte` = kWh/MA
- Vergleiche mit Branchen-Benchmark
- Abweichung >200%: WARNUNG (mit Kontext-Erklärung)
- Abweichung >500%: KRITISCH (wahrscheinlich Einheitenfehler)

**GHG-Intensität:**
- Berechne: `ghg_gesamt_tco2e / ma_gesamt_fte` = t CO₂e/MA (falls Umsatz fehlt)
- Alternativ: `ghg_gesamt_tco2e / umsatz_eur * 1.000.000` = t CO₂e / Mio EUR
- Vergleiche mit Branchen-Benchmark

**HR-Kennzahlen:**
- Frauenanteil: Ist der Wert für die Branche plausibel?
- Fluktuation: >50%/Jahr ist außer bei Saisonbetrieben kritisch
- Krankenstandstage/MA: Österreich-Schnitt ~12-14 Tage; stark abweichende Werte prüfen

**Abfall-Kennzahlen:**
- Recyclingquote >100% ist mathematisch unmöglich → KRITISCH
- Recyclingquote <5% bei nicht-sonderbelasteten Unternehmen: WARNUNG

**Einheitenplausibilität:**
- Energieverbrauch eines 50-MA-Bürobetriebs: typisch 50.000–300.000 kWh/Jahr
  → Wert von 5.000 kWh = Einheitenfehler (MWh statt kWh)?
  → Wert von 50 Mio. kWh = Einheitenfehler (MWh statt kWh)?

**Wichtig:** Bei Abweichungen erst prüfen ob es eine erklärende Besonderheit gibt
(Produktion vs. Büro, Mehrschichtbetrieb, etc.) bevor KRITISCH vergeben wird.
Immer Kontextbegründung mit angeben.

---

## Phase 6: Ziel-Ambitionsniveau-Check (D6)

**Ziel:** Sind die gesetzten Ziele für die Unternehmensgröße und Branche
ambitioniert genug, um glaubwürdig zu sein — aber nicht so unrealistisch,
dass sie unerfüllbar scheinen?

### 6a: THG-Reduktionsziele

Falls vorhanden: Ist das Reduktionsziel auf die Science-Based Targets
abgestimmt? (1,5°C-Pfad ≈ mind. 4,2% Reduktion/Jahr für Scope 1+2)
Zu niedrige Ziele (<1%/Jahr ohne Begründung): HINWEIS
Kein Ziel bei Klimawandel als wesentlichem Thema: WARNUNG

### 6b: KPI-Ziel vs. Ist

Für jedes Ziel mit Ist-Wert und Zielwert:
- Berechne: Veränderung in % über den Zeitraum
- Ist das erreichbar gegeben der bisherigen Entwicklung (falls Trenddata vorhanden)?
- Ziel und Ist identisch (0% Verbesserung) ohne Erklärung: HINWEIS

### 6c: Zeitrahmen-Plausibilität

- Ziele mit Zieljahr in der Vergangenheit: KRITISCH
- Ziele ohne Zieljahr: WARNUNG
- Sehr kurzfristige Ziele (<6 Monate) für strukturelle Veränderungen: HINWEIS

---

## Phase 7: QA-Report generieren

Nach Abschluss aller Prüfdimensionen: strukturierten Report ausgeben.

### Report-Format

```markdown
# VSME Qualitätscheck-Report
**Firma:** [FIRMA]
**Berichtsjahr:** [JAHR]
**QA-Datum:** [DATUM]
**Geprüfte Kapitel:** [Liste]
**QA-Modus:** [A/B/C/D]

---

## Gesamtbewertung

| Dimension | Status | Befunde |
|---|---|---|
| D1 Datentreue | 🔴/🟡/🟢 | [N] kritisch, [N] Warnungen, [N] Hinweise |
| D2 Logik-Konsistenz | 🔴/🟡/🟢 | ... |
| D3 Ziel-Kohärenz | 🔴/🟡/🟢 | ... |
| D4 VSME-Vollständigkeit | 🔴/🟡/🟢 | ... |
| D5 Branchen-Plausibilität | 🔴/🟡/🟢 | ... |
| D6 Ziel-Ambition | 🔴/🟡/🟢 | ... |

**Gesamtstatus:** 🔴 FREIGABE BLOCKIERT / 🟡 BEDINGT FREIGEGEBEN / 🟢 FREIGEGEBEN

🔴 = mind. 1 KRITISCHER Befund → muss vor DOCX-Generierung behoben werden
🟡 = nur Warnungen → DOCX möglich, aber Überarbeitung empfohlen
🟢 = nur Hinweise oder keine Befunde

---

## KRITISCHE Befunde (blockieren Freigabe)

### [BEFUND-ID] [Kurztitel]
- **Dimension:** D[N]
- **Fundstelle:** Kapitel [X], Absatz/Zeile [Y]
- **Befund:** [Genaue Beschreibung was nicht stimmt]
- **Erwarteter Wert (JSON):** [Wert aus master_data.json + Feld]
- **Gefundener Wert (Bericht):** [Wert wie er im Bericht steht]
- **Empfehlung:** [Konkrete Korrektur]

---

## WARNUNGEN (sollten behoben werden)

[Gleiches Format wie KRITISCH]

---

## HINWEISE (optional zu verbessern)

[Gleiches Format, kürzer]

---

## Zusammenfassung & nächste Schritte

Gesamtzahl Befunde: [N] kritisch | [N] Warnungen | [N] Hinweise

**Empfehlung:**
[Wenn KRITISCH]: "Vor DOCX-Generierung: Befunde [ID1, ID2] in Skill 2 korrigieren.
Danach erneuten QA-Run starten."

[Wenn nur Warnungen]: "DOCX-Generierung möglich. Empfehle folgende Überarbeitungen
vor Kundenabgabe: [Liste]."

[Wenn sauber]: "Keine kritischen Befunde. DOCX-Generierung mit Skill 3 freigegeben."
```

### Report speichern

Speichere den Report als:
`[FIRMA]_vsme_qacheck_[DATUM].md`

Aktualisiere `project_state.json`:
```json
{
  "vsme_qualitaetscheck_status": "abgeschlossen",
  "vsme_qualitaetscheck_ergebnis": "freigegeben|bedingt|blockiert",
  "vsme_qualitaetscheck_befunde_kritisch": [N],
  "vsme_qualitaetscheck_befunde_warnungen": [N],
  "vsme_qualitaetscheck_datum": "[ISO-Datum]",
  "vsme_qualitaetscheck_report_pfad": "[Pfad]"
}
```

---

## Qualitätsprinzipien dieses Skills

- **Keine falschen Alarme:** Nur echte Befunde melden. Unklarheit ≠ Fehler.
- **Kontextbewusstsein:** Branche, Größe und Datenverfügbarkeit immer einbeziehen.
- **Konstruktiv:** Jeder Befund enthält eine konkrete Empfehlung.
- **Transparent:** Befund-Herleitung muss für Martin nachvollziehbar sein.
- **Proportional:** Ein fehlender Zeilenumbruch ist kein KRITISCHER Befund.

---

## Referenz-Dateien

- `references/pruef-dimensionen.md` — Detailregeln + VSME-Pflichtmatrix + Berechnungsformeln
- `references/industrie-benchmarks.md` — Branchen-KPI-Benchmarks für D5
