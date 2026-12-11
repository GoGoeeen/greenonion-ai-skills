---
name: buchhaltung-monatsabgleich
description: "Gleiche die monatliche Raiffeisen-Bankabrechnung und Kreditkartenabrechnung mit Buchhaltungsbelegen ab, suche fehlende Belege in Outlook und lege geprüfte Anhänge im passenden Monatsordner ab. Verwende bei Monatsbuchhaltung, Bank- oder Kreditkartenabgleich, fehlenden Belegen und der Vorbereitung von Unterlagen für die Buchhalterin."
---

# Monatsbuchhaltung

Der Monatsabgleich führt Bank und Kreditkarte nach dem aktuellen Ablauf zusammen. Beim reinen Kreditkartenabgleich ergänzen die Detailregeln die aktuelle Fassung um Excel-Aufbau, Händlerfälle und das JSON-Format. Bei Abweichungen gelten die aktuellen Regeln für Belegpflicht, Zuordnung und Freigabe. Einträge in Airtable nur bei gesondertem Auftrag erstellen.

[Evergreen](references/evergreen.md) · [Kreditkartenabgleich im Detail](references/kreditkartenabgleich.md)

Führe den Abgleich für das in der lokalen Buchhaltungskonfiguration hinterlegte GreenOnion-Geschäftskonto und die im Monatsordner vorhandene Kreditkartenabrechnung durch.

## Monat bestimmen und Quellen sichern

1. Verwende als Buchhaltungswurzel `~\OneDrive - GreenOnion FlexCo\Administration\Buchhaltung`.
2. Ermittle Jahr und Monatsordner aus der Anfrage; lese und speichere nur im entsprechenden Monatsordner, zum Beispiel `2026\June26`.
3. Finde Bankauszug, Kreditkartenabrechnung und Belegordner automatisch. Akzeptiere PDF, CSV und XLSX; verändere die Originalauszüge nie.
4. Arbeite ausschließlich mit dem genannten Raiffeisen-Konto. Wenn ein Auszug eine andere IBAN oder ein anderer Zeitraum ist, stoppe und weise darauf hin.

## Beleginventar und Normalisierung

1. Lies vorhandene PDFs und sonstige Belege aus dem Monatsordner einschließlich `KK_neu` und vorhandener Eingangsrechnungsordner.
2. Extrahiere mindestens Händler, Rechnungs-/Leistungsdatum, Betrag, Währung, Belegnummer und Datei.
3. Erkenne Invoice-/Receipt- und Versionsduplikate. Zähle sie nicht als fehlende Gegenposition, markiere sie aber im Prüfbericht.
4. Gleiche Händlernamen tolerant ab; gleiche Beträge nur innerhalb sinnvoller Wechselkurs- oder Trinkgeldabweichungen ab. Markiere jeden nicht exakten Treffer als `Unsicher` und nicht als erledigt.

## Abgleich

Vergleiche Bank- und Kreditkartenpositionen jeweils separat mit dem Beleginventar.

- Liefere für jede Zahlungsquelle zwei Listen: `Beleg ohne passende Umsatzposition` und `Umsatzposition ohne Beleg`.
- Führe Bank-, Karten- und Umrechnungsentgelte sowie Bargeldabhebungen in einer eigenen Liste `Gebühren und Barbewegungen` und zähle sie nicht als fehlenden Beleg.
- Markiere Bargeldabhebungen als prüfbedürftig, sofern kein separater Verwendungsnachweis vorliegt.
- Erstelle keinen Eigen-/Ersatzbeleg ohne ausdrücklichen Auftrag. Bereite fehlende Originalbelege nur als Arbeitsliste vor.

## Outlook-Belegsuche

Lies die in der lokalen Buchhaltungskonfiguration hinterlegten Outlook-Postfächer. Verwende für delegierte oder geteilte Postfächer die dafür vorgesehene Outlook-Funktion.

1. Suche nur nach noch offenen Handels-, Datums- und Betragskandidaten im relevanten Monat sowie bis zu 14 Tage davor und danach.
2. Prüfe Absender, Betreff, Rechnungstext und Anhänge. Lade nur plausible Rechnungs-, Quittungs- oder Zahlungsbelege herunter.
3. Speichere bestätigte neue Belege in den passenden Monats-Belegordner. Nutze einen eindeutigen, stabilen Dateinamen und überschreibe keine abweichende Datei.
4. Halte pro gespeicherter Datei die E-Mail-Quelle, den Grund der Zuordnung und den Zielpfad im Monatsbericht fest.
5. Verschiebe, lösche oder archiviere keine E-Mails ohne einen zusätzlichen ausdrücklichen Auftrag.

## Ergebnis und Qualitätssicherung

1. Wiederhole den Abgleich nach der Outlook-Suche.
2. Speichere im Monatsordner einen lesbaren Excel-Bericht `Buchhaltungsabgleich_<YYYY-MM>.xlsx` sowie eine maschinenlesbare JSON-Datei mit denselben Zuordnungen. Beide enthalten getrennte Abschnitte für Bankkonto, Kreditkarte, Gebühren/Barbewegungen, unsichere Treffer, Duplikate und Outlook-Funde.
3. Der Bericht für die Buchhalterin enthält: Datum, Händler, Betrag, Währung, Zahlungsquelle, Belegstatus, Belegdatei, Outlook-Quelle, Zuordnungsgrund und nächste Aktion.
4. Gib im Chat eine kurze Zusammenfassung aus: eindeutig zugeordnet, durch Outlook ergänzt, noch ohne Beleg, Belege ohne Umsatzposition sowie Gebühren/Barbewegungen.
5. Nenne jede Datenlücke als Datenlücke, nicht als Nachweis, dass keine Ausgabe oder kein Beleg existiert.

## Sicherheitsregeln

- Keine Buchungen, Zahlungen, E-Mail-Löschungen oder Änderungen an Originalauszügen ausführen.
- Vor dem Speichern jedes Belegs kontrollieren: richtiger Monat, plausibler Händler/Betrag und kein bestehendes Duplikat.
- Bei abweichendem Betrag, Fremdwährung oder mehreren plausiblen Belegen immer `Unsicher` ausweisen und nicht automatisch abschließen.
- Lies bei einer Durchführung `references/abgleich-regeln.md`.
