# Industrie-Benchmarks für VSME Plausibilitätsprüfung

Die Bandbreiten sind Orientierung aus der archivierten Fassung. Vergleiche nur bei passender Branche, Bezugsgröße und zeitlicher Grundlage ziehen.

Verwendung: In Phase 5 (D5) des Qualitätschecks.
NACE-Code aus `meta.nace_code` → passende Gruppe zuordnen.
Bei NACE-Codes die mehreren Gruppen zuordenbar sind: konservativeren Benchmark wählen.

**Wichtig:** Diese Benchmarks sind Richtwerte für die Plausibilitätsprüfung,
keine normativen Zielwerte. Abweichungen müssen kontextualisiert werden
(Produktionsbetrieb vs. Büro, Vollauslastung vs. Teiljahr, etc.).

Quellen: Eurostat-Energiedaten, Statistik Austria, OECD-Industrie-Reports,
UBA Österreich, WKÖ-Branchenreports (Stand 2024).

---

## Energie-Benchmarks (Strom + Brennstoffe, kWh/MA/Jahr)

| Branchengruppe | NACE-Bereich | Niedrig | Typisch | Hoch | Kritisch (Einheitenfehler?) |
|---|---|---|---|---|---|
| Büro/Verwaltung | 64–66, 69–82 | 2.000 | 5.000–10.000 | 20.000 | >200.000 oder <500 |
| Handel (Einzelhandel) | 45–47 | 5.000 | 15.000–40.000 | 80.000 | >500.000 |
| Handel (Großhandel) | 46 | 3.000 | 10.000–25.000 | 60.000 | >400.000 |
| IT/Tech/Software | 58–63 | 3.000 | 6.000–15.000 | 30.000 | >300.000 |
| Gesundheit/Soziales | 86–88 | 5.000 | 12.000–25.000 | 50.000 | >400.000 |
| Bildung | 85 | 3.000 | 8.000–18.000 | 35.000 | >300.000 |
| Hotel/Gastronomie | 55–56 | 15.000 | 30.000–70.000 | 120.000 | >800.000 |
| Bau/Handwerk | 41–43 | 3.000 | 8.000–20.000 | 50.000 | >400.000 |
| Lebensmittelverarbeitung | 10–12 | 20.000 | 60.000–150.000 | 300.000 | >2.000.000 |
| Metallverarbeitung | 24–28 | 30.000 | 80.000–200.000 | 500.000 | >3.000.000 |
| Holzverarbeitung | 16 | 15.000 | 40.000–100.000 | 250.000 | >2.000.000 |
| Druckerei/Verlag | 18 | 10.000 | 25.000–60.000 | 150.000 | >1.000.000 |
| Kunststoff/Gummi | 22 | 20.000 | 60.000–160.000 | 400.000 | >2.500.000 |
| Transport/Logistik | 49–52 | 10.000 | 30.000–80.000 | 200.000 | >1.500.000 |
| Reinigung/Facility | 81 | 2.000 | 5.000–15.000 | 40.000 | >300.000 |

**Hinweis:** Produktionsbetriebe mit mehreren Schichten können den "Hoch"-Wert
überschreiten ohne dass ein Fehler vorliegt. In diesem Fall: HINWEIS statt WARNUNG.

---

## GHG-Benchmarks (t CO₂e/MA/Jahr — Scope 1+2)

| Branchengruppe | Niedrig | Typisch | Hoch | Flagge |
|---|---|---|---|---|
| Büro/Verwaltung (ohne Reisen) | 0,1 | 0,5–2,0 | 5,0 | >15 = WARNUNG |
| IT/Software | 0,1 | 0,3–1,5 | 4,0 | >12 = WARNUNG |
| Handel stationär | 0,5 | 2,0–6,0 | 15,0 | >40 = WARNUNG |
| Hotel/Gastronomie | 1,0 | 3,0–8,0 | 20,0 | >60 = WARNUNG |
| Gesundheit/Pflege | 0,5 | 1,5–4,0 | 10,0 | >30 = WARNUNG |
| Bau | 1,0 | 4,0–10,0 | 25,0 | >80 = WARNUNG |
| Lebensmittelverarbeitung | 2,0 | 8,0–25,0 | 60,0 | >200 = WARNUNG |
| Metallverarbeitung | 5,0 | 20,0–60,0 | 150,0 | >500 = WARNUNG |
| Transport/Logistik | 3,0 | 10,0–30,0 | 80,0 | >250 = WARNUNG |

**Berechnung GHG-Intensität (alternativ zu MA-Basis):**
`ghg_gesamt_tco2e / umsatz_eur * 1.000.000` = t CO₂e / Mio. EUR Umsatz

Typischer Bereich österreichische KMU (Dienstleistung): 1–20 t CO₂e / Mio. EUR
Typischer Bereich österreichische KMU (Produktion): 20–500 t CO₂e / Mio. EUR

---

## Wasserverbrauch-Benchmarks (m³/MA/Jahr)

| Branchengruppe | Typisch | Flagge |
|---|---|---|
| Büro/Verwaltung | 5–15 | <1 = HINWEIS (vermutlich n/a) |
| Hotel/Gastronomie | 50–200 | >500 = WARNUNG |
| Lebensmittelverarbeitung | 50–500 | >2.000 = WARNUNG |
| Gesundheit/Pflege | 20–80 | >300 = WARNUNG |
| Reinigung | 10–40 | — |
| Bau/Handwerk | 5–30 | — |
| Fertigung allgemein | 20–200 | >1.000 = WARNUNG |

---

## Abfall-Benchmarks (kg/MA/Jahr)

