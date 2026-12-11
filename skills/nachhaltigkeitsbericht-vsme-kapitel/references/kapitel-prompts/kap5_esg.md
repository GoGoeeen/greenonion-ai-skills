# Kapitel-Prompts: Kapitel 5 — ESG-Ziele und Maßnahmen

Dieses Kapitel ist das größte (~28.000 Zeichen im Referenzbericht).
Es wird in 3 separate Sessions aufgeteilt: 5a (Umwelt), 5b (Soziales), 5c (Governance).

---

## MASTER-PROMPT — gilt für 5a, 5b UND 5c

Für **jedes wesentliche Thema** innerhalb der Kategorie wird folgende
Struktur exakt eingehalten:

```
### [Thema-Name]

[Relevanz-Absatz: Warum ist dieses Thema für [FIRMA] wesentlich?]
→ Quelle: thema.begruendung — wörtlich nah, leicht redigiert

**Ist-Zustand**
[Aktueller Stand mit Kennzahlen — NUR aus JSON]
→ Fehlende Kennzahl: [DATENPUNKT FEHLT: feldname]

**Unsere Ziele**
| Ziel | KPI | Ist-Wert | Ziel-Wert | Bis |
|------|-----|----------|-----------|-----|
[Für jedes ziele[]-Element des Themas]

**Unsere Maßnahmen**
[massnahmen[] als nummerierte Liste]

**Verantwortlichkeit**
[verantwortlich — falls vorhanden]
```

Nach allen Themen der Kategorie:
- **Zusammenfassungstabelle** aller Ziele + Maßnahmen
- **Risiken und Chancen** Abschnitt

---

## KAPITEL 5a: UMWELT

### Daten aus JSON laden
```
wesentliche_themen[kategorie == "E"]  ← alle E-Themen
b3_energie_emissionen.*               ← Energie/THG-Kennzahlen
b6_wasser.*                           ← Wasserkennzahlen
b7_abfall.*                           ← Abfallkennzahlen
```

### Daten-Check vor Generierung
```
Prüfe für jedes E-Thema:
1. Hat es mind. 1 Ziel mit KPI? → sonst Warnung
2. Hat es mind. 1 Maßnahme? → sonst Warnung
3. Welche Kennzahlen sind null? → werden als Platzhalter markiert

Ausgabe:
"E-Themen gefunden: [Anzahl]
 Kennzahlen verfügbar: B3=[X Felder von Y], B6=[X/Y], B7=[X/Y]
 Platzhalter zu erwarten: [Anzahl]"
```

### Prompt 5a — Einleitung Umwelt
```
Schreibe den einleitenden Absatz für das Kapitel "Umwelt" des
Nachhaltigkeitsberichts [BERICHTSJAHR] der [FIRMA].

Verfügbare Umwelt-Themen: [Liste thema_name aller E-Themen]
Gesamtemissionen (wenn verfügbar): [ghg_gesamt_tco2e] t CO₂e
Energieverbrauch (wenn verfügbar): [energie_gesamt_kwh] kWh

Der Einleitungsabsatz (~3-4 Sätze):
- Nennt welche Umweltthemen als wesentlich identifiziert wurden
- Gibt den Gesamtrahmen (was bedeutet Umweltverantwortung für FIRMA)
- Falls Gesamtemissionen/Energie verfügbar: nennt sie als Ausgangspunkt
- Falls nicht verfügbar: allgemein ohne Zahlen
```

### Prompt 5a — Je E-Thema (Master-Prompt anwenden)
```
Schreibe den Abschnitt für das Umweltthema "[thema_name]" für [FIRMA].

Wende exakt die Master-Prompt-Struktur an:
1. Relevanz-Absatz aus: [thema.begruendung]
2. Ist-Zustand mit Kennzahlen aus B3/B6/B7 (je nach Thema):
   - Energiethemen: b3_energie_emissionen.*
   - Wasserthemen: b6_wasser.*
   - Abfallthemen: b7_abfall.*
3. Ziele-Tabelle aus: [thema.ziele[]]
4. Maßnahmen aus: [thema.massnahmen[]]
5. Verantwortlich: [thema.verantwortlich]

WICHTIG: Fehlende Kennzahlen = [DATENPUNKT FEHLT: feldname] — nie schätzen.
```

### Prompt 5a — Zusammenfassungstabelle Umwelt
```
Erstelle die Zusammenfassungstabelle aller Umweltziele für [FIRMA].

| Thema | Ziel | KPI | Ist-Wert | Ziel-Wert | Maßnahme (kurz) | Bis |
|-------|------|-----|----------|-----------|-----------------|-----|
[Für alle E-Themen alle Ziele eintragen]

Fehlende Werte als "n.v." — nie leer lassen.
```

### Prompt 5a — Risiken und Chancen Umwelt
```
Schreibe den Abschnitt "Risiken und Chancen" für den Umwelt-Bereich der [FIRMA].

Verwende NUR folgende Quellen:
- Explizit genannte Risiken/Chancen aus wesentliche_themen[E][].begruendung
- IRO-Analyse aus qualitative_texte (falls vorhanden)
- Keine selbst erfundenen Risiken

Format: 2-spaltige Aufzählung oder kurzer Fließtext
  Risiken: [aus JSON extrahiert]
  Chancen: [aus JSON extrahiert]

Falls keine Risiken/Chancen explizit im JSON: Schreibe nur 2 Sätze allgemein
("Die [FIRMA] beobachtet die regulatorischen Entwicklungen...") — kein ausführlicher
Abschnitt ohne Datenbasis.
```

