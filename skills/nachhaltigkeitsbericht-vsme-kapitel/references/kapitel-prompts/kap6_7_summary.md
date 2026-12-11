# Kapitel-Prompts: Kapitel 6, 7 und Management Summary

---

## KAPITEL 6: AUSBLICK UND ZUKÜNFTIGE SCHRITTE

### Daten aus JSON laden
```
esg_ziele_massnahmen.roadmap[]    ← Quartals-Roadmap
esg_ziele_massnahmen.ziele[]      ← Alle Ziele (Zusammenfassung)
qualitative_texte.ausblick_text   ← Freitext falls vorhanden
meta.firma, meta.berichtsjahr
```

### Struktur (~600–800 Wörter + Roadmap-Tabelle)
1. **6.1 Zusammenfassung Haupterkenntnisse** (~200 Wörter)
2. **6.2 Roadmap [FIRMA] [JAHR]–[JAHR+3]** (Tabelle)
3. **6.3 Wie sieht [FIRMA] in 10 Jahren aus?** (~150 Wörter)

### Prompt 6.1 — Haupterkenntnisse
```
Schreibe die "Zusammenfassung Haupterkenntnisse" für [FIRMA].

Destilliere aus den freigegebenen Kapiteln 1–5:
- Was sind die 3 wichtigsten Stärken (aus Status Quo / VSME-Analyse)?
- Was sind die 3 wichtigsten Entwicklungsfelder?
- Welche übergeordnete Botschaft soll der Leser mitnehmen?

Basis-Daten:
  VSME-Erfüllungsquote: [vsme_erfuellungsquote_prozent]%
  Anzahl wesentliche Themen: [Anzahl aus wesentliche_themen[]]
  Anzahl definierter Ziele: [Anzahl aus esg_ziele_massnahmen.ziele[]]

Ton: Positiv-realistisch. Nicht beschönigen, aber konstruktiv.
Wir-Form. ~3-4 Absätze.

WICHTIG: Nur Erkenntnisse nennen die sich aus dem JSON belegen lassen.
```

### Prompt 6.2 — Roadmap-Tabelle
```
Erstelle die Roadmap-Tabelle für [FIRMA].

Verwende: esg_ziele_massnahmen.roadmap[]

Falls roadmap[] strukturierte Quartalsdaten enthält:
| Zeitraum | Thema | Maßnahme | Verantwortlich | Status |
|----------|-------|----------|----------------|--------|
[Für jedes roadmap[]-Element]

Falls roadmap[] nur Jahresziele enthält (kein Quartalsbezug):
| Jahr | Thema | Maßnahme/Meilenstein |
|------|-------|---------------------|

Falls roadmap[] = null:
Baue die Roadmap aus esg_ziele_massnahmen.ziele[].ziel_datum auf:
Sortiere Ziele chronologisch und stelle sie als Roadmap dar.
Kennzeichne: [DATENPUNKT FEHLT: detaillierte_roadmap — aus Zielen abgeleitet]

Überschrift: "Roadmap [FIRMA] [BERICHTSJAHR]–[max. Zieljahr]"
```

### Prompt 6.3 — Vision in 10 Jahren
```
Schreibe den Abschnitt "Wie sieht [FIRMA] als nachhaltiges Unternehmen in 10 Jahren aus?"

Basis:
  Ausblick-Text: [qualitative_texte.ausblick_text]
  Falls null: Ableiten aus den langfristigsten Zielen (max. ziel_datum)

Ton: Visionär aber realistisch. Keine unrealistischen Versprechen.
Länge: ~150 Wörter. Wir-Form.

Verbinde die 10-Jahres-Vision mit dem wirtschaftlichen Nutzen:
Was bedeutet Nachhaltigkeit konkret für Wettbewerbsfähigkeit, Kundenbindung
und Unternehmenswert der [FIRMA]?
```

---

## KAPITEL 7: ANHANG — VSME-KENNZAHLEN

### Typ: Vollständig tabellarisch — kein Fließtext

### Daten aus JSON laden
```
ALLE Felder aus b3_*, b4_*, b5_*, b6_*, b7_*
ALLE Felder aus b8_*, b9_*, b10_*, b11_*
ALLE Felder aus governance.c*
meta.*
```

