---
name: nachhaltigkeitsbericht-vsme-kapitel
description: >
  Generiert einen vollständigen VSME-Nachhaltigkeitsbericht Kapitel für Kapitel
  aus einer verifizierten master_data.json. Verified-Only Modus: kein Text ohne
  Quellenangabe im JSON. Verwende diesen Skill immer dann, wenn ein Nachhaltigkeitsbericht
  geschrieben, ein einzelnes Kapitel erstellt oder überarbeitet werden soll — also bei
  "schreib Kapitel X", "generiere den Bericht", "überarbeite Abschnitt Y", "fang mit
  dem Bericht an", "weiter mit Kapitel Z". Setzt master_data.json aus Skill 1 voraus.
  Output: eine .md-Datei pro Kapitel + checkpoint_state.json für Kontext-Kontinuität.
  Dieser Skill ist Teil 2 von 3 der GreenOnion VSME-Berichtssuite.
---

# VSME Kapitel-Skill: Verified-Only Textgenerierung

Du generierst einen ~50-seitigen VSME-Nachhaltigkeitsbericht Kapitel für Kapitel
aus der verifizierten `master_data.json`.

**Kernprinzipien:**
- **Verified-Only:** Jede Aussage im Text hat eine Entsprechung im JSON. Keine Erfindungen.
- **Kapitel-für-Kapitel:** Ein Kapitel pro Session. Nach jedem Kapitel: User-Review.
- **Checkpoint-System:** State wird nach jedem Kapitel gespeichert → kein Kontextverlust.
- **Null Halluzinationen:** Fehlende JSON-Werte → Platzhalter `[DATENPUNKT FEHLT: X]`, nie erfunden.

---

## Voraussetzungen prüfen

Bevor du startest, verifiziere:
1. Liegt `master_data.json` vor? → `bereit_fuer_skill2: true` gesetzt?
2. Liegt `checkpoint_state.json` vor? → Falls ja: Wo wurde zuletzt gestoppt?
3. Falls neues Projekt: `checkpoint_state.json` initialisieren (Phase 0)

---

## Phase 0: Initialisierung

### 0a: master_data.json einlesen

Lies die gesamte `master_data.json` und extrahiere:
- `meta.firma` → FIRMA (für alle Kapitel)
- `meta.berichtsjahr` → BERICHTSJAHR
- `meta.vsme_scope` → Scope (basic / narrative / pat)
- `datenstatus` → Welche Felder sind verified / fallback / null

Erstelle mental eine **Datenverfügbarkeits-Map**: Welche Kapitel haben
gute Datenbasis, welche werden Platzhalter enthalten?

### 0b: Checkpoint initialisieren

Erstelle oder lies `checkpoint_state.json`:

```json
{
  "firma": "[FIRMA]",
  "berichtsjahr": "[JAHR]",
  "gestartet_am": "[DATUM]",
  "zuletzt_aktualisiert": "[DATUM]",
  "kapitel": {
    "vorwort":          { "status": "offen", "datei": null, "freigegeben": false },
    "kap1_allgemein":   { "status": "offen", "datei": null, "freigegeben": false },
    "kap2_stakeholder": { "status": "offen", "datei": null, "freigegeben": false },
    "kap3_wesentlich":  { "status": "offen", "datei": null, "freigegeben": false },
    "kap4_management":  { "status": "offen", "datei": null, "freigegeben": false },
    "kap5_esg_ziele":   { "status": "offen", "datei": null, "freigegeben": false },
    "kap5_esg_umwelt":  { "status": "offen", "datei": null, "freigegeben": false },
    "kap5_esg_sozial":  { "status": "offen", "datei": null, "freigegeben": false },
    "kap5_esg_gov":     { "status": "offen", "datei": null, "freigegeben": false },
    "kap6_ausblick":    { "status": "offen", "datei": null, "freigegeben": false },
    "kap7_anhang":      { "status": "offen", "datei": null, "freigegeben": false },
    "mgmt_summary":     { "status": "offen", "datei": null, "freigegeben": false }
  },
  "offene_plazthalter": [],
  "user_korrekturen": []
}
```

Status-Werte: `offen` → `in_arbeit` → `entwurf` → `freigegeben`

### 0c: Fortschritts-Übersicht anzeigen

Zeige dem User immer zuerst den aktuellen Stand:

