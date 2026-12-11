# ESG-Scoring-Formeln

Alle Scores ergeben Werte von 0–100%. Fehlende Daten werden als 0 gewertet
und mit `(!) Daten nicht vorhanden` markiert.

**Skala:**
- 0–30%: Hohes Verbesserungspotenzial (rot)
- 31–70%: Moderat / Standard (gelb)
- 71–100%: Überdurchschnittlich (grün)

---

## E-Score — Environmental (4 Komponenten, je 25 Punkte)

### Komponente 1: Energieverbrauch pro Mitarbeiter (25 Punkte)

```
Branchenreferenzwerte kWh/MA/Jahr (Näherungswerte nach NACE):
  Bürodienstleister:      5.000 kWh/MA
  Handel/Logistik:       12.000 kWh/MA
  Leichte Produktion:    20.000 kWh/MA
  Schwere Produktion:    50.000 kWh/MA
  Gastronomie/Hotellerie: 30.000 kWh/MA
  Gesundheitswesen:      15.000 kWh/MA
  Baugewerbe:            10.000 kWh/MA

Formel:
  Gesamt-kWh = Strom (kWh) + Erdgas (kWh) + Diesel (kWh-Äq.) + Benzin (kWh-Äq.)
  kWh_pro_MA = Gesamt-kWh / Mitarbeiter

  Punkte = MAX(0, MIN(25, (Branchenref - kWh_pro_MA) / Branchenref × 25 + 12.5))

  Interpretation: Bei Branchenschnitt → 12,5 Punkte (50%). Besser → mehr Punkte.
  Wenn kWh_pro_MA = 0 (keine Daten): 0 Punkte, Hinweis setzen.
```

**Diesel/Benzin zu kWh:**
- 1 Liter Diesel ≈ 9,8 kWh
- 1 Liter Benzin ≈ 8,7 kWh

### Komponente 2: Erneuerbare Energien (25 Punkte)

```
Anteil_erneuerbar = (Ökostrom-kWh + PV-kWh + Biogas-kWh) / Gesamt-kWh × 100

Punkte = Anteil_erneuerbar / 100 × 25

Besonderheit: Wenn 100% Ökostrom (Nachweis vorhanden) → automatisch 25 Punkte
              für die Strom-Komponente (Scope 2 = 0 bei CO₂).
              Eigene PV-Anlage: Produktionsmenge (kWh) als Erneuerbar zählen.

Wenn keine Daten: 0 Punkte + Hinweis.
```

### Komponente 3: CO₂-Emissionen pro Mitarbeiter (25 Punkte)

```
Branchenreferenzwerte t CO₂e/MA/Jahr:
  Bürodienstleister:   0.5–1.0 t CO₂e/MA
  Handel/Logistik:     2.0–5.0 t CO₂e/MA
  Leichte Produktion:  3.0–8.0 t CO₂e/MA
  Schwere Produktion: 10.0–25.0 t CO₂e/MA
  Baugewerbe:          2.0–6.0 t CO₂e/MA
  Gastronomie:         2.0–4.0 t CO₂e/MA

CO₂e_pro_MA = Gesamt-t-CO₂e / Mitarbeiter

Punkte = MAX(0, MIN(25, (Branchenref_max - CO₂e_pro_MA) / Branchenref_max × 25 + 12.5))

Wenn CO₂-Daten fehlen: aus Energiedaten schätzen (mit Hinweis "Schätzung").
```

### Komponente 4: Abfall & Recycling (25 Punkte)

```
Wenn Abfalldaten vorhanden (B7):
  Recyclingquote = Recycling_kg / (Herkömmlicher_Abfall_kg + Recycling_kg) × 100
  Punkte = Recyclingquote / 100 × 25

Wenn nur qualitative Info (QM-Handbuch, Zertifikat):
  ISO 14001 oder vergleichbar: 18 Punkte
  Konzept vorhanden, aber keine Zahlen: 10 Punkte
  Keine Informationen: 0 Punkte

Wenn explizit n/a (kein produzierendes Gewerbe): 25 Punkte (nicht anwendbar = kein Malus)
```

### E-Score Gesamt

```
E-Score = (K1 + K2 + K3 + K4) / 100 × 100 = Summe der 4 Komponenten in %

Ausgabe: "[%] — [Interpretation]"
Komponenten-Detail für Grafik:
  Strom-Effizienz:    K1-Anteil
  Erneuerbare:        K2-Anteil
  CO₂-Intensität:     K3-Anteil
  Kreislauf:          K4-Anteil
```

---

## S-Score — Social (5 Komponenten, gewichtet)

### Komponente 1: Mitarbeiterstabilität (35 Punkte)

```
Daten aus B8: Anteil unbefristeter Verträge + Fluktuation

Unbefristet_Anteil = Unbefristet / Gesamt × 100
Stabilitäts-Score = (Unbefristet_Anteil + (100 - Fluktuation_Prozent)) / 2

Fluktuation_Prozent = Austritte / Ø_Bestand × 100
Ø_Bestand = (MA_Jahresanfang + MA_Jahresende) / 2
(Falls Fluktuation nicht bekannt: 15% Branchenschnitt annehmen)

Punkte = Stabilitäts-Score / 100 × 35

Beispiel: 90% unbefristet, 8% Fluktuation
  → (90 + 92) / 2 = 91 → 91/100 × 35 = 31,85 Punkte
```

### Komponente 2: Lohnfairness (30 Punkte)