### Prompt 7 — VSME-Kennzahlen-Tabelle
```
Erstelle den vollständigen VSME-Kennzahlen-Anhang für [FIRMA], [BERICHTSJAHR].

Gehe systematisch durch ALLE VSME-Module B1–B11 und C1–C9.
Verwende ausschließlich Werte aus der master_data.json.

Format je Modul:

**B1: Grundlage der Berichterstellung**
| Kennzahl | Wert | Einheit |
|----------|------|---------|
| Unternehmensname | [meta.firma] | – |
| Rechtsform | [meta.rechtsform] | – |
| Wirtschaftssektor | [meta.wirtschaftssektor] | – |
| Hauptsitz | [meta.hauptsitz] | – |
| Weitere Standorte | [meta.weitere_standorte] | – |
| Bilanzsumme | [meta.bilanzsumme_eur] | EUR |
| Umsatz | [meta.umsatz_eur] | EUR |
| Mitarbeiter | [meta.ma_gesamt_fte] | FTE |

**B2: Praktiken, Richtlinien und Initiativen**
[Für jedes Nachhaltigkeitsthema aus b2_*:]
| Themenbereich | Aktuelle Praktiken/Richtlinien |
|--------------|-------------------------------|

**B3: Energie und Treibhausgasemissionen**
| Kennzahl | Wert | Einheit | Quelle |
|----------|------|---------|--------|
| Strom erneuerbar | [strom_erneuerbar_kwh] | kWh/Jahr | [_quelle] |
| Strom nicht-erneuerbar | [strom_nicht_erneuerbar_kwh] | kWh/Jahr | [_quelle] |
| Brennstoffe erneuerbar | [brennstoff_erneuerbar_kwh] | kWh/Jahr | [_quelle] |
| Brennstoffe fossil | [brennstoff_nicht_erneuerbar_kwh] | kWh/Jahr | [_quelle] |
| Energie gesamt | [energie_gesamt_kwh] | kWh/Jahr | [_quelle] |
| THG Scope 1 | [ghg_scope1_tco2e] | t CO₂e/Jahr | [_quelle] |
| THG Scope 2 (location) | [ghg_scope2_location_tco2e] | t CO₂e/Jahr | [_quelle] |
| THG Scope 3 | [ghg_scope3_tco2e] | t CO₂e/Jahr | [_quelle] |
| THG Gesamt | [ghg_gesamt_tco2e] | t CO₂e/Jahr | [_quelle] |
| THG-Intensität | [ghg_intensity] | t CO₂e/EUR | [_quelle] |

[Analog weiterführen für B4–B11, C1–C9]

REGELN:
- Null-Werte: "n.v." eintragen — NIE leer lassen
- Fallback-Werte: Wert + Fußnote "¹ Fallback-Quelle: [FALLBACK: ...]"
- Nicht zutreffend: "n.z. — [Begründung]"
- Am Ende: Fußnotenblock für alle Quellen und n.z.-Begründungen

FUSSNOTENBLOCK:
n.v. = nicht verfügbar — Erhebung geplant ab [Folgejahr]
n.z. = nicht zutreffend
¹ = [Fallback-Quelle Beschreibung]
Berichtsjahr: [BERICHTSJAHR]
Erstellungsdatum: [DATUM]
```

---

## MANAGEMENT SUMMARY (ZULETZT)

**Voraussetzung: ALLE anderen Kapitel müssen `freigegeben` sein.**

### Daten: Destillat aus Checkpoint + JSON
```
Nicht aus JSON direkt — sondern aus freigegebenen Kapiteln destillieren.
Lade checkpoint_state.json um die Kapitel-Dateien zu kennen.
```

### Struktur (1 Seite, ~400–500 Wörter)
1. Unternehmen + Kontext (2-3 Sätze)
2. Strategische Kernziele (3 Blöcke: Umwelt / Soziales / Governance)
3. Status Quo & VSME-Quote
4. Wichtigste Kennzahlen (max. 5)
5. Ausblick (2-3 Sätze)

### Prompt Management Summary
```
Schreibe das Management Summary für den Nachhaltigkeitsbericht [BERICHTSJAHR]
der [FIRMA].

Das Management Summary ist das ERSTE was ein Leser sieht — es muss allein
verständlich sein ohne den Rest des Berichts gelesen zu haben.

Destilliere die wichtigsten Informationen aus den freigegebenen Kapiteln:

Unternehmen: [meta.firma], [meta.wirtschaftssektor], [meta.ma_gesamt_fte] MA,
  [meta.hauptsitz]

Strategische Ziele (max. 3 pro Kategorie, aus esg_ziele_massnahmen.ziele[]):

  Umwelt & Ressourcen:
  [Alle Ziele mit kategorie E — Ziel + KPI + Datum]

  Soziale Verantwortung:
  [Alle Ziele mit kategorie S — Ziel + KPI + Datum]

  Unternehmensführung:
  [Alle Ziele mit kategorie G — Ziel + KPI + Datum]

Status Quo:
  VSME-Erfüllungsquote: [vsme_erfuellungsquote_prozent]%
  Wichtigste Kennzahlen:
    [Max. 5 — wähle die aussagekräftigsten aus b3/b8/b10]

Ausblick: [Kern aus Kapitel 6]

FORMAT:
- Nicht mehr als 500 Wörter
- Keine Tabellen — reiner Fließtext mit Unterüberschriften
- Ton: Executive-Level, prägnant, faktenbasiert
- Jede Zahl aus dem JSON belegbar

WICHTIG: Das Management Summary wird NACH allen anderen Kapiteln erstellt —
es darf keine Infos enthalten die in den Kapiteln nicht vorkommen.
```
