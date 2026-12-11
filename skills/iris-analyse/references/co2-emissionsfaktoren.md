# CO₂-Emissionsfaktoren & Berechnungslogik

Alle Faktoren nach GHG Protocol, Stand 2024. Österreichischer Strommix.

---

## Emissionsfaktoren

### Scope 1 — Direkte Emissionen (Fahrzeuge, Heizung)

| Energieträger | Einheit | Faktor | Quelle |
|---|---|---|---|
| Diesel | kg CO₂e / Liter | 2,68 | Umweltbundesamt AT 2024 |
| Benzin | kg CO₂e / Liter | 2,31 | Umweltbundesamt AT 2024 |
| Heizöl leicht | kg CO₂e / Liter | 2,68 | Umweltbundesamt AT 2024 |
| Flüssiggas (LPG) | kg CO₂e / Liter | 1,63 | Umweltbundesamt AT 2024 |
| Erdgas | kg CO₂e / kWh | 0,202 | Österreich-Strommix 2024 |
| Erdgas | kg CO₂e / m³ | 2,02 | (1 m³ ≈ 10 kWh) |
| Holzpellets | kg CO₂e / kg | 0,018 | Biogen, nahezu neutral |

### Scope 2 — Indirekte Emissionen (Strom)

| Energieträger | Einheit | Faktor | Anmerkung |
|---|---|---|---|
| Österr. Strommix (Netz) | kg CO₂e / kWh | 0,127 | AT 2024 (viel Wasserkraft) |
| Vereinfacht für IRIS | kg CO₂e / kWh | **0,10** | Abrundung für KMU-Berechnung |
| Ökostrom (zertifiziert) | kg CO₂e / kWh | 0,000 | Mit Herkunftsnachweis |
| Eigene PV-Anlage | kg CO₂e / kWh | 0,000 | Eigenverbrauch = emissionsfrei |

**Wichtig:** Wenn 100% Ökostrom (Nachweis: Ökostrom-Zertifikat oder Ökostromtarif):
→ Scope 2 = 0 t CO₂e

### Scope 3 — Vorgelagerte/nachgelagerte Emissionen (optional)

Scope 3 wird für IRIS nur erfasst wenn der Kunde es ausdrücklich wünscht oder EcoCockpit es berechnet hat.
Standardmäßig: "Scope 3 nicht im Reporting-Umfang — wird empfohlen ab 2025"

---

## Berechnungsablauf

### Schritt 1: Eingabedaten aus iris_context.json extrahieren

```
Aus co2-Block (wenn vorhanden und validiert):
  co2.gesamtemission_kg_co2e → direkt verwenden
  co2.scope1_kg_co2e, scope2_kg_co2e, scope3_kg_co2e

Aus fragebogen_vsme_basic.b3 (wenn CO2-Block leer/nicht validiert):
  strom_nicht_erneuerbar_kwh → für Scope 2
  strom_erneuerbar_kwh → Ökostrom-Anteil
  brennstoff_nicht_erneuerbar_kwh → aufteilen auf Diesel/Gas (aus Interview)

Aus Interview / Recherche (für Fahrzeugflotte):
  Diesel-Liter: direkt aus co2.quellen_aufschluesselung.diesel_liter
  Benzin-Liter: co2.quellen_aufschluesselung.benzin_liter
  Erdgas-kWh: co2.quellen_aufschluesselung.erdgas_kwh_oder_m3
```

### Schritt 2: Scope-Berechnung

```python
# Scope 1 (Fahrzeuge + Heizung)
scope1_diesel = diesel_liter * 2.68  # kg CO₂e
scope1_benzin = benzin_liter * 2.31  # kg CO₂e
scope1_heizoel = heizoel_liter * 2.68  # kg CO₂e (falls vorhanden)
scope1_gesamt = scope1_diesel + scope1_benzin + scope1_heizoel  # kg CO₂e

# Scope 2 (Strom)
if oekostrom_nachweis:
    scope2_strom = 0
else:
    scope2_strom = strom_kwh * 0.10  # kg CO₂e

# Scope 3 (Erdgas — wird als Scope 3 erfasst wenn zugekauft)
scope3_erdgas = erdgas_kwh * 0.202  # kg CO₂e

# Gesamtemissionen
gesamt_kg = scope1_gesamt + scope2_strom + scope3_erdgas
gesamt_t = gesamt_kg / 1000  # t CO₂e
pro_ma = gesamt_t / mitarbeiter_vze  # t CO₂e/MA
```

### Schritt 3: Verteilungsberechnung (für Pie Chart)

```python
diesel_anteil = scope1_diesel / gesamt_kg * 100  # %
benzin_anteil = scope1_benzin / gesamt_kg * 100  # %
erdgas_anteil = scope3_erdgas / gesamt_kg * 100  # %
strom_anteil = scope2_strom / gesamt_kg * 100  # %
```

---

## Benchmarkwerte für den Vergleich

Branchenspezifische t CO₂e/MA/Jahr (Österreich, Stand 2024):

| Branche (NACE-Klasse) | Durchschnitt | Gut (unteres Quartil) |
|---|---|---|
| Bürodienstleister (69xx-74xx) | 0,8–1,5 | <0,5 |
| Handel (45xx-47xx) | 2,0–4,0 | <1,5 |
| Gastronomie/Hotel (55xx-56xx) | 2,5–5,0 | <2,0 |
| Bau/Handwerk (41xx-43xx) | 3,0–7,0 | <2,5 |
| Leichte Produktion (22xx-28xx) | 5,0–12,0 | <4,0 |
| Schwere Produktion (24xx-25xx) | 10,0–30,0 | <8,0 |
| Transport/Logistik (49xx-52xx) | 15,0–40,0 | <12,0 |

**Anwendung:** NACE-Code aus iris_context.json → entsprechende Zeile → Einordnung

---

## Maßnahmenpotenziale (für Kapitel 5.2)

Standardmäßige Reduktionspotenziale:

| Maßnahme | Reduktionspotenzial | Timeline | Investition |
|---|---|---|---|
| E-Fahrzeug (je Diesel-PKW) | -80-90% Scope 1 Fahrzeug | sofort nutzbar | 5.000-15.000 EUR/Fzg. |
| Photovoltaik (100 kWp) | -50.000-100.000 kWh Strom | 6-12 Monate Bau | 70.000-120.000 EUR |
| Ökostrom-Tarif | -100% Scope 2 | sofort | 0-500 EUR/Jahr Mehrkosten |
| Energieeffizienz (Audit+Maßnahmen) | -10-20% gesamt | 1-2 Jahre | 5.000-50.000 EUR |
| Routenoptimierung | -10-20% Fahrtkilometer | sofort | Software 500-2.000 EUR/Jahr |
| Wärmepumpe statt Gas | -60-80% Erdgas-Emissionen | 3-6 Monate | 20.000-60.000 EUR |
