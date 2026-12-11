---
name: kmu-digital-barrierefreiheit
description: >
  Erstellt vollständige KMU.DIGITAL 4.0 & GREEN Potenzialanalysen (Tool GPA1) für
  Barrierefreiheitsprojekte (BaFG/WCAG). Verwende diesen Skill IMMER wenn: ein Kunde
  seine Website barrierefrei machen will und das über KMU.DIGITAL fördern möchte;
  jemand sagt "KMU.DIGITAL Barrierefreiheit", "BaFG Förderung beantragen",
  "Potenzialanalyse für Barrierefreiheit", "PA1 ausfüllen", "GPA1 Formular"; wenn
  ein Förderantrag (PDF mit Geschäftszahl "P.....") und/oder ein Umsatzwert vorliegt
  und Barrierefreiheit das Hauptthema ist. Der Skill führt durch drei Phasen: (1)
  Dateneingabe aus Förderantrag, (2) Generierung der 6 Trendkarten mit Pflicht-Green-Bezug,
  (3) Erstellung MD-Dokument + Browser-Prompt für automatische Formularbefüllung.
  Trigger auch bei "WCAG Audit fördern", "Barrierefreiheit KMU Digital", "BaFG KMU",
  "digitale Barrierefreiheit Förderung Österreich".
---

# KMU.DIGITAL Barrierefreiheit – Skill

Erstellt die vollständige Potenzialanalyse (PA1/GPA1) für Barrierefreiheitsprojekte
über die Förderschiene KMU.DIGITAL 4.0 & GREEN, inklusive MD-Inhaltsdokument und
Browser-Prompt zur automatischen Formularbefüllung.

---

## Pflichtbedingung: Green-Bezug

Die Förderschiene KMU.DIGITAL 4.0 & GREEN erfordert mindestens einen glaubwürdigen
Nachhaltigkeitsbezug. Ohne diesen ist das Projekt NICHT förderwürdig. Barrierefreiheit
selbst ist ein schwacher Green-Bezug; mindestens einer der 6 Trends muss explizit
ökologische Relevanz haben (z.B. TT5 Kommunikation & Strategie, TT1 Energie-Effizienz,
AT5 Digitale Signatur mit Papiereinsparung). Details: siehe `references/green-mapping.md`.

---

## Phase 1: Dateneingabe

Benötigte Inputs (aus Förderantrag-PDF oder manuell):

| Feld | Quelle |
|------|--------|
| Firmenname | Antrag Seite 1 |
| Firmenbuchnummer | Antrag Seite 1 |
| GLN | Antrag Seite 1 |
| Adresse (PLZ, Ort, Straße) | Antrag Seite 1 |
| Website | Antrag Seite 1 |
| Geschäftszahl (P.....) | Antrag Seite 1 oder Begleit-E-Mail |
| Ansprechpartner (Vor/Nachname, Titel, Geburtsdatum) | Antrag Seite 2 |
| E-Mail, Mobil | Antrag Seite 2 |
| VZÄ (w/m/d/gesamt) | Antrag Seite 2 |
| Umsatz letztes Wirtschaftsjahr (EUR) | Antrag Seite 3 oder manuell |
| Hauptbranche | Antrag Seite 1 |

Wenn ein Förderantrag-PDF hochgeladen wird: alle Felder automatisch extrahieren.
Fehlende Felder (v.a. Umsatz, Geschäftszahl) beim User erfragen.

**Beraterdaten (immer gleich, nicht ändern):**
- Beraterunternehmen: GreenOnion FlexCo
- Vorname: Martin / Nachname: Watzka
- E-Mail: martin@greenonion.at
- PLZ Ort: 2340 Mödling
- Straße: Dr. Ludwig Rieger-Straße
- Link: https://www.incite.at/de/expertinnen-mit-zertifikat/watzka-martin.html

---

## Phase 2: Trendkarten-Auswahl und Textgenerierung

Wähle immer genau **6 Trendkarten**. Die Zusammensetzung ist projektspezifisch,
aber folgt einer bewährten Struktur für Barrierefreiheitsprojekte:

### Pflicht-Slot 1 (immer): MT9 – Barrierefreiheit
Steht an erster Stelle. Das ist der Kernanlass des Projekts.
Trendkarten-Referenz: siehe `references/trendkarten.md` → Abschnitt MT9.

### Empfohlene Slots 2–6 (projektabhängig anpassen):

