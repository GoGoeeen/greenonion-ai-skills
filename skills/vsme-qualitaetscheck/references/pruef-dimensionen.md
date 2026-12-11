# Prüf-Dimensionen: Detailregeln & VSME-Pflichtmatrix

Dieses Dokument enthält die Detailregeln für alle 6 QA-Dimensionen,
die Berechnungsformeln für abgeleitete KPIs und die VSME-Pflichtmatrix.

---

## Berechnungsformeln für abgeleitete KPIs

Diese Formeln werden in D1 (Datentreue) und D5 (Plausibilität) verwendet.

### Energiekennzahlen

```
Gesamtenergie (kWh) =
  strom_erneuerbar_kwh
  + strom_nicht_erneuerbar_kwh
  + brennstoff_erneuerbar_kwh
  + brennstoff_nicht_erneuerbar_kwh

Erneuerbar-Anteil (%) =
  (strom_erneuerbar_kwh + brennstoff_erneuerbar_kwh) / energie_gesamt_kwh * 100

Energieintensität (kWh/MA) = energie_gesamt_kwh / ma_gesamt_fte
```

Toleranz bei Summenprüfung: ±1% (Rundungsdifferenzen)

### THG-Emissionen

```
GHG Gesamt (t CO₂e) = ghg_scope1_tco2e + ghg_scope2_location_tco2e
  (+ ghg_scope3_tco2e wenn erfasst)

GHG-Intensität (t CO₂e / Mio. EUR Umsatz) =
  ghg_gesamt_tco2e / umsatz_eur * 1.000.000

GHG-Intensität (t CO₂e / MA) = ghg_gesamt_tco2e / ma_gesamt_fte

Emissionsfaktor Strom (Österreich 2023) = 0,132 kg CO₂e/kWh (Strommix AT)
Emissionsfaktor Erdgas = 0,202 kg CO₂e/kWh
Emissionsfaktor Diesel = 0,266 kg CO₂e/kWh
```

Wenn GHG-Scope 2 location-based verwendet: muss Österreich-Strommix (0,132) genutzt werden.

### HR-Kennzahlen

```
Frauenanteil (%) = ma_weiblich / ma_gesamt_koepfe * 100

Fluktuationsrate (%) = fluktuation_austritte / ø_bestand * 100
  ø_bestand = (MA_Jahresbeginn + MA_Jahresende) / 2
  Falls ø_bestand nicht verfügbar: ma_gesamt_koepfe als Näherung

Krankenstand (%) = krankenstand_tage_gesamt / (ma_gesamt_koepfe * Arbeitstage_Jahr) * 100
  Arbeitstage_Jahr = 250 (Standardannahme)

Weiterbildung pro MA (Std.) = weiterbildung_std_gesamt / ma_gesamt_koepfe
```

### Abfall

```
Recyclingquote (%) = abfall_recycelt_kg / abfall_gesamt_kg * 100
  Pflichtprüfung: Recyclingquote darf nie >100% sein

Sondermüll-Anteil (%) = abfall_sondermuell_kg / abfall_gesamt_kg * 100
```

### Gender Pay Gap

```
GPG (%) = (Durchschnittslohn_männlich - Durchschnittslohn_weiblich) / Durchschnittslohn_männlich * 100
  Positiver Wert: Männer verdienen mehr
  Negativer Wert: Frauen verdienen mehr (selten, aber möglich)
```

---

## D1 Datentreue: Feld-zu-Kapitel-Mapping

### Welches JSON-Feld erscheint in welchem Kapitel?

