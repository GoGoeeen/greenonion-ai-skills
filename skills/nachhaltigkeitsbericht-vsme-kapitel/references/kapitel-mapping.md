# Kapitel-Mapping: JSON-Felder → Berichtskapitel

## Übersicht: Welche JSON-Felder braucht welches Kapitel?

| Kapitel | Primäre JSON-Felder | Typ | Platzhalter-Risiko |
|---------|--------------------|----|-------------------|
| Vorwort | meta.gf_name, unternehmen.gf_vorwort_zitat | Semi-template | Niedrig |
| Kap. 1.1 | unternehmen.*, meta.* | Datengetrieben | Mittel |
| Kap. 1.2–1.4 | meta.firma, qualitative_texte.* | Template | Niedrig |
| Kap. 2 | stakeholder[], wesentlichkeitsanalyse.prozess | Datengetrieben | Niedrig |
| Kap. 3.1–3.3 | meta.firma | Template | Sehr niedrig |
| Kap. 3.4 | wesentliche_themen[] vollständig | Datengetrieben | Niedrig |
| Kap. 4 | governance, wesentliche_themen[] (Übersicht) | Hybrid | Niedrig |
| Kap. 5a | wesentliche_themen[E], b3_*, b6_*, b7_* | Datengetrieben | Hoch (Kennzahlen) |
| Kap. 5b | wesentliche_themen[S], b8_*, b9_*, b10_* | Datengetrieben | Hoch (HR-Daten) |
| Kap. 5c | wesentliche_themen[G], governance, b11_* | Datengetrieben | Mittel |
| Kap. 6 | esg_ziele_massnahmen.roadmap, ausblick_text | Datengetrieben | Niedrig |
| Kap. 7 | ALLE B1–B11 + C1–C9 | Tabellarisch | Hoch (normal) |
| Mgmt Summary | Destillat aller Kapitel | Synthese | Niedrig |

---

## Detail-Mapping pro Kapitel

### Vorwort GF
```
meta.gf_name                           → Unterschrift
meta.firma                             → Firmenname
meta.berichtsjahr                      → Berichtsjahr
unternehmen.gf_vorwort_zitat           → Kernzitat / Ton des Vorworts
esg_ziele_massnahmen.ziele[0..2]       → Top-3 Ziele für Vorwort-Erwähnung
meta.vsme_scope                        → Scope-Erwähnung (Basic/Narrative)
```

### Kapitel 1.1: Unternehmensprofil & Historie
```
meta.firma                             → Firmenname überall
meta.rechtsform                        → Rechtsform
meta.gruendungsjahr                    → Gründungsjahr
meta.hauptsitz                         → Hauptsitz
meta.weitere_standorte                 → Weitere Standorte
meta.ma_gesamt_fte                     → Mitarbeiterzahl
meta.umsatz_eur                        → Umsatz (wenn freigegeben)
unternehmen.geschaeftstätigkeit_text   → Kern-Beschreibung (wörtlich aus Quelle)
unternehmen.hauptprodukte              → Produktliste
unternehmen.maerkte                    → Märkte
unternehmen.kunden_beispiele           → Referenzkunden
unternehmen.meilensteine               → Meilensteine als Bullet-Liste
unternehmen.wertschoepfungskette_*     → Wertschöpfungskette
```

### Kapitel 1.2: Warum ein Nachhaltigkeitsbericht?
```
meta.firma                             → Firmenname
meta.gf_name                           → GF-Name
qualitative_texte.warum_nachhaltigkeitsbericht  → Falls vorhanden: verwenden
                                          Falls null: Template aus kap1_allgemein.md
```

### Kapitel 1.3: Status-Quo-Erhebung
```
meta.firma                             → Firmenname
wesentlichkeitsanalyse.vsme_erfuellungsquote_prozent → VSME-Quote
qualitative_texte.status_quo_beschreibung  → Falls vorhanden
datenstatus.verifizierte_felder        → Datenbasis-Aussage
```

### Kapitel 1.4: ESG-Strategie mit GreenOnion
```
meta.firma                             → Firmenname
qualitative_texte.entwicklung_mit_greenonion  → Falls vorhanden: verwenden
```

### Kapitel 2: Stakeholder
```
wesentlichkeitsanalyse.prozess_beschreibung  → Beschreibung Prozess
stakeholder[]                          → Alle Stakeholder mit Scores
  .gruppe                              → Gruppenname
  .klassifikation                      → betroffen / interessiert
  .interesse_score                     → Score 1-10
  .einfluss_score                      → Score 1-10
  .quadrant                            → manage_closely / keep_satisfied / etc.
  .beschreibung                        → 2-3 Sätze je Gruppe
```

Grafik-Platzhalter: `[GRAFIK: Stakeholder-Map — aus DWA-Output einfügen]`

### Kapitel 3.1–3.3: Wesentlichkeitsanalyse (Methodik)
```
meta.firma                             → Firmenname (Anpassung Template)
wesentlichkeitsanalyse.prozess_beschreibung  → Für 3.3
```
Hinweis: 3.1 und 3.2 sind nahezu vollständige Templates.
Nur Firmenname + ggf. 1-2 branchenspezifische Sätze anpassen.