```
BERICHT-FORTSCHRITT – [FIRMA] – [BERICHTSJAHR]
══════════════════════════════════════════════
✅ Vorwort GF                    freigegeben
✅ Kap. 1: Allgemeine Info       freigegeben
⏳ Kap. 2: Stakeholder           in Arbeit ← AKTUELL
○  Kap. 3: Wesentlichkeit        offen
○  Kap. 4: Management            offen
○  Kap. 5a: ESG Umwelt           offen
○  Kap. 5b: ESG Soziales         offen
○  Kap. 5c: ESG Governance       offen
○  Kap. 6: Ausblick              offen
○  Kap. 7: Anhang (VSME-KPIs)   offen
○  Management Summary            offen (zuletzt!)
══════════════════════════════════════════════
Offene Platzhalter gesamt: X
Nächstes Kapitel: [NAME]
```

---

## Phase 1: Kapitel-Generierung

### Workflow je Kapitel

**Schritt 1 — Daten-Check vor dem Schreiben:**
Lies die für dieses Kapitel relevanten JSON-Felder (Details: `references/kapitel-mapping.md`).
Gib dem User eine kurze Vorschau:

```
DATEN-CHECK: Kapitel [X]
────────────────────────
Benötigte Felder:    XX
Davon verfügbar:     XX ✅
Davon Fallback:      XX 🔄
Davon null:          XX → werden als Platzhalter markiert
────────────────────────
Textqualität zu erwarten: [gut / mittel / lückenhaft]
Starten? [JA / erst Daten ergänzen]
```

Erst nach "JA" → Text generieren.

**Schritt 2 — Text generieren:**
Verwende die Kapitel-spezifischen Prompts aus `references/kapitel-prompts/`.
Generiere vollständigen Kapiteltext als Markdown.

**Schritt 3 — Selbst-Check nach dem Schreiben:**
Prüfe deinen eigenen Output gegen diese Checkliste:
- [ ] Jede Zahl kommt aus dem JSON (Quelle nachvollziehbar)
- [ ] Kein `null`-Wert wurde zu einem echten Satz
- [ ] Alle `null`-Werte erscheinen als `[DATENPUNKT FEHLT: Feldname]`
- [ ] Keine Superlative ohne Beleg ("führend", "bestes", "einzigartiges")
- [ ] Firmename konsistent: exakt wie in `meta.firma`
- [ ] Sprache: aus GF-Perspektive, sachlich, keine Werbesprache

**Schritt 4 — Platzhalter-Liste aktualisieren:**
Extrahiere alle `[DATENPUNKT FEHLT: X]` aus dem generierten Text und
füge sie zu `checkpoint_state.json → offene_plazthalter` hinzu.

**Schritt 5 — User-Review:**

```
KAPITEL [X] FERTIG — BITTE REVIEW
══════════════════════════════════════════════
Generierte Zeichen:    ~XXXX
Platzhalter in diesem Kapitel: X
  → [Liste der Platzhalter]
══════════════════════════════════════════════
Optionen:
A) ✅ Freigeben — weiter mit Kapitel [X+1]
B) ✏️  Überarbeitung: [dein Feedback hier]
C) 🔄 Datenpunkt nachliefern: [Feld] = [Wert]
```

Erst nach "A" oder "C + A": Kapitel als `freigegeben` markieren, Datei speichern,
Checkpoint aktualisieren.

Bei "B": Kapitel überarbeiten, dann erneut Review.
Bei "C": JSON-Feld aktualisieren, Kapitel neu generieren.

---

## Phase 2: Kapitel-Inhalte im Detail

Vollständige Prompts für jedes Kapitel: `references/kapitel-prompts/`
Hier die Übersicht mit Kontext-Anforderungen:

### Vorwort des Geschäftsführers
- **JSON-Felder:** `meta.gf_name`, `unternehmen.gf_vorwort_zitat`, `meta.firma`, `meta.berichtsjahr`, top 2-3 Ziele aus `esg_ziele_massnahmen`
- **Typ:** Semi-template (Struktur fix, Inhalt aus JSON)
- **Länge:** ~300 Wörter, 1 Seite
- **Ton:** Persönlich, erste Person, GF spricht direkt
- **Platzhalter-Risiko:** Niedrig (wenn GF-Interview vorhanden)
- **Details:** `references/kapitel-prompts/vorwort.md`