```
Daten aus B10: Einstiegslohn vs. Mindestlohn (Österreich 2024: 1.805 EUR brutto)

Aufschlag = (Einstiegslohn - Mindestlohn) / Mindestlohn × 100

Punkte = MIN(30, MAX(0, Aufschlag / 50 × 30))
  (50% über Mindestlohn = volle 30 Punkte)

Wenn Einstiegslohn nicht bekannt: 15 Punkte (Mittelwert) + Hinweis
Wenn Gender Pay Gap vorhanden: Abzug wenn GPG > 10% → -5 Punkte
```

### Komponente 3: Geschlechterparität (20 Punkte)

```
Daten aus B8: Anteil weiblicher Mitarbeiter

Frauen_Anteil = Frauen / Gesamt × 100

Parität_Score = 100 - ABS(Frauen_Anteil - 50) × 2
  (50% Frauen = 100 Punkte, 30% oder 70% = 60 Punkte, 0% oder 100% = 0 Punkte)

Punkte = Parität_Score / 100 × 20

Hinweis: Bei stark männerdominierten Branchen (Bau, Metall) ist ein Frauenanteil
von 20-30% bereits überdurchschnittlich → Branchenkorrektur:
  Wenn NACE in [41xx, 42xx, 43xx, 25xx, 28xx, 29xx]: Benchmark = 25% statt 50%
  Parität_Score_korrigiert = 100 - ABS(Frauen_Anteil - Benchmark) × 4
```

### Komponente 4: Arbeitssicherheit (10 Punkte)

```
Daten aus B9: Meldepflichtige Arbeitsunfälle pro 100 Mitarbeiter

Unfallquote = Unfälle / Mitarbeiter × 100

Punkte = MAX(0, 10 - Unfallquote × 3.33)
  (0 Unfälle = 10 Punkte, 3 Unfälle/100 MA = 0 Punkte)

Wenn 0 Unfälle gemeldet → 10 Punkte
Wenn Daten fehlen: 5 Punkte (Branchenmittel) + Hinweis
```

### Komponente 5: Schulung & Entwicklung (5 Punkte)

```
Daten aus B10: Schulungsstunden pro Mitarbeiter pro Jahr

Schulungs_Score = MIN(5, Stunden_pro_MA / 10 × 5)
  (<2 Std: 1 Punkt, 2-5 Std: 2.5 Punkte, 5-8 Std: 4 Punkte, >8 Std: 5 Punkte)

Wenn Daten fehlen: 2 Punkte + Hinweis
```

### S-Score Gesamt

```
S-Score = K1 + K2 + K3 + K4 + K5 (Summe von max. 100 Punkten)

Radar-Achsen für Grafik:
  Stabilität:   K1/35 × 100%
  Lohnfairness: K2/30 × 100%
  Parität:      K3/20 × 100%
  Sicherheit:   K4/10 × 100%
  Entwicklung:  K5/5 × 100%
```

---

## G-Score — Governance (4 Komponenten, gewichtet)

### Komponente 1: Stakeholder-Prozesse (40 Punkte)

```
Daten aus B11 / fragebogen_extras

Formaler Prozess zur Stakeholder-Identifikation vorhanden:
  Ja, dokumentiert:         40 Punkte
  In Entwicklung:           20 Punkte
  Informell / ad-hoc:       10 Punkte
  Nicht vorhanden:           0 Punkte
```

### Komponente 2: Dokumentation & Struktur (30 Punkte)

```
Quellen: Interview (management_compliance), QM-Handbuch, Organigramm

Vollständig (Rollen, Prozesse, Organigramm, Governance-Dok):  30 Punkte
Weitgehend vorhanden (fehlende Bereiche):                     20 Punkte
Grundlegende Dokumentation:                                    10 Punkte
Minimal / keine:                                                0 Punkte

Indikatoren für "vollständig": ISO 9001, QM-Handbuch, Organigramm erwähnt,
Prokuristen/Rollen klar definiert
```

### Komponente 3: Compliance & Risikomanagement (20 Punkte)

```
Quellen: Interview (compliance_processes), B11 (Korruptionsvorfälle), Recherche

Alle relevanten Anforderungen erfüllt, keine Vorfälle:        20 Punkte
Wesentliche Anforderungen erfüllt, kleinere Lücken:           12 Punkte
Bekannte Compliance-Lücken vorhanden:                          5 Punkte
Vorfälle / Bußgelder vorhanden:                                0 Punkte

Wenn Verurteilungen oder Bußgelder in B11: automatisch ≤5 Punkte
```

### Komponente 4: Transparenz & Reporting (10 Punkte)

```
Aktuell erstmalige IRIS-Erstellung = erstes formales ESG-Reporting:
  Erstmaliges Reporting (dieser Bericht):     5 Punkte
  Jährliches ESG-Reporting etabliert:        10 Punkte
  Ad-hoc / kein früheres Reporting:           3 Punkte

Hinweis: Da IRIS oft das erste Reporting ist, beginnen die meisten Kunden bei 5 Punkten.
```

### G-Score Gesamt

```
G-Score = K1 + K2 + K3 + K4 (Summe von max. 100 Punkten)

Balken-Komponenten für Grafik:
  Stakeholder-Prozesse: K1/40 × 100%
  Struktur & Doku:      K2/30 × 100%
  Compliance:           K3/20 × 100%
  Transparenz:          K4/10 × 100%
```

---

## ESG-Gesamt-Index

```
ESG-Gesamt = (E-Score + S-Score + G-Score) / 3

Ausgabe: "[%] — [Interpretation]"
  <40%: Erheblicher Handlungsbedarf
  40-60%: Basisniveau — Verbesserungspotenzial erkennbar
  60-75%: Moderat — solides Fundament mit Lücken
  75-85%: Gut — überdurchschnittliche Performance
  85-100%: Sehr gut — Vorreiter im Sektor
```