| Branchengruppe | Typisch Restmüll | Recyclingquote | Flagge |
|---|---|---|---|
| Büro/Verwaltung | 50–150 | 50–80% | Recycling <30% = HINWEIS |
| Handel | 100–300 | 40–70% | — |
| Hotel/Gastronomie | 200–600 | 30–60% | — |
| Produktion (leicht) | 200–800 | 60–90% | — |
| Produktion (schwer) | 500–5.000 | 50–85% | — |
| Gesundheit | 100–400 (davon Sondermüll relevant!) | 40–70% | Sondermüll-Anteil prüfen |

**Immer prüfen:** Recyclingquote > 100% ist mathematisch unmöglich → KRITISCH.
Recyclingquote = `abfall_recycelt_kg / abfall_gesamt_kg * 100`

---

## HR-Benchmarks

### Fluktuation (Österreich, 2023)

| Sektor | Jährliche Fluktuationsrate | Flagge |
|---|---|---|
| Büro/Verwaltung | 8–15% | >40% = WARNUNG |
| IT/Tech | 10–20% | >50% = WARNUNG |
| Handel | 15–30% | >60% = WARNUNG |
| Hotel/Gastronomie | 30–60% (saisonal!) | >100% = WARNUNG |
| Produktion | 8–18% | >40% = WARNUNG |
| Gesundheit | 10–20% | >50% = WARNUNG |
| Bau | 15–30% | >70% = WARNUNG |

**Saisonbetriebe** (Hotel, Bau, Landwirtschaft): höhere Fluktuation normal.
Immer `meta.wirtschaftssektor` für Kontext heranziehen.

### Krankenstandstage (Österreich-Schnitt)

Österreichischer Gesamtdurchschnitt: ~12,4 Tage/MA/Jahr (Statistik Austria 2023)

| Sektor | Typischer Bereich | Flagge |
|---|---|---|
| Büro/Verwaltung | 8–14 | — |
| Produktion (körperlich) | 14–22 | — |
| Gesundheit/Pflege | 16–25 | — |
| IT/Tech | 6–12 | — |
| Allgemein | 6–25 | <2 = HINWEIS (vielleicht unvollständig) |
| Allgemein | — | >35 = WARNUNG |

### Frauenanteil (Branchentypische Bandbreiten)

| Sektor | Typischer Frauenanteil | Hinweis |
|---|---|---|
| Büro/Verwaltung | 40–65% | — |
| IT/Tech | 15–35% | Abweichung normal, nur bei extremen Werten prüfen |
| Handel | 45–70% | — |
| Bau/Handwerk | 5–20% | — |
| Gesundheit/Pflege | 60–85% | — |
| Produktion Metall | 10–25% | — |
| Hotel/Gastronomie | 40–60% | — |

**Flagge:** Nur dann melden, wenn Frauenanteil 0% oder 100% ist (möglicher
Erfassungsfehler) — ansonsten ist kein Plausibilitätsproblem gegeben, da
Frauenanteil stark betriebsindividuell ist.

### Weiterbildung

Österreichischer Benchmark: 10–25 Std./MA/Jahr (WKÖ-Studie 2022)

| Unternehmensgröße | Typischer Bereich |
|---|---|
| <50 MA | 6–20 Std./MA/Jahr |
| 50–250 MA | 12–30 Std./MA/Jahr |
| >250 MA | 20–50 Std./MA/Jahr |

Flagge: <2 Std./MA/Jahr (außer explizit erklärt) → HINWEIS
Flagge: >200 Std./MA/Jahr → WARNUNG (wahrscheinlich Stunden gesamt statt pro MA)

---

## Spezifische Plausibilitätsprüfungen nach NACE-Gruppe

### Dienstleistungsunternehmen (NACE 60–82)
- B4 Verschmutzung: Typischerweise `n/a` — wenn nicht, Begründung prüfen
- B5 Biodiversität: Typischerweise `n/a` bei Stadtlage — wenn nicht, prüfen
- B6 Wasser: `n/a` oder sehr niedrig — Hochverbrauch wäre ein Befund
- Scope 3: Falls nicht erfasst → akzeptabel, aber Hinweis empfohlen

### Produktionsunternehmen (NACE 10–33)
- B4 Verschmutzung: Muss behandelt werden (auch wenn kein Problem vorhanden)
- B6 Wasser: Muss quantitativ vorhanden sein
- B7 Abfall: Muss quantitativ vorhanden sein
- Scope 1 typischerweise signifikant

### Transportlogistik (NACE 49–52)
- Scope 1 (Fahrzeuge) ist dominante Emissionsquelle — muss vorhanden sein
- Dieselverbrauch in Litern wichtige Ergänzung zu kWh

### Gastronomie/Hotel (NACE 55–56)
- Hoher Wasser- und Lebensmittelabfall relevant
- B7 Abfall besonders wichtig
- Saisonale Schwankungen bei MA und Energie normal

---

## NACE-Code Mapping: Kurzreferenz

| NACE-Bereich | Bezeichnung |
|---|---|
| 01–09 | Land-, Forstwirtschaft, Bergbau |
| 10–33 | Verarbeitendes Gewerbe / Industrie |
| 35 | Energieversorgung |
| 36–39 | Wasser, Abwasser, Entsorgung |
| 41–43 | Bau |
| 45–47 | Handel, Kfz |
| 49–53 | Verkehr, Lagerei |
| 55–56 | Gastgewerbe |
| 58–63 | Information, Kommunikation, IT |
| 64–66 | Finanzdienstleistungen |
| 68 | Grundstücks- und Wohnungswesen |
| 69–75 | Freiberufliche Dienstleistungen |
| 77–82 | Sonstige wirtschaftliche Dienstleistungen |
| 85 | Erziehung und Unterricht |
| 86–88 | Gesundheit, Soziales |
| 90–93 | Kunst, Unterhaltung |
| 94–99 | Sonstige Dienstleistungen |
