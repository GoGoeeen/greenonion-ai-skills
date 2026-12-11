# VSME KPI-Katalog: Extraktions-Checkliste

Dieser Katalog listet alle VSME-Felder (Basic B1-B11 + Comprehensive C1-C9) mit
Datentyp, Einheit und Hinweisen, in welchen Dokumenttypen man diese typischerweise findet.

Verwendung: In Phase 1c als Checkliste für die systematische Dokument-Extraktion.
Status-Werte: ✅ verifiziert | 🔄 teilweise | ❌ fehlt | n/a nicht zutreffend

---

## BASIS MODUL (B1–B11)

### B1 – Grundlage der Berichterstellung

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Firma / Unternehmensname | Text | — | Firmenpräsentation, Impressum, Jahresabschluss |
| NACE-Sektorcode | Code | z.B. 43.34-1 | Firmenpräsentation, WKO-Auszug, Jahresabschluss |
| Gesellschaftsform | Text | GmbH/AG/... | Firmenpräsentation, Handelsregister-Auszug |
| Hauptsitz | Text | Ort, Land | Firmenpräsentation, Impressum |
| Weitere Standorte | Text/Bool | — | Firmenpräsentation, Organigramm |
| Bilanzsumme (EUR) | Zahl | EUR | Jahresabschluss, Bilanz |
| Umsatz (EUR) | Zahl | EUR | Jahresabschluss, GuV |
| Mitarbeiter (VZÄ) | Zahl | Vollzeitäquivalente | Jahresabschluss, HR-Auswertung |
| Nachhaltigkeitslabels/-zertifikate | Text/Bool | — | Zertifikate, QM-Handbuch, Firmenpräsentation |

### B2 – Praktiken, Richtlinien und künftige Initiativen

Für jedes der 10 Themen: Ja/Nein + Freitext-Beschreibung der Maßnahmen.

| Thema | ESG | Typische Quelle |
|---|---|---|
| Klimawandel (THG-Reduktion, Klimarisiken) | E | CO2-Report, Energiestrategie, Nachhaltigkeitsdoku |
| Verschmutzung (Luft, Wasser, Boden) | E | Umweltbericht, ISO 14001, QM-Handbuch |
| Schutz Wasserressourcen | E | Umweltbericht, Wassermanagement-Konzept |
| Biodiversität / Ökosysteme | E | Umweltbericht, Standortanalyse |
| Kreislaufwirtschaft (Recycling, Abfall) | E | Entsorgungskonzept, Umweltbericht, QM-Handbuch |
| Eigene Mitarbeiter (Arbeitsbedingungen) | S | HR-Richtlinien, Betriebsvereinbarungen, Handbuch |
| Arbeiter in Zulieferbetrieben | S | Lieferantenkodex, Einkaufsrichtlinien |
| Betroffene Bevölkerungsgruppen | S | CSR-Bericht, Community-Engagement-Konzept |
| Verbraucher / Kunden | S | Produktdatenblätter, Kundenrichtlinien, AGB |
| Geschäftspraktiken (Anti-Korruption) | G | Compliance-Handbuch, Code of Conduct |

### B3 – Energie und Treibhausgasemissionen

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Strom aus erneuerbaren Quellen | Zahl | kWh/Jahr | Energierechnung (Ökostrom-Nachweis), PV-Abrechnung |
| Strom aus nicht-erneuerbaren Quellen | Zahl | kWh/Jahr | Energierechnung Netzstrom |
| Brennstoffe aus erneuerbaren Quellen | Zahl | kWh/Jahr | Holzpellets-Rechnung, Biogas-Abrechnung |
| Brennstoffe aus nicht-erneuerbaren Quellen | Zahl | kWh/Jahr | Gasrechnung (×10 für kWh), Heizölrechnung, Dieselrechnung |
| CO2-Fußabdruck Scope 1 (direkt) | Zahl | t CO2e | CO2-Report (EcoCockpit) |
| CO2-Fußabdruck Scope 2 (indirekt Energie) | Zahl | t CO2e | CO2-Report (EcoCockpit) |
| CO2-Fußabdruck Scope 3 (Lieferkette) | Zahl/n.a. | t CO2e | CO2-Report (falls erfasst) |
| GHG-Intensität | Zahl | t CO2e / EUR Umsatz | Berechnet aus Gesamt-CO2 / Umsatz |

**Einheiten-Konvertierung:**
- 1 m³ Erdgas ≈ 10 kWh (Heizwert)
- 1 MWh = 1.000 kWh
- Liter Diesel × 0,74 kg/l × 2,65 kg CO2/kg = kg CO2e (Näherung)

