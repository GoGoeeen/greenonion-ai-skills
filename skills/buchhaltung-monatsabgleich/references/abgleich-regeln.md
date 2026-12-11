# Abgleich-Regeln

## Zielstruktur

`~\OneDrive - GreenOnion FlexCo\Administration\Buchhaltung\<Jahr>\<Monat>` ist die einzige Lese- und Ablagewurzel für einen Monatslauf. Nutze vorhandene Unterordner wie `KK_neu` und Eingangsrechnungsordner; lege keine Laufzeitumgebungen, Symlinks oder `node_modules` im OneDrive an.

## Statuswerte

| Status | Bedeutung |
|---|---|
| Eindeutig | Händler, Datum und Betrag bzw. nachvollziehbarer Wechselkurs stimmen. |
| Unsicher | Mindestens eine wesentliche Abweichung oder mehrere plausible Treffer. |
| Fehlender Beleg | Umsatz ohne gefundenen Beleg nach lokaler und Outlook-Suche. |
| Ohne Umsatzposition | Beleg ohne passende Bank- oder Kartenposition. |
| Gebühr/Barbewegung | Karten-, Bank- oder Umrechnungsentgelt bzw. Bargeldabhebung; nicht in die Fehlbelegliste übernehmen. |
| Duplikat | Zweiter Nachweis derselben Leistung; nicht als offener Beleg führen. |

## Outlook-Suche

Suche nacheinander nach Händler, Betrag, Währung, Beleg-/Bestellnummer und Zeitraum. Dokumentiere die konkrete E-Mail-Quelle im Ergebnis. Lade Anhänge nur ab, wenn die Zuordnung eindeutig ist; bei unsicheren Treffern nur im Bericht vermerken.

## Berichtsreihenfolge

1. Kurzüberblick mit Stückzahlen.
2. Fehlende Belege, priorisiert nach Betrag.
3. Belege ohne Umsatzposition.
4. Unsichere Zuordnungen.
5. Gebühren und Barbewegungen.
6. Duplikate.
7. Aus Outlook gespeicherte Belege.