---

## KAPITEL 5b: SOZIALES

### Daten aus JSON laden
```
wesentliche_themen[kategorie == "S"]  ← alle S-Themen
b8_belegschaft_allgemein.*            ← HR-Kennzahlen
b9_gesundheit_sicherheit.*            ← Arbeitsschutz
b10_verguetung_schulungen.*           ← Weiterbildung, Gender Pay Gap
```

### Daten-Check vor Generierung
```
Prüfe:
1. Anzahl S-Themen: [X]
2. HR-Daten: b8=[X/Y Felder], b9=[X/Y], b10=[X/Y]
3. Kritische HR-Felder null?:
   - ma_gesamt_koepfe, ma_maennlich, ma_weiblich → Basisinfos
   - fluktuation_rate_prozent → wichtige Kennzahl
   - weiterbildung_std_pro_ma → häufig wesentlich
```

### Prompt 5b — Einleitung Soziales
```
Schreibe den einleitenden Absatz für das Kapitel "Soziales" der [FIRMA].

Verfügbare Sozial-Themen: [Liste thema_name aller S-Themen]
Mitarbeiter gesamt: [ma_gesamt_koepfe] (Stichtag: [stichtag])
Davon weiblich: [ma_weiblich] | männlich: [ma_maennlich]

Einleitungsabsatz (~3-4 Sätze):
- Welche Sozialthemen sind wesentlich für FIRMA
- Kurzcharakterisierung der Belegschaft (Zahlen wenn verfügbar)
- Relevanz sozialer Verantwortung für das Geschäftsmodell
```

### Prompt 5b — Je S-Thema (Master-Prompt anwenden)
```
Schreibe den Abschnitt für das Sozialthema "[thema_name]" für [FIRMA].

Wende exakt die Master-Prompt-Struktur an:
1. Relevanz-Absatz aus: [thema.begruendung]
2. Ist-Zustand mit Kennzahlen:
   - Mitarbeiter-Themen: b8_belegschaft_allgemein.*
   - Sicherheitsthemen: b9_gesundheit_sicherheit.*
   - Weiterbildungsthemen: b10_verguetung_schulungen.*
3. Ziele-Tabelle, Maßnahmen, Verantwortlichkeit (wie Umwelt)

WICHTIG: Keine erfundenen Sozialindikatoren.
Gender Pay Gap, Fluktuation etc. nur nennen wenn im JSON vorhanden.
```

### Prompt 5b — Zusammenfassungstabelle + Risiken/Chancen Soziales
```
[Analog zu 5a — ersetze E-Themen durch S-Themen, B3/B6/B7 durch B8/B9/B10]
```

---

## KAPITEL 5c: GOVERNANCE

### Daten aus JSON laden
```
wesentliche_themen[kategorie == "G"]  ← alle G-Themen
governance.*                          ← alle Governance-Felder
b11_korruption.*                      ← Korruptions-Kennzahlen
qualitative_texte.offene_vsme_themen  ← VSME-Lücken (eigener Abschnitt)
```

### Prompt 5c — Je G-Thema (Master-Prompt anwenden)
```
[Analog zu 5a/5b — verwende governance.* statt b3/b8]
```

### Prompt 5c — Offene VSME-Themen (besonderer Abschnitt)
```
Schreibe den Abschnitt "Offene Themen zur vollständigen Erfüllung des
VSME-Nachhaltigkeitsstandards (Basic Module)" für [FIRMA].

Verwende: qualitative_texte.offene_vsme_themen

Falls im JSON eine Liste offener VSME-Punkte enthalten ist:
Stelle sie als Tabelle dar:
| VSME-Modul | Status | Offene Punkte | Erforderliche Maßnahmen |

Falls keine offenen Themen dokumentiert: Schreibe kurz dass alle
wesentlichen VSME-Basic-Anforderungen adressiert sind oder in
Bearbeitung sind.

Ton: Transparent und sachlich — offene Punkte sind kein Versagen,
sondern ehrliche Bestandsaufnahme.
```

### Prompt 5c — Sorgfaltspflicht und Verantwortungsbereiche
```
Schreibe 1 kurzen Absatz (~100 Wörter) zu "Sorgfaltspflicht und
Verantwortungsbereiche" für [FIRMA].

Basis:
- Verhaltenskodex vorhanden: [governance.verhaltenskodex_vorhanden]
- Beschwerdemöglichkeit: [governance.c6_beschwerdemoeglichkeit]
- Menschenrechtsrichtlinien: [governance.c6_*_richtlinie]

Falls alles null: Nur 1-2 Sätze allgemein zu Due-Diligence-Verpflichtungen
ohne spezifische Behauptungen.
```

### Prompt 5c — Prozesse und Systeme zur Nachhaltigkeitsüberwachung
```
Schreibe den Abschnitt "Prozesse und Systeme zur Nachhaltigkeitsüberwachung".

Basis:
- Monitoring-Systeme: [governance.compliance_systeme]
- ESG-Dokumentation: [governance.dsgvo_compliant, governance.compliance_systeme]
- Geplante Maßnahmen aus G-Themen: [wesentliche_themen[G].massnahmen]

Falls wenig Daten: Kurzer Abschnitt (~100 Wörter) der die geplante Einführung
von Monitoring-Systemen beschreibt (aus den G-Maßnahmen).
```