### B4 – Verschmutzung

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Luft-/Wasser-/Bodenverschmutzung gemeldet | Bool | — | Behördliche Meldungen, Umweltbericht |
| Schadstoff-Arten und Mengen | Text | — | Emissionsregister, Umweltbericht |
| Nicht zutreffend + Begründung | Bool+Text | — | Aus Geschäftsmodell ableitbar (z.B. Bürobetrieb) |

**n/a-Indikator:** Dienstleistungsunternehmen ohne Produktion, Bürobetriebe,
Handelsunternehmen → typischerweise n/a.

### B5 – Biodiversität und Ökosysteme

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Standort(e) in/nahe Schutzgebieten | Bool | — | Gemeinde, Naturschutzbehörde, Google Maps |
| Gesamtfläche Unternehmensgelände | Zahl | m² | Grundbuchauszug, Mietvertrag, Firmenpräsentation |
| Versiegelte Fläche | Zahl | m² | Bauplan, Grundbuch |
| Nicht zutreffend + Begründung | Bool+Text | — | Standort-Prüfung |

**n/a-Indikator:** Stadtlage ohne Naturflächen, Gewerbegebiet ohne Schutzgebietsnähe.

### B6 – Wasser und Meeresressourcen

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Wasserbezug | Zahl | m³/Jahr | Wasserrechnung, Betriebswasserzähler |
| Wasserverbrauch | Zahl | m³/Jahr | Wasserrechnung |
| Prozesse mit hohem Wasserverbrauch | Bool+Text | — | Betriebsbeschreibung, QM-Handbuch |
| Nicht zutreffend + Begründung | Bool+Text | — | Bürobetrieb, sehr geringer Verbrauch |

### B7 – Ressourcennutzung, Kreislaufwirtschaft und Abfall

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Wesentliche Materialflüsse | Text | m²/lfm/kg | Firmenpräsentation, Einkaufsdaten |
| Herkömmlicher Abfall | Zahl | kg/Jahr | Entsorgungsnachweis, Müllrechnung |
| Sondermüll | Zahl | kg/Jahr | Sondermüll-Entsorgungsnachweis |
| Recycling / Wiederverwendung | Zahl | kg/Jahr | Entsorgungsnachweis, Recyclingunternehmen |
| Recyclingquote | Zahl | % | Berechnet: Recycling / Gesamtabfall × 100 |

### B8 – Merkmale der Belegschaft

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| MA gesamt (Köpfe) | Zahl | Personen | Lohnliste, HR-Auswertung, Jahresabschluss |
| MA Vollzeit | Zahl | Personen | HR-Auswertung, Lohnliste |
| MA Teilzeit | Zahl | Personen | HR-Auswertung, Lohnliste |
| MA unbefristet | Zahl | Personen | HR-Auswertung |
| MA befristet | Zahl | Personen | HR-Auswertung |
| MA männlich | Zahl | Personen | HR-Auswertung, Lohnliste |
| MA weiblich | Zahl | Personen | HR-Auswertung, Lohnliste |
| MA in Führungspositionen gesamt | Zahl | Personen | Organigramm, HR-Auswertung |
| MA in Führungspositionen weiblich | Zahl | Personen | Organigramm, HR-Auswertung |
| Fluktuation: Eintritte | Zahl | Personen/Jahr | HR-Auswertung (ab 50 MA verpflichtend) |
| Fluktuation: Austritte | Zahl | Personen/Jahr | HR-Auswertung (ab 50 MA verpflichtend) |

**Berechnung Fluktuation:** Austritte / Ø-Bestand × 100 = %
Ø-Bestand = (MA Jahresbeginn + MA Jahresende) / 2

### B9 – Gesundheit und Sicherheit der Belegschaft

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Meldepflichtige Arbeitsunfälle | Zahl | Anzahl/Jahr | AUVA-Meldung, Betriebliche Unfallstatistik |
| Tödliche Arbeitsunfälle | Zahl | Anzahl/Jahr | AUVA-Meldung |
| Krankenstandstage | Zahl | Tage/Jahr | HR-Auswertung, Lohnabrechnung |
| Gesundheitsschutzmaßnahmen | Text | — | QM-Handbuch, Sicherheitskonzept, Betriebsvereinbarung |

### B10 – Vergütung und Schulungen

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Weiterbildungsstunden gesamt | Zahl | Stunden/Jahr | HR-Auswertung, Schulungsnachweise |
| Weiterbildungsstunden männlich | Zahl | Stunden/Jahr | HR-Auswertung, Schulungsnachweise |
| Weiterbildungsstunden weiblich | Zahl | Stunden/Jahr | HR-Auswertung, Schulungsnachweise |
| Gender Pay Gap | Zahl/n.a. | % | Lohnanalyse (ab 50 MA relevant) |
| Mindestlohn-Einhaltung | Bool | — | Kollektivvertrag, Lohnabrechnung |
| Tarifvertrag / Kollektivvertrag | Bool+Text | — | HR, Geschäftsleitung |