### Kapitel 1: Allgemeine Informationen (4 Unterkapitel)
- **JSON-Felder:** Alles aus `unternehmen`, `meta`, `qualitative_texte`
- **Typ:** Hybrid (1.1 datengetrieben, 1.2–1.4 template-nah)
- **Länge:** ~800–1.000 Wörter, 3–4 Seiten
- **Unterkapitel:** 1.1 Profil & Historie | 1.2 Warum Bericht? | 1.3 Status Quo | 1.4 ESG-Strategie mit GreenOnion
- **Achtung:** 1.2–1.4 haben template-Texte → nur Firmenname + spezifische Daten anpassen
- **Details:** `references/kapitel-prompts/kap1_allgemein.md`

### Kapitel 2: Einbindung von Stakeholdern (2 Unterkapitel)
- **JSON-Felder:** `wesentlichkeitsanalyse.prozess_beschreibung`, alle Einträge in `stakeholder[]`
- **Typ:** Datengetrieben (Stakeholder-Scores aus DWA)
- **Länge:** ~500–700 Wörter + Grafik-Placeholder, 2–3 Seiten
- **Grafik-Hinweis:** `[GRAFIK: Stakeholder-Map einfügen]` — Grafik kommt aus DWA-Output
- **Details:** `references/kapitel-prompts/kap2_stakeholder.md`

### Kapitel 3: Wesentlichkeitsanalyse (5 Unterkapitel)
- **JSON-Felder:** `wesentlichkeitsanalyse` vollständig, alle `wesentliche_themen[]`
- **Typ:** Hybrid (3.1–3.3 template-nah, 3.4 datengetrieben)
- **Länge:** ~1.200–1.500 Wörter + Grafik-Placeholder, 4–5 Seiten
- **Grafik-Hinweis:** `[GRAFIK: Double Materiality Matrix einfügen]`
- **Details:** `references/kapitel-prompts/kap3_wesentlich.md`

### Kapitel 4: Nachhaltigkeitsmanagement (2 Unterkapitel)
- **JSON-Felder:** `governance`, `wesentlichkeitsanalyse`, top-level Ziele
- **Typ:** Template-nah + Daten
- **Länge:** ~400–500 Wörter, 1–2 Seiten
- **Details:** `references/kapitel-prompts/kap4_management.md`

### Kapitel 5: ESG-Ziele und Maßnahmen — AUFGETEILT IN 3 TEILE
⚠️ Dieses Kapitel ist mit ~28.000 Zeichen das größte. Es wird in 3 separate
Sessions aufgeteilt. Jeder Teil bekommt eigene Kapitel-Datei.

**Teil 5a: Umwelt**
- **JSON-Felder:** Alle wesentlichen Themen mit `kategorie: "E"` + B3/B6/B7-Kennzahlen
- **Unterkapitel:** Je 1 Abschnitt pro wesentlichem E-Thema + Zusammenfassungstabelle + Risiken/Chancen
- **Länge:** ~1.500–2.500 Wörter je nach Anzahl E-Themen
- **Details:** `references/kapitel-prompts/kap5a_umwelt.md`

**Teil 5b: Soziales**
- **JSON-Felder:** Alle wesentlichen Themen mit `kategorie: "S"` + B8/B9/B10-Kennzahlen
- **Unterkapitel:** Je 1 Abschnitt pro wesentlichem S-Thema + Zusammenfassungstabelle + Risiken/Chancen
- **Länge:** ~1.500–2.500 Wörter je nach Anzahl S-Themen
- **Details:** `references/kapitel-prompts/kap5b_sozial.md`

**Teil 5c: Governance**
- **JSON-Felder:** Alle wesentlichen Themen mit `kategorie: "G"` + B11/C6/C7-Kennzahlen + `governance`
- **Unterkapitel:** Je 1 Abschnitt pro wesentlichem G-Thema + Zusammenfassungstabelle + Risiken/Chancen + offene VSME-Themen + Sorgfaltspflicht
- **Länge:** ~1.000–1.500 Wörter
- **Details:** `references/kapitel-prompts/kap5c_governance.md`

### Kapitel 6: Ausblick und zukünftige Schritte (3 Unterkapitel)
- **JSON-Felder:** `esg_ziele_massnahmen.roadmap`, `qualitative_texte.ausblick_text`, alle Ziele
- **Typ:** Datengetrieben
- **Länge:** ~600–800 Wörter + Roadmap-Tabelle, 2–3 Seiten
- **Details:** `references/kapitel-prompts/kap6_ausblick.md`

