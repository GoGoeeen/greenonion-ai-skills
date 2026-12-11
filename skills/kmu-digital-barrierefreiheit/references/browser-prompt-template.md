# Browser-Prompt Template – KMU.DIGITAL PA1/GPA1

Dieses Template wird für jedes neue Projekt mit den projektspezifischen
Daten befüllt. Platzhalter in [ECKIGEN KLAMMERN] ersetzen.

---

```markdown
# Agentic Browser Prompt – KMU.DIGITAL PA1 Formularbefüllung
## [FIRMENNAME] | GreenOnion FlexCo

---

## WICHTIG: NICHT ABSCHICKEN

Fülle das Formular vollständig aus, aber klicke NICHT auf "Absenden",
"Antrag einreichen" oder einen gleichbedeutenden finalen Bestätigungs-Button.
Stoppe nach der letzten Eingabe und melde, dass das Formular bereit ist.

---

## Ausgangslage

Das KMU.DIGITAL Online-Formular für die Potenzial- und Statusanalyse (GPA1)
ist bereits geöffnet. Befülle es mit den folgenden Daten.

---

## Schritt 1: Firmendaten (soweit noch nicht vorausgefüllt)

- Firmenname: [FIRMENNAME]
- Firmenbuchnummer: [FBN]
- GLN: [GLN]
- Land: AT – Österreich
- PLZ: [PLZ]
- Ort: [ORT]
- Straße: [STRASSE]
- Website: [WEBSITE]

---

## Schritt 2: Ansprechpartner

- Anrede: [ANREDE]
- Titel: [TITEL_VORGESTELLT]
- Titel nachgestellt: [TITEL_NACHGESTELLT]
- Vorname: [VORNAME]
- Nachname: [NACHNAME]
- Geburtsdatum: [GEBURTSDATUM]
- Mobiltelefon: [MOBIL]
- E-Mail: [EMAIL]

---

## Schritt 3: VZÄ

- VZÄ weiblich: [VZÄ_W]
- VZÄ männlich: [VZÄ_M]
- VZÄ divers: [VZÄ_D]
- VZÄ gesamt: [VZÄ_GESAMT]

---

## Schritt 4: Förderschiene und Tool

- Förderschiene: KMU.DIGITAL 4.0 & GREEN
- Tool: GPA1 – Nachhaltige Transformation von Geschäftsmodellen und Prozessen (Häkchen setzen)

---

## Schritt 5: Beraterdaten

- Beraterunternehmen: GreenOnion FlexCo
- Vorname: Martin
- Nachname: Watzka
- E-Mail: martin@greenonion.at
- PLZ Ort: 2340 Mödling
- Straße: Dr. Ludwig Rieger-Straße
- Link: https://www.incite.at/de/expertinnen-mit-zertifikat/watzka-martin.html

---

## Schritt 6: Umsatz

- Höhe Umsatz in EUR: [UMSATZ]

---

## Schritt 7: Weitere Förderungen

- Nein (keine weitere Förderung zum selben Vorhaben)

---

## Schritt 8: Trendkarten

### Priorität 1 – MT9: Barrierefreiheit

Karte suchen: MT9 – Barrierefreiheit (Kategorie: Mitarbeiter und Unternehmenskultur)

Skalenwerte:
- Produktion/Dienstleistung: Ist [IST] → Soll [SOLL]
- Geschäftsmodell: Ist [IST] → Soll [SOLL]
- Prozesse: Ist [IST] → Soll [SOLL]
- Know-how: Ist [IST] → Soll [SOLL]
- Kommunikation: Ist [IST] → Soll [SOLL]

Maßnahmentext:
[VOLLSTÄNDIGER MASSNAHMENTEXT MT9]

---

### Trend 2 – [KARTE_CODE]: [KARTE_TITEL]

[GLEICHE STRUKTUR FÜR ALLE 6 KARTEN]

---

## Schritt 9: Erklärungen

- Datenschutzerklärung: Ja
- Transparenzdatenbank: Kenntnisnahme
- Unrichtige Angaben: Ja
- Kein rein digitales Geschäftsmodell: Ja
- De-Minimis unter 297.000 EUR: Ja
- KMU-Bestätigung: Ja
- Kein Insolvenzverfahren: Ja
- Wahrheitsgemäße Angaben: Ja

---

## STOPP – NICHT ABSCHICKEN

Scrolle nach dem Befüllen durch das gesamte Formular und prüfe:
- Alle 6 Trendkarten ausgewählt und beschrieben?
- Beraterdaten korrekt (GreenOnion FlexCo / Martin Watzka)?
- Umsatz eingetragen?

Dann melde: "Formular vollständig befüllt. Bereit zur manuellen Überprüfung
und Einreichung. Ich habe NICHT auf Absenden geklickt."
```

---

## Hinweise zur Browser-Nutzung

- Der Browser-Agent muss die Trendkarten in der Formular-Liste suchen. Karten können nach Name oder Kategorie gesucht werden.
- Skalenwerte: je nach Formular-Implementierung Slider, Dropdown oder Zahleneingabe. Der Agent soll den richtigen Wert auf dem verfügbaren Eingabeelement setzen.
- Wenn eine Karte nicht gefunden wird: nächst-ähnliche Karte suchen und User fragen.
- Freitextfelder für Maßnahmen haben oft ein Zeichenlimit (ca. 1500 Zeichen). Texte ggf. kürzen; Kernaussage und Green-Bezug müssen erhalten bleiben.