### B11 – Korruption und Bestechung

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Verurteilungen wegen Korruption | Zahl | Anzahl | GF-Aussage, öffentliche Quellen |
| Bußgelder (EUR) | Zahl | EUR | GF-Aussage, Buchhaltung |
| Anti-Korruption Maßnahmen | Text | — | Compliance-Handbuch, Code of Conduct |

---

## ERWEITERTES MODUL (C1–C9) — optional, freiwillig

### C1 – Übergangspraktiken

| KPI | Typ | Typische Quelle |
|---|---|---|
| Übergangsplan zur Klimaneutralität | Bool+Text | Klimastrategie, GF-Interview |
| THG-Reduktionsziele (Jahr, Baseline, Ziel) | Struct | Klimastrategie |
| Klimabezogene Risiken (physisch + Transition) | Text | Risikobewertung, GF-Interview |

### C2 – Energie (Detail)

| KPI | Typ | Einheit | Typische Quelle |
|---|---|---|---|
| Strom gesamt | Zahl | kWh | Energierechnung |
| Erdgas | Zahl | kWh | Gasrechnung |
| Diesel (Fahrzeuge + Heizung) | Zahl | Liter | Tankbelege, Heizrechnung |
| Benzin | Zahl | Liter | Tankbelege |
| Scope 1 THG | Zahl | t CO2e | CO2-Report |
| Scope 2 THG | Zahl | t CO2e | CO2-Report |

### C3 – Verschmutzung (Detail)

Nur relevant wenn tatsächliche Schadstoffemissionen vorhanden (Produktion, Chemikalien).

### C4 – Biodiversität (Detail)

Nur relevant wenn Standort in/nahe Schutzgebieten.

### C5 – Wasser (Detail)

Nur relevant wenn wesentlicher Wasserverbrauch vorhanden.

### C6 & C7 – Ressourcennutzung und Belegschaft (Detail)

| KPI | Typ | Typische Quelle |
|---|---|---|
| Menschenrechtspolitik vorhanden | Bool | Compliance-Handbuch, Code of Conduct |
| Kinderarbeit Richtlinie | Bool | — |
| Zwangsarbeit Richtlinie | Bool | — |
| Menschenhandel Richtlinie | Bool | — |
| Diskriminierung Richtlinie | Bool | — |
| Betriebsunfall Vorsorge | Bool | — |
| Beschwerde-Möglichkeit Mitarbeiter | Bool+Text | Betriebsvereinbarung, HR-Handbuch |
| Bestätigte Menschenrechtsvorfälle | Zahl | — | GF-Aussage |
| Leiharbeiter-Anteil | Zahl | % | HR-Auswertung (ab 50 MA) |
| Freiberufler-Anteil | Zahl | % | Buchhaltung (ab 50 MA) |

### C8 – Gesundheit und Sicherheit (Detail)

Erweiterte Angaben wenn > 50 Mitarbeiter.

### C9 – Stakeholder in der Wertschöpfungskette

| KPI | Typ | Typische Quelle |
|---|---|---|
| Formaler Prozess zur Stakeholder-Identifikation | Bool+Text | Governance-Doku, QM |
| Umsätze in sensiblen Sektoren | Zahl | EUR | Buchhaltung (Waffen, Tabak, fossile Energien...) |
| Leitungsorgan gesamt | Zahl | Personen | Firmenbuch, Organigramm |
| Leitungsorgan weiblich | Zahl | Personen | Firmenbuch, Organigramm |

---

## Extraktions-Priorität für die Gap-Analyse

**Rot (Pflicht — ohne diese kein VSME-Basis-Bericht):**
B1 (alle Stammdaten), B3 (Energie + GHG), B8 (Belegschaft Basis)

**Gelb (Empfohlen — fehlt → Platzhalter "n.v." im Bericht, aber Qualitätsabzug):**
B2 (alle 10 Themen), B7 (Abfall), B9 (Unfälle), B10 (Schulungen), B11 (Korruption)

**Grün (Optional — VSME Comprehensive, nur wenn Kunde es möchte):**
C1-C9

**Automatisch n/a (nicht im Fragebogen):**
B4, B5 → für Dienstleistungsunternehmen ohne Produktion / Stadtlage
B6 → für Bürobetriebe mit minimalem Wasserverbrauch
