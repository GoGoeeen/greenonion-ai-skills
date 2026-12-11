# Impact-Potenzial-Rechner: Formeln und Methodik

Basiert auf der GreenOnion ESG-Rechner-Methodik (calculator.greenonion.services).
Alle Potenziale gelten als konservative Schätzungen bei moderaten Verbesserungen.

---

## Grundannahmen und Basisdaten

Aus iris_context.json lesen:
- `meta.umsatz_eur` → Jahresumsatz
- `meta.ma_gesamt_vze` → Mitarbeiter (Vollzeitäquivalente)
- `co2.quellen_aufschluesselung.strom_kwh` → Stromkosten berechenbar
- `fragebogen_vsme_basic.b3_energie_emissionen` → Energieverbrauch

```
Durchschnittliche MA-Kosten (Brutto + Nebenkosten):
  Schätzung: Umsatz × 0,25 / Mitarbeiter
  (Für KMU gilt grob: 25% des Umsatzes = Personalkosten)

  Wenn nicht ausreichend: Branchenschnitt Österreich 2024:
  - Handwerk/Bau: ~42.000 EUR/MA/Jahr
  - Dienstleistung: ~38.000 EUR/MA/Jahr
  - Handel: ~32.000 EUR/MA/Jahr
  - Produktion: ~45.000 EUR/MA/Jahr

Energiekosten schätzen (wenn nicht bekannt):
  Strom: kWh × 0,22 EUR/kWh (AT Gewerbepreis 2024)
  Gas: kWh × 0,08 EUR/kWh
  Diesel: Liter × 1,65 EUR/Liter
```

---

## Potenzial 1: Mitarbeiterzufriedenheit (+2,0%)

**These:** Höhere Mitarbeiterzufriedenheit steigert Produktivität und senkt Krankenstandstage.

```
Produktivitätsgewinn = MA × MA-Kosten × 2,0% × 0,65
  (0,65 = Hebelfaktor: nicht alle Produktivität schlägt direkt auf Umsatz durch)

Krankenstandsreduktion = MA × MA-Kosten × 0,5%
  (Durchschnittlicher AT Krankenstand: ~12 Tage/MA/Jahr; -5% = 0,6 Tage = ~0,3% Kosten)

Fluktuation-Einsparung = falls Fluktuation bekannt:
  Fluktuation-% × MA × 0,5 × MA-Kosten × 0,5
  (Einarbeitung eines MA kostet ~50% Jahresgehalt; Reduktion um 50% → halbe Einsparung)

Gesamt-Potenzial = Produktivitätsgewinn + Krankenstandsreduktion
  (Fluktuation nur wenn Daten vorhanden)
```

**Beispiel:** 35 MA, MA-Kosten 42.000 EUR:
- Produktivität: 35 × 42.000 × 2% × 0,65 = 19.110 EUR
- Krankenstand: 35 × 42.000 × 0,5% = 7.350 EUR
- **Gesamt: ~26.500 EUR/Jahr**

---

## Potenzial 2: Aus- & Weiterbildung (+1 Std/MA/Jahr)

**These:** Schulungsstunden steigern Effizienz und Qualität.

```
Effizienzgewinn = MA × MA-Kosten × (Schulungsstunden / 2000) × Effizienz-Hebel
  (2000 = Jahresarbeitsstunden; Effizienz-Hebel = 0,25 für qualifizierte Fachkräfte)

Bei 1 Std/MA/Jahr:
  Effizienzgewinn = MA × MA-Kosten × (1/2000) × 0,25 = MA × MA-Kosten × 0,0125%

Qualitätsverbesserung (Fehlerreduktion):
  Pauschal: MA × 200 EUR/MA (conservative Schätzung Fehlerkosten-Reduktion)
```

**Beispiel:** 35 MA, MA-Kosten 42.000 EUR:
- Effizienz: 35 × 42.000 × 0,0125% = 184 EUR (sehr konservativ)
- Qualität: 35 × 200 = 7.000 EUR
- **Gesamt: ~7.200 EUR/Jahr**

---

## Potenzial 3: Kundenbindung (+0,5%)

**These:** Nachhaltigkeits-Positionierung verbessert Kundenbindung und Weiterempfehlungen.

```
Kundenbindungs-Anteil = angenommen 40% des Umsatzes = Stammkunden-Umsatz

Kundenbindungsgewinn = Umsatz × 40% × 0,5% × Marge
  (Marge-Annahme: 15% EBIT für KMU)

Alternativ (einfacher): Umsatz × 0,5% × 0,5 = Umsatz × 0,25%
  (0,5% Bindungsverbesserung, davon 50% schlägt durch)
```

**Beispiel:** Umsatz 5,2 Mio EUR:
- Bindungsgewinn: 5.200.000 × 0,25% = 13.000 EUR... aber das ist oft zu hoch
- Konservativ: 5.200.000 × 40% Stammkunden × 0,5% × 15% Marge = 1.560 EUR
- **Gesamt: ~1.500-2.500 EUR/Jahr** (sehr konservativ)

