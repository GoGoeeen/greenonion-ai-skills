# VSME Vollständige Feldliste (B1–B11, C1–C9)

## BASIS MODUL

### B1: Grundlage der Berichterstellung
| Feld | Beschreibung | Einheit | Kritisch |
|------|-------------|---------|----------|
| firma | Unternehmensname | Text | ✓ |
| rechtsform | GmbH / AG / etc. | Text | ✓ |
| wirtschaftssektor | Branche (NACE-Code wenn möglich) | Text | ✓ |
| hauptsitz | Stadt, Land | Text | ✓ |
| weitere_standorte | Adressen weiterer Standorte | Text | – |
| berichtsjahr | Geschäftsjahr des Berichts | Jahr | ✓ |
| berichtsgrenze | Welche Einheiten sind eingeschlossen | Text | ✓ |
| bilanzsumme | Bilanzsumme letztes Geschäftsjahr | EUR | – |
| umsatz | Jahresumsatz | EUR | – |
| ma_gesamt | Mitarbeiter gesamt (FTE) | Anzahl | ✓ |
| gf_name | Name Geschäftsführer/in | Text | – |
| gruendungsjahr | Gründungsjahr | Jahr | – |

### B2: Praktiken, Richtlinien und Initiativen
Für jedes wesentliche Thema: aktuelle Praktiken, bestehende Richtlinien, geplante Initiativen

| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| b2_klimawandel | Praktiken/Richtlinien Klimawandel (E) | Text/Qualitativ |
| b2_verschmutzung | Praktiken/Richtlinien Verschmutzung (E) | Text/Qualitativ |
| b2_wasser | Praktiken/Richtlinien Wasser (E) | Text/Qualitativ |
| b2_biodiversitaet | Praktiken/Richtlinien Biodiversität (E) | Text/Qualitativ |
| b2_kreislaufwirtschaft | Praktiken/Richtlinien Kreislaufwirtschaft (E) | Text/Qualitativ |
| b2_eigene_mitarbeiter | Praktiken/Richtlinien eigene Mitarbeiter (S) | Text/Qualitativ |
| b2_lieferkette_mitarbeiter | Praktiken/Richtlinien Lieferkette (S) | Text/Qualitativ |
| b2_betroffene_bevoelkerung | Praktiken/Richtlinien Bevölkerung (S) | Text/Qualitativ |
| b2_verbraucher | Praktiken/Richtlinien Verbraucher/Kunden (S) | Text/Qualitativ |
| b2_geschaeftspraktiken | Praktiken/Richtlinien Geschäftspraktiken (G) | Text/Qualitativ |

### B3: Energie und Treibhausgasemissionen
| Feld | Beschreibung | Einheit | Kritisch |
|------|-------------|---------|----------|
| strom_erneuerbar_kwh | Strom aus erneuerbaren Quellen | kWh/Jahr | ✓ |
| strom_nicht_erneuerbar_kwh | Strom aus nicht-erneuerbaren Quellen | kWh/Jahr | ✓ |
| strom_gesamt_kwh | Gesamtstromverbrauch | kWh/Jahr | ✓ |
| brennstoff_erneuerbar_kwh | Brennstoffe erneuerbar (Biomasse etc.) | kWh/Jahr | – |
| brennstoff_nicht_erneuerbar_kwh | Brennstoffe fossil (Erdgas, Öl, Diesel) | kWh/Jahr | – |
| energie_gesamt_kwh | Gesamtenergieverbrauch | kWh/Jahr | ✓ |
| ghg_scope1_tco2e | THG Scope 1 (direkte Emissionen) | t CO₂e/Jahr | ✓ |
| ghg_scope2_location_tco2e | THG Scope 2 location-based | t CO₂e/Jahr | ✓ |
| ghg_scope2_market_tco2e | THG Scope 2 market-based | t CO₂e/Jahr | – |
| ghg_scope3_tco2e | THG Scope 3 (gesamt, falls verfügbar) | t CO₂e/Jahr | – |
| ghg_gesamt_tco2e | THG Gesamtemissionen | t CO₂e/Jahr | ✓ |
| ghg_intensity | THG-Intensität | t CO₂e / EUR Umsatz | – |
| emissionsfaktor_strom | Verwendeter Emissionsfaktor Strom | kg CO₂e/kWh | – |
| basisjahr_emissionen | Basisjahr für Emissionsvergleich | Jahr | – |