| JSON-Feld | Erscheint typischerweise in | Prüfhinweis |
|---|---|---|
| meta.firma | Alle Kapitel | Schreibweise exakt gleich? |
| meta.ma_gesamt_fte | Kap. 1.1, Kap. 7 (B1) | FTE ≠ Köpfe beachten |
| b8.ma_gesamt_koepfe | Kap. 5b, Kap. 7 (B8) | Köpfe ≠ FTE beachten |
| b8.ma_maennlich / ma_weiblich | Kap. 5b, Kap. 7 | Summe == ma_gesamt_koepfe? |
| b3.energie_gesamt_kwh | Kap. 5a, Kap. 7 | Einheit kWh korrekt? |
| b3.ghg_gesamt_tco2e | Kap. 5a, Kap. 7 | Einheit t CO₂e korrekt? |
| b3.ghg_scope1_tco2e | Kap. 5a, Kap. 7 | Teilwert von Gesamt |
| b3.ghg_scope2_location_tco2e | Kap. 5a, Kap. 7 | Teilwert von Gesamt |
| b6.wasserverbrauch_m3 | Kap. 5a (wenn E-Thema), Kap. 7 | Einheit m³? |
| b7.abfall_gesamt_kg | Kap. 5a (wenn E-Thema), Kap. 7 | Einheit kg oder Tonnen? |
| b7.abfall_recycling_quote | Kap. 5a, Kap. 7 | Korrekt berechnet? |
| b9.arbeitsunfaelle_anzahl | Kap. 5b, Kap. 7 | Absolute Zahl, nicht Rate |
| b9.krankenstand_tage_pro_ma | Kap. 5b, Kap. 7 | Tage pro MA pro Jahr |
| b10.weiterbildung_std_pro_ma | Kap. 5b, Kap. 7 | Stunden pro MA (nicht gesamt) |
| b10.gender_pay_gap | Kap. 5b, Kap. 7 | Vorzeichen + Einheit % |
| b11.korruption_verurteilungen | Kap. 5c, Kap. 7 | Muss 0 sein wenn keine |
| esg_ziele_massnahmen.ziele[].kpi | Kap. 4, Kap. 5, Kap. 6 | KPI-Name konsistent? |
| esg_ziele_massnahmen.ziele[].ziel_datum | Kap. 4, Kap. 6 | Datum konsistent? |
| stakeholder[].interesse_score | Kap. 2 | Score 1-10 korrekt? |

### Typische Fehlerquellen

1. **kWh vs. MWh**: Energieerechnungen kommen oft in kWh, Statistiken in MWh.
   Prüfe: 1 MWh = 1.000 kWh.
   Indiz für Fehler: Bürobetrieb mit 50 MA meldet 50.000 MWh → wahrscheinlich kWh gemeint.

2. **VZÄ (FTE) vs. Köpfe**: VSME-B1 verlangt VZÄ, B8 verlangt Köpfe.
   Prüfe ob Kapitel 1 und Kapitel 7 unterschiedliche Zahlen haben und ob das korrekt ist.

3. **Absolute vs. relative Kennzahlen**:
   Weiterbildung gesamt (1.200 Std.) vs. pro MA (24 Std.) — was steht im Bericht?

4. **Basisjahr bei Emissionen**: THG-Wert bezieht sich auf welches Jahr?
   Wenn Basisjahr ≠ Berichtsjahr: im Bericht explizit erwähnt?

5. **Fallback-Wert als verifizierter Wert dargestellt**:
   Wenn `_quelle: "FALLBACK: Interview"` → Bericht darf nicht implizieren, dass das
   ein gemessener Wert ist.

---

## D2 Logik: Prüf-Trigger-Wörter

Folgende Formulierungen im Bericht immer auf logische Basis prüfen:

### Trigger für D2a (Richtungsaussagen)
- "wir reduzieren...", "kontinuierliche Verbesserung", "positiver Trend"
- "bereits erreicht", "konnte gesenkt werden", "verbessert sich"
→ Prüfe: Gibt es Ist-Wert + Zielwert + Zeitraum im JSON?

### Trigger für D2b (Kausalitäten)
- "durch [Maßnahme] konnten wir [Ergebnis] erreichen"
- "dank [Initiative] wurde [KPI] verbessert"
→ Prüfe: Ist Maßnahme in `massnahmen[]`? Ist Ergebnis belegbar?

### Trigger für D2d (Superlative)
- "führend", "einzigartig", "besonders", "ausgezeichnet", "beispielhaft"
- "höchste Qualität", "beste Arbeitsbedingungen", "nachhaltiger als"
→ Prüfe: Externer Beleg (Zertifikat, Auszeichnung, Benchmark) in JSON?

---

## D3 Ziel-Kohärenz: Vollständigkeits-Matrix

### Prüfschema je wesentlichem Thema

Für jedes Element in `wesentliche_themen[]` prüfe:

```
Thema: [thema_name] | Kategorie: [E/S/G] | DM-Score: [score]

Kapitel 5 Behandlung:
  ✅/❌  Dedizierter Abschnitt in Kap. 5a/5b/5c vorhanden?
  ✅/❌  Ist-Zustand beschrieben (qualitativ oder quantitativ)?
  ✅/❌  Mind. 1 Ziel mit KPI vorhanden?
  ✅/❌  Mind. 1 konkrete Maßnahme vorhanden?
  ✅/❌  Ziel hat Zeitrahmen (Datum)?

SMART-Check des primären Ziels:
  S - Spezifisch (KPI klar):     ✅/❌
  M - Messbar (Ist-Wert/Baseline): ✅/❌
  A - Ambitioniert/Erreichbar:   ✅/❌/?
  R - Relevant für Thema:        ✅/❌
  T - Terminiert (Datum):        ✅/❌
```