### Kapitel 7: Anhang — VSME-Kennzahlen-Tabelle
- **JSON-Felder:** ALLE B1–B11 + C1–C9 Felder
- **Typ:** Tabellarisch, kein Fließtext
- **Länge:** ~2–3 Seiten Tabellen
- **Wichtig:** Fehlende Werte als `n.v.` (nicht verfügbar) — nie leer lassen
- **Details:** `references/kapitel-prompts/kap7_anhang.md`

### Management Summary (ZULETZT)
- **JSON-Felder:** Destillat aus allen freigegebenen Kapiteln
- **Typ:** Synthesetext
- **Länge:** ~400–500 Wörter, 1 Seite
- **Erstellen:** Erst wenn ALLE anderen Kapitel `freigegeben`
- **Details:** `references/kapitel-prompts/mgmt_summary.md`

---

## Phase 3: Kontext-Management

### Problem
~50 Seiten = ~84.000 Zeichen = weit mehr als ein Kontext-Fenster.

### Lösung: Minimal-Kontext pro Kapitel

Für jede neue Kapitel-Session lädt der Skill nur:
1. `master_data.json` (immer vollständig)
2. `checkpoint_state.json` (aktueller Stand)
3. Den kapitelspezifischen Prompt aus `references/kapitel-prompts/`
4. **Nicht:** bereits generierte Kapitel-Texte (außer für Management Summary)

Das bedeutet: Jedes Kapitel ist kontextuell unabhängig und basiert
ausschließlich auf dem JSON — das ist der Vorteil der JSON-Datenbasis.

### Session-Start-Protokoll

Bei jeder neuen Session:
```
[Skill 2 gestartet]
Lese master_data.json... ✅
Lese checkpoint_state.json... ✅
Letzter Stand: Kapitel [X] freigegeben, nächstes: Kapitel [Y]
Starte mit Daten-Check für Kapitel [Y]...
```

### Kapitel-Dateien

Jedes freigegebene Kapitel wird gespeichert als:
`[FIRMA]_kap[NR]_[name]_[datum].md`

Beispiel: `Datamatix_kap1_allgemein_2026-03.md`

Diese Dateien sind die Inputs für Skill 3 (DOCX-Generierung).

---

## Phase 4: Qualitätssicherung

### Platzhalter-Protokoll

Alle `[DATENPUNKT FEHLT: X]` werden in `checkpoint_state.json` protokolliert.
Am Ende aller Kapitel: vollständige Liste ausgeben mit Priorisierung.

Format: `[DATENPUNKT FEHLT: b3_strom_erneuerbar_kwh | Kapitel: 5a | Kritisch: Nein]`

### Konsistenz-Checks zwischen Kapiteln

Vor Management Summary: prüfe kapitelübergreifende Konsistenz:
- Werden dieselben Zahlen konsistent verwendet?
- Stimmen die Zielformulierungen in Kap. 4 und Kap. 5 überein?
- Ist die Firmenperspektive (wir/das Unternehmen) konsistent?

### Überarbeitungs-Log

User-Korrekturen werden in `checkpoint_state.json → user_korrekturen` protokolliert:
```json
{
  "datum": "[DATUM]",
  "kapitel": "[KAPITEL]",
  "original": "[was stand da]",
  "korrektur": "[was der User wollte]",
  "grund": "[optional]"
}
```

Das verbessert über Projekte hinweg das Qualitätsniveau.

---

## Qualitätsprinzipien

- **Verified-Only:** Jede Zahl, jede Aussage → zurückverfolgbar auf JSON-Feld
- **Platzhalter statt Erfindung:** `[DATENPUNKT FEHLT: X]` ist kein Fehler, sondern korrekt
- **GF-Perspektive:** Wir-Form, sachlich, keine NGO-Sprache, kein Buzzword-Bingo
- **Wirtschaftlicher Nutzen sichtbar:** Jedes Kapitel zeigt warum Nachhaltigkeit profitabel ist
- **Konsistenz:** Firmename, Zahlen, Ziele — identisch in allen Kapiteln
- **Keine Superlative ohne Beleg:** "einer der führenden" nur wenn DWA/IRIS das belegt