### Kapitel 3.4: Ergebnisse Wesentlichkeitsanalyse
```
wesentliche_themen[]                   → Alle wesentlichen Themen
  .thema_name                          → Themenname
  .kategorie                           → E / S / G
  .esrs_mapping                        → ESRS-Referenz
  .begruendung                         → Wesentlichkeitsbegründung
  .dm_score                            → Score (wenn vorhanden)
```
Grafik-Platzhalter: `[GRAFIK: Double Materiality Matrix — aus DWA-Output einfügen]`

### Kapitel 4: Nachhaltigkeitsmanagement
```
governance.nachhaltigkeitsverantwortung_person  → Zuständigkeit
wesentliche_themen[]                   → Übersichtstabelle (Thema + Kategorie + Ziel)
esg_ziele_massnahmen.ziele[]           → Zielübersicht
  .beschreibung
  .kpi
  .ziel_datum
```

### Kapitel 5a: ESG — Umwelt
```
wesentliche_themen[kategorie == "E"]   → Alle E-Themen
  .thema_name                          → Abschnittsüberschrift
  .begruendung                         → Relevanz-Begründung
  .ziele[]                             → Ziele mit KPIs
  .massnahmen[]                        → Konkrete Maßnahmen

b3_energie_emissionen.*                → Umwelt-Kennzahlen
  .energie_gesamt_kwh                  → Energieverbrauch
  .strom_erneuerbar_kwh                → Erneuerbar-Anteil
  .ghg_scope1_tco2e                    → THG Scope 1
  .ghg_scope2_location_tco2e           → THG Scope 2
  .ghg_gesamt_tco2e                    → THG Gesamt

b6_wasser.wasserverbrauch_m3           → Wasserverbrauch
b7_abfall.*                            → Abfallkennzahlen
```

Struktur je E-Thema:
1. Relevanz für das Unternehmen (aus `begruendung`)
2. Ist-Zustand (aus Kennzahlen oder `null` → Platzhalter)
3. Ziele (aus `ziele[]`)
4. Maßnahmen (aus `massnahmen[]`)
5. Am Ende: Zusammenfassungstabelle + Risiken/Chancen-Abschnitt

### Kapitel 5b: ESG — Soziales
```
wesentliche_themen[kategorie == "S"]   → Alle S-Themen (gleiche Struktur wie 5a)

b8_belegschaft_allgemein.*             → HR-Kennzahlen
  .ma_gesamt_koepfe                    → Mitarbeiterzahl
  .ma_vollzeit / .ma_teilzeit          → Beschäftigungsarten
  .frauenanteil_gesamt_prozent         → Frauenanteil
  .fluktuation_rate_prozent            → Fluktuation

b9_gesundheit_sicherheit.*             → Arbeitsschutz-Kennzahlen
b10_verguetung_schulungen.*            → Weiterbildung, Gender Pay Gap
```

### Kapitel 5c: ESG — Governance
```
wesentliche_themen[kategorie == "G"]   → Alle G-Themen (gleiche Struktur wie 5a)

governance.*                           → Governance-Felder
  .verhaltenskodex_vorhanden           → Ja/Nein
  .whistleblower_vorhanden             → Ja/Nein
  .dsgvo_compliant                     → Ja/Nein
  .compliance_systeme                  → Beschreibung

b11_korruption.*                       → Korruptions-Kennzahlen
qualitative_texte.offene_vsme_themen   → Offene VSME-Punkte (eigener Abschnitt)
```

### Kapitel 6: Ausblick
```
esg_ziele_massnahmen.roadmap[]         → Quartalsbasierte Roadmap
  .quartal                             → Q1/2026 etc.
  .massnahmen[]                        → Maßnahmen je Quartal
qualitative_texte.ausblick_text        → Freitext Ausblick
esg_ziele_massnahmen.ziele[]           → Alle Ziele für Zusammenfassung
```

### Kapitel 7: VSME-Kennzahlen (Anhang)
```
ALLE Felder aus:
  b3_energie_emissionen.*
  b4_verschmutzung.*
  b5_biodiversitaet.*
  b6_wasser.*
  b7_abfall.*
  b8_belegschaft_allgemein.*
  b9_gesundheit_sicherheit.*
  b10_verguetung_schulungen.*
  b11_korruption.*
  governance.c*                        → C1–C9 Felder
```

Format: Tabellarisch nach VSME-Gliederung B1–B11, C1–C9.
Fehlende Werte: `n.v.` + Fußnote "Erhebung geplant ab [Jahr]"

### Management Summary (zuletzt!)
```
Destillat aus allen freigegebenen Kapiteln:
- Top 3 strategische Ziele (aus Kap. 4/5)
- VSME-Scope und Erfüllungsquote (aus Kap. 1.3)
- Wichtigste Kennzahlen je E/S/G (aus Kap. 5a/5b/5c)
- Kernaussage Ausblick (aus Kap. 6)
```