Fehlende ✅ bei Pflichtpunkten (Abschnitt, Ziel, Maßnahme) → KRITISCH
Fehlende SMART-Kriterien (S, M, T) → WARNUNG
A schwer beurteilbar → im Report als HINWEIS mit Einschätzung

### Hochpriorität-Themen

Themen mit `dm_score >= 7` oder `dm_score >= 0,7` (je nach Skalierung):
Diese müssen besonders gründlich behandelt sein. Minimale Behandlung
bei Hochpriorität-Themen → immer WARNUNG.

---

## D4 VSME-Vollständigkeits-Pflichtmatrix

### Basic-Modul Mindestanforderungen

| VSME-Punkt | Pflicht | Im Bericht prüfen |
|---|---|---|
| B1: Unternehmensname + Rechtsform | ✓ KRITISCH | Kap. 1.1 + Kap. 7 |
| B1: NACE-Sektorcode | ✓ | Kap. 1.1 oder Kap. 7 |
| B1: Hauptsitz + Berichtsgrenze | ✓ KRITISCH | Kap. 1.1 |
| B1: Berichtsjahr | ✓ KRITISCH | Deckblatt / Kap. 1 |
| B1: Mitarbeiterzahl (VZÄ) | ✓ KRITISCH | Kap. 1.1 + Kap. 7 |
| B2: Für jedes wesentliche Thema Praktiken/Richtlinien | ✓ | Kap. 5 je Thema |
| B2: Nicht-wesentliche Themen: Begründung | Empf. | Kap. 3 oder Kap. 5 |
| B3: Energie gesamt kWh ODER GHG gesamt tCO₂e | ✓ KRITISCH | Kap. 5a + Kap. 7 |
| B3: Erneuerbar/nicht-erneuerbar Aufteilung | ✓ | Kap. 5a + Kap. 7 |
| B4: Verschmutzung (oder n/a + Begründung) | ✓ | Kap. 5a oder Kap. 7 |
| B5: Biodiversität (oder n/a + Begründung) | ✓ | Kap. 5a oder Kap. 7 |
| B6: Wasser (oder n/a + Begründung) | ✓ | Kap. 5a oder Kap. 7 |
| B7: Abfall quantitativ (oder n/a) | ✓ | Kap. 5a + Kap. 7 |
| B8: MA gesamt + Vollzeit/Teilzeit + Geschlecht | ✓ KRITISCH | Kap. 5b + Kap. 7 |
| B9: Arbeitsunfälle + Gesundheitsschutz | ✓ | Kap. 5b + Kap. 7 |
| B10: Weiterbildung (qualitativ mind.) | ✓ | Kap. 5b + Kap. 7 |
| B11: Korruption/Bußgelder (auch wenn 0) | ✓ | Kap. 5c + Kap. 7 |
| Kap. 7 Anhang-Tabelle: Alle B1–B11 | ✓ | Kap. 7 |
| Kap. 7: Keine leeren Felder ohne n.v. | ✓ | Kap. 7 |

### n/a-Regel

Folgende Punkte dürfen als n/a ausgewiesen werden — aber NUR mit Begründung:
- B4 Verschmutzung: n/a wenn kein produzierendes Gewerbe + keine Chemikalien
- B5 Biodiversität: n/a wenn Stadtlage, kein Grundstückseigentum
- B6 Wasser: n/a wenn reiner Bürobetrieb mit vernachlässigbarem Verbrauch
- B3 Scope 3: optional, aber bei >250 MA empfohlen

### Comprehensive-Modul (C1–C9)

Nur wenn `meta.vsme_scope == "comprehensive"`:
Dann müssen C1–C9 analog zu B geprüft werden.
C3 THG-Reduktionsziel: muss vorhanden sein.

---

## D5 Plausibilität: Prüfroutine

### Schritt-für-Schritt-Vorgehen

1. **NACE-Code auslesen** aus `meta.nace_code`
2. **Branchengruppe zuordnen** (siehe `industrie-benchmarks.md`)
3. **Firmengröße ermitteln**: `ma_gesamt_fte`
4. **Normierungsbasis wählen**: kWh/MA, t CO₂e/MA, m³/MA, kg/MA

Für jeden verfügbaren KPI:

```python
# Pseudocode der Prüflogik
wert = json_feld_wert
einheit_pro_ma = wert / ma_gesamt_fte
benchmark = lade_benchmark(nace_gruppe, kpi)

abweichung_faktor = max(einheit_pro_ma / benchmark.typisch_hoch,
                        benchmark.typisch_niedrig / einheit_pro_ma)

if abweichung_faktor > 5:
    schweregrad = KRITISCH (wahrscheinlich Einheitenfehler)
elif abweichung_faktor > 2:
    schweregrad = WARNUNG (stark abweichend, Kontext prüfen)
elif abweichung_faktor > 1.5:
    schweregrad = HINWEIS (leicht abweichend, erwähnenswert)
else:
    pass  # OK
```

5. **Kontextprüfung vor Meldung**: Gibt es im JSON eine Erklärung?
   - Produktionsbetrieb mit hohem Energiebedarf?
   - Mehrschichtbetrieb?
   - Standortbesonderheit?
   → Falls ja: Schweregrad um eine Stufe reduzieren

6. **Einheitenfehler-Indizien**:
   Wenn Abweichung >10x: fast immer Einheitenfehler (kWh vs. MWh, kg vs. t)
   → Immer KRITISCH, egal ob Kontext vorliegt

---

## D6 Ziel-Ambition: Bewertungsraster

### THG-Reduktionsziele

| Reduktion pro Jahr | Bewertung |
|---|---|
| Keine Reduktion (Ziel = Ist) | HINWEIS — Keine Ambition |
| <1% p.a. | HINWEIS — Sehr niedrig |
| 1–3% p.a. | OK — Basisambition |
| 4–7% p.a. | Gut — Science-Based konform |
| >7% p.a. | Hoch — Besonders ambitioniert |
| >30% p.a. | WARNUNG — Prüfen ob realistisch |

### Allgemeine KPI-Ziele

| Veränderung zum Ist | Bewertung |
|---|---|
| 0% (Ziel = Ist) | HINWEIS wenn kein Erhaltungsziel begründet |
| <5% Verbesserung in >3 Jahren | HINWEIS — Sehr niedrig |
| 5–20% in 2–5 Jahren | OK — Realistisch |
| >50% in <1 Jahr | WARNUNG — Prüfen ob realistisch |
| Zieljahr in der Vergangenheit | KRITISCH — Sofort korrigieren |
| Kein Zieljahr | WARNUNG |

---

## Schweregrad-Definitionen (Zusammenfassung)

### 🔴 KRITISCH
Muss vor DOCX-Generierung behoben werden. Betrifft:
- Falsche Zahlen im Bericht (D1)
- Halluzinierte Werte (null-Feld als echter Wert)
- Fehlende VSME-Pflichtdisclosures (D4)
- Wesentliches Thema ohne Behandlung im Bericht (D3)
- Direkte Widersprüche zwischen Kapiteln (D2)
- Zieljahr in der Vergangenheit (D6)
- Einheitenfehler (D5 >10x Abweichung)
- Recyclingquote >100% (mathematisch unmöglich)

### 🟡 WARNUNG
Sollte vor Kundenabgabe korrigiert werden. Betrifft:
- Fallback-Werte als verifiziert dargestellt (D1)
- Nicht belegte Superlative (D2)
- Fehlendes SMART-Kriterium bei Zielen (D3)
- KPI-Wert >200% Abweichung vom Benchmark ohne Erklärung (D5)
- Kein Zieljahr bei ESG-Zielen (D6)
- B4/B5/B6 ohne n/a-Begründung (D4)

### 🔵 HINWEIS
Optional zu verbessern, kein Blockierungsgrund. Betrifft:
- Unklare Bezugsjahre (D1)
- Logische Schwächen ohne direkten Widerspruch (D2)
- Fehlende SMART-Kriterien A oder R (D3)
- Plausibilitätsabweichung <200% (D5)
- Sehr niedrige Ziel-Ambition (D6)

---

## Befund-Dokumentations-Template

Für jeden Befund im QA-Report:

```
BEFUND-[ID]: [Kurztitel]
Dimension:    D[N] | [Dimensionsname]
Schweregrad:  KRITISCH / WARNUNG / HINWEIS
Kapitel:      [Kapitelbezeichnung]
Fundstelle:   [Konkreter Satz oder Tabellenzeile]
Befund:       [Was genau falsch/inkonsistent ist]
JSON-Referenz: [Feldname] = [Wert aus master_data.json]
Bericht-Wert: [Wie es im Bericht steht]
Empfehlung:   [Konkrete Korrektur-Anweisung]
```