### B4: Verschmutzung von Luft, Wasser und Boden
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| luftverschmutzung_beschreibung | Schadstoffemissionen Luft (qualitativ) | Text |
| wasserschadstoffe_beschreibung | Einleitungen in Gewässer | Text |
| bodenkontamination_beschreibung | Bodenverunreinigungen | Text |
| b4_nicht_zutreffend_begruendung | Falls nicht zutreffend: Begründung | Text |

### B5: Biodiversität
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| standort_flaeche_m2 | Gesamtfläche des/der Standorte | m² |
| versiegelte_flaeche_m2 | Versiegelte Fläche | m² |
| naturnahe_flaeche_m2 | Naturnahe/begrünte Fläche | m² |
| naehe_schutzgebiete | Nähe zu Schutzgebieten | Ja/Nein + Text |
| b5_nicht_zutreffend_begruendung | Falls nicht zutreffend: Begründung | Text |

### B6: Wasser
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| wasserbezug_m3 | Wasserbezug gesamt | m³/Jahr |
| wasserverbrauch_m3 | Wasserverbrauch | m³/Jahr |
| wasserquelle | Quelle (Gemeinde, Brunnen, etc.) | Text |
| wasserrueckgabe_m3 | Rückgabe an Gewässer/Kanalisation | m³/Jahr |
| wasserstress_region | Region mit Wasserstress? | Ja/Nein |
| b6_nicht_zutreffend_begruendung | Falls nicht zutreffend: Begründung | Text |

### B7: Ressourcennutzung, Kreislaufwirtschaft, Abfall
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| abfall_gesamt_kg | Abfallmenge gesamt | kg/Jahr |
| abfall_sondermuell_kg | Davon Sondermüll/gefährlicher Abfall | kg/Jahr |
| abfall_recycelt_kg | Davon recycelt/verwertet | kg/Jahr |
| abfall_recycling_quote | Recyclingquote | % |
| hauptabfallstroeme | Beschreibung Hauptabfallströme | Text |
| kreislaufwirtschaft_massnahmen | Maßnahmen Kreislaufwirtschaft | Text |

### B8: Belegschaft – Allgemeine Merkmale
| Feld | Beschreibung | Einheit | Kritisch |
|------|-------------|---------|----------|
| ma_gesamt_koepfe | Mitarbeiter gesamt (Köpfe) | Anzahl | ✓ |
| ma_gesamt_fte | Mitarbeiter gesamt (FTE) | Anzahl | ✓ |
| ma_vollzeit | Davon Vollzeit | Anzahl | – |
| ma_teilzeit | Davon Teilzeit | Anzahl | – |
| ma_unbefristet | Davon unbefristet | Anzahl | – |
| ma_befristet | Davon befristet | Anzahl | – |
| ma_maennlich | Davon männlich | Anzahl | ✓ |
| ma_weiblich | Davon weiblich | Anzahl | ✓ |
| ma_divers | Davon divers/keine Angabe | Anzahl | – |
| ma_fuehrung_gesamt | Mitarbeiter in Führungspositionen | Anzahl | – |
| ma_fuehrung_weiblich | Davon weiblich | Anzahl | – |
| fluktuation_rate | Fluktuationsrate | % | – |
| fluktuation_eintritte | Anzahl Neueintritte | Anzahl | – |
| fluktuation_austritte | Anzahl Austritte | Anzahl | – |
| stichtag_belegschaft | Stichtag der Angaben | Datum | ✓ |

### B9: Belegschaft – Gesundheit und Sicherheit
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| arbeitsunfaelle_anzahl | Anzahl meldepflichtiger Arbeitsunfälle | Anzahl |
| arbeitsunfaelle_toedlich | Davon tödlich | Anzahl |
| krankenstand_tage_pro_ma | Krankheitsabwesenheit | Tage/MA/Jahr |
| krankenstand_prozent | Krankenstandsquote | % |
| gesundheitsschutz_massnahmen | Maßnahmen Arbeitssicherheit | Text |

### B10: Belegschaft – Vergütung und Schulungen
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| weiterbildung_std_gesamt | Weiterbildungsstunden gesamt | Stunden/Jahr |
| weiterbildung_std_pro_ma | Weiterbildungsstunden pro MA | Stunden/MA/Jahr |
| weiterbildung_std_maennlich | Davon männliche MA | Stunden/MA/Jahr |
| weiterbildung_std_weiblich | Davon weibliche MA | Stunden/MA/Jahr |
| gender_pay_gap | Geschlechtsspezifischer Lohnunterschied | % |
| mindestlohn_einhaltung | Einhaltung gesetzlicher Mindestlohn | Ja/Nein |
| tarifvertrag | Tarifvertrag vorhanden? | Ja/Nein + Name |