---

## Potenzial 4: Energieeffizienz (+1,0%)

**These:** Effizienzverbesserung bei Energieverbrauch senkt direkte Kosten.

```
Energiekosten berechnen:
  Strom-kWh × 0,22 EUR/kWh + Gas-kWh × 0,08 EUR/kWh + Diesel-l × 1,65 EUR/l

Einsparung = Energiekosten × 1,0%
```

**Beispiel:** 136.840 kWh Strom + 55.028 l Diesel:
- Stromkosten: 136.840 × 0,22 = 30.105 EUR
- Dieselkosten: 55.028 × 1,65 = 90.796 EUR
- Gesamt: 120.901 EUR
- 1% Einsparung = **1.209 EUR/Jahr** (oder gerundet auf 600-1.200 EUR)

---

## Potenzial 5: Kreislaufwirtschaft (+1,0%)

**These:** Materialeffizienz und Recycling reduzieren Materialeinsatz und Entsorgungskosten.

```
Materialkosten schätzen (wenn nicht bekannt):
  Produzendes Gewerbe: Umsatz × 35-50%
  Handel: Umsatz × 60-75%
  Dienstleistung: Umsatz × 5-15%

Einsparung = Materialkosten × 1,0%
  + Entsorgungskosten-Reduktion (pauschal: 200-500 EUR/MA/Jahr → 10% Reduktion)
```

**Beispiel:** Umsatz 5,2 Mio, Materialanteil 40%:
- Materialkosten: 2.080.000 EUR
- 1% Einsparung: 20.800 EUR... zu hoch, da nicht alle Einsparungen realisierbar
- Realisierungsgrad: 15% (KMU ohne Vollautomatisierung)
- Tatsächlich: 20.800 × 15% = 3.120 EUR ≈ **2.500-3.500 EUR/Jahr**

---

## Potenzial 6: Finanzierungsoptimierung

**These:** Bessere ESG-Dokumentation führt zu günstigeren Konditionen bei Banken/Förderungen.

```
Wenn Fremdkapital bekannt (aus Bilanz):
  Fremdkapital = Bilanzsumme × 40-60% (Schätzung KMU)
  Einsparung = Fremdkapital × 0,2-0,4 Basispunkte (0,002%-0,004%)

  Beispiel: 2,5 Mio EUR Fremdkapital × 0,003% = 750 EUR/Jahr Zinseinsparung

Förderungsbonus (konservativ):
  AWS, OeKB, Klimafonds: pauschal 500-2.000 EUR/Jahr an zusätzlichem Förderwert
  (wenn ESG-Dokumentation vorliegt)

Gesamt: **500-2.000 EUR/Jahr**
```

---

## Gesamt-Potenzial

```
Gesamt = Potenzial_1 + Potenzial_2 + Potenzial_3 + Potenzial_4 + Potenzial_5 + Potenzial_6

Ausgabe:
  Gesamt-Potenzial: [EUR]/Jahr bei moderaten Verbesserungen
  Größter Hebel: [Kategorie] mit [EUR]

Disclaimer im Bericht:
  "Diese Potenziale basieren auf branchenüblichen Durchschnittswerten und
   GreenOnion-Analysen vergleichbarer Unternehmen. Sie stellen konservative
   Schätzungen bei moderaten Verbesserungsmaßnahmen dar."
```

---

## KI-Potenziale (Kapitel 4.2)

Typische KI-Anwendungsfälle nach NACE-Sektor:

**Handwerk/Bau (43xx, 41xx, 42xx):**
- Automatisierte Angebotskalkulation: -20-30% Kalkulations-Zeit
- KI-gestützte Projektplanung: -10-15% Projektlaufzeit
- Predictive Maintenance: -15-25% Ausfallzeiten
- Chatbot Kundenservice: -30-50% einfache Anfragen automatisiert

**Handel (45xx-47xx):**
- Bestandsoptimierung: -10-20% Lagerkosten
- Personalisiertes Marketing: +5-15% Conversion
- Rechnungsverarbeitung: -60-80% manueller Aufwand

**Produktion (22xx-28xx):**
- Qualitätskontrolle (Computer Vision): -30-50% Ausschussrate
- Prozessoptimierung: -5-15% Energieverbrauch
- Predictive Maintenance: -15-25% Wartungskosten

**Dienstleistung (69xx-74xx):**
- Dokumentenverarbeitung: -50-70% manueller Aufwand
- Meeting-Transkription und -analyse: -2-4 Std/Woche gespart
- Automatisierte Berichterstellung: -3-5 Std/Woche

**Berechnung Einsparpotenzial (vereinfacht):**
```
Zeitersparnis_EUR = Zeitersparnis_Std_pro_Woche × 52 × MA_betroffen × Stundensatz
Stundensatz KMU AT: 40-80 EUR/Std je nach Qualifikation
```