| Slot | Empfehlung | Begründung |
|------|-----------|------------|
| 2 | KT4 – Website | Website ist bei Barrierefreiheitsprojekten immer betroffen |
| 3 | KT2 – CRM | Digitale Kundenprozesse, passt zu Endkundenfokus |
| 4 | AT5 – Digitale Signatur | Starker Green-Bezug (Papier/Post entfällt), guter Prozessgewinn |
| 5 | AT17 – KI | Kapazitätsgewinn für kleine Teams, breiter Anwendungsfall |
| 6 | TT5 – Kommunikation & Strategie | Explizit Twin-Transition-Karte, stärkt Green-Förderfähigkeit |

**Anpassungsregeln:**
- Produzierendes Gewerbe/Industrie: TT1 (Energie-Effizienz) oder TT2 (Kreislaufwirtschaft) statt KT2
- Handel/E-Commerce: KT5 (Webshop) statt KT2
- Dienstleister mit vielen Außenterminen: TT3 (Mobilität) statt AT17
- Wenn bereits CRM vorhanden: AT4 (Dokumentenmanagement) statt KT2

Der gesamte Trendkarten-Katalog mit Kurzbeschreibungen ist in `references/trendkarten.md`.

### Skalenwerte (Ist/Soll je 5 Dimensionen)

Für jede Karte: Produktion/Dienstleistung, Geschäftsmodell, Prozesse, Know-how, Kommunikation.
Skala 1–5. Faustregel für Kleinstunternehmen ohne Digitalisierung:
- Ist-Werte: 1–2 (Ausgangsniveau oft niedrig)
- Soll-Werte: 3–4 (realistisch erreichbar in Projektlaufzeit)
- Soll 5 nur wenn das Thema das Kerngeschäft transformiert

Werte, Maßnahmen und Belege nach dem [anonymen Referenzschema](references/referenzprojekt.md) aus den freigegebenen Projektdaten übernehmen.

### Maßnahmentexte

Für jede Trendkarte: 4–6 Sätze, strukturiert als:
1. Ausgangslage des spezifischen Unternehmens
2. Konkreter Handlungsbedarf / Chance
3. 3–4 Bullet-artige Maßnahmen (als Fließtext formuliert)
4. Grüner Mehrwert (Pflicht für mindestens eine Karte, empfohlen für alle)

Kein Nachhaltigkeitsjargon. Keine generischen Phrasen. Zahlen und EUR-Bezüge wo möglich.

---

## Phase 3: Output-Erstellung

### 3a: MD-Inhaltsdokument

Dateiname: `PA1_[Firmenname-kurz]_KMUDigital.md`

Enthält:
- Unternehmenskontext (3–5 Sätze)
- Alle 6 Trendkarten mit vollständigen Texten und Skalenwerten
- Priorisierte Maßnahmenempfehlung (Sofort / Kurzfristig / Mittelfristig)
- Förderrelevante Angaben (Tabelle mit allen Feldern aus Phase 1)

### 3b: Browser-Prompt

Dateiname: `PA1_[Firmenname-kurz]_BrowserPrompt.md`

Struktur: Schritt-für-Schritt-Anweisung für den agentic Browser.
Pflichtzeile am Anfang: **WICHTIG: NICHT ABSCHICKEN**
Pflichtzeile am Ende: Stopp-Anweisung mit Bestätigung.

Für jede Trendkarte:
- Kartenname und Kategorie (damit der Browser die richtige findet)
- Alle 5 Ist/Soll-Werte
- Vollständiger Maßnahmentext zum Einkopieren

Format-Vorlage für den Browser-Prompt: siehe `references/browser-prompt-template.md`.

---

## Qualitäts-Check vor Output

Vor Ausgabe beider Dateien prüfen:

- [ ] Genau 6 Trendkarten ausgewählt
- [ ] MT9 – Barrierefreiheit ist Slot 1
- [ ] Mindestens eine Karte hat expliziten Green-Bezug (AT5, TT5, TT1, TT2, TT3 oder TT6)
- [ ] Alle Maßnahmentexte sind unternehmensspezifisch (keine generischen Floskeln)
- [ ] Beraterdaten sind unverändert (GreenOnion FlexCo / Martin Watzka)
- [ ] Browser-Prompt enthält STOPP-Anweisung
- [ ] Kein "Absenden"-Klick im Browser-Prompt
- [ ] Umsatz und Geschäftszahl vorhanden (sonst User fragen)