### B11: Verurteilungen und Bußgelder wegen Korruption
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| korruption_verurteilungen | Anzahl Verurteilungen | Anzahl |
| korruption_bussgelder_eur | Bußgelder in EUR | EUR |
| antikorruption_schulung_prozent | % MA mit Antikorruptionsschulung | % |

---

## COMPREHENSIVE MODUL

### C1: Strategie und Geschäftsmodell
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| geschaeftsmodell_beschreibung | Kernelemente Geschäftsmodell | Text |
| nachhaltigkeitsstrategie | Nachhaltigkeitsstrategie im Überblick | Text |
| resilienz_kurz | Kurzfristige Perspektive (1-2J) | Text |
| resilienz_mittel | Mittelfristige Perspektive (3-5J) | Text |

### C2: Zukünftige Richtlinien und Initiativen
Gleiche Felder wie B2, aber für geplante (noch nicht umgesetzte) Maßnahmen.

### C3: THG-Reduktionsziele
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| ghg_ziel_reduktion_prozent | Reduktionsziel | % |
| ghg_ziel_basisjahr | Basisjahr | Jahr |
| ghg_ziel_zieljahr | Zieljahr | Jahr |
| klimatransitionsplan | Klimatransitionsplan vorhanden? | Ja/Nein + Text |

### C4: Klimarisiken
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| physische_klimarisiken | Identifizierte physische Risiken | Text |
| transitorische_klimarisiken | Transitorische Risiken (Regulatorik etc.) | Text |
| klimarisiko_massnahmen | Mitigations-/Anpassungsmaßnahmen | Text |

### C5: Erweiterte Belegschaftsmerkmale
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| anteil_leiharbeiter_prozent | Anteil Leiharbeiter | % |
| anteil_freiberufler_prozent | Anteil Freiberufler/Selbständige | % |
| altersstruktur | Altersverteilung (Gruppen) | Text/% |

### C6: Menschenrechte – Richtlinien
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| verhaltenskodex_vorhanden | Verhaltenskodex/Code of Conduct | Ja/Nein |
| kinderarbeit_richtlinie | Richtlinie gegen Kinderarbeit | Ja/Nein |
| zwangsarbeit_richtlinie | Richtlinie gegen Zwangsarbeit | Ja/Nein |
| menschenhandel_richtlinie | Richtlinie gegen Menschenhandel | Ja/Nein |
| diskriminierung_richtlinie | Antidiskriminierungsrichtlinie | Ja/Nein |
| betriebsunfall_vorsorge | Unfallvorsorgeregelung | Ja/Nein |
| beschwerdemoeglichkeit_ma | Beschwerdemechanismus für MA | Text |

### C7: Schwere Menschenrechtsvorfälle
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| menschenrechtsvorfaelle | Bestätigte schwere Vorfälle | Anzahl/Text |

### C8: Einnahmen aus sensiblen Branchen
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| einnahmen_sensible_branchen_eur | Einnahmen aus EU-Benchmark-ausgeschlossenen Sektoren | EUR |
| sensible_branchen_beschreibung | Welche Sektoren | Text |

### C9: Geschlechterverhältnis Leitungsorgan
| Feld | Beschreibung | Einheit |
|------|-------------|---------|
| leitungsorgan_gesamt | Mitglieder Leitungsorgan gesamt | Anzahl |
| leitungsorgan_weiblich | Davon weiblich | Anzahl |
| leitungsorgan_diversitaet_prozent | Diversitätsquote | % |

---

## Wesentliche Themen (aus DWA-Output)

### Pro wesentlichem Thema:
| Feld | Beschreibung |
|------|-------------|
| thema_name | Bezeichnung des Themas |
| kategorie | E / S / G |
| esrs_mapping | ESRS-Referenz (E1, S1, G1, etc.) |
| begruendung | Begründung der Wesentlichkeit |
| dm_score | Gesamtbewertung aus DWA |
| ziele | Array: [{beschreibung, kpi, ist_wert, ziel_wert, ziel_datum}] |
| massnahmen | Array: [Maßnahmentexte] |
| verantwortlich | Zuständige Person/Abteilung |

---

## Stakeholder (aus DWA-Output)

### Pro Stakeholder-Gruppe:
| Feld | Beschreibung |
|------|-------------|
| gruppe | Name der Gruppe |
| klassifikation | betroffen / interessiert |
| interesse_score | 1-10 |
| einfluss_score | 1-10 |
| quadrant | manage_closely / keep_satisfied / keep_informed / monitor |
| beschreibung | 2-3 Sätze zur Relevanz |
