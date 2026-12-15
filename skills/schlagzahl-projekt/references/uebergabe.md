# Onboarding und technische Abnahme

## Eine Lieferung beurteilen

Behandle Beauftragung, fachliche Vollständigkeit, technischen Befund und tatsächliche Übergabe als getrennte Tatsachen. Frage zuerst, für welche Entscheidung, Variante und Periode die Lieferung geprüft werden soll. Bei einem Produktauftrag ohne konkreten Kunden genügen synthetische Eingaben.

| Prüfung | Zuständigkeit und Beleg |
|---|---|
| Auftrag und Start | Vertrieb belegt die Entscheidung, Variante und den Umfang. Delivery prüft Auftrag, AVV, vereinbarte Datenverwendung, Ansprechpartner und Berechtigungen. Die Startzusagen zur Betrachtung von Abläufen statt Einzelpersonen und zum Verzicht auf Stellenabbau aus dem Projekt berücksichtigen. |
| Daten und Zeitraum | Für 1a und 1b laut Angebotsstand 11.12.2026 Rechnungspositionen 24 Monate, Angebote 12 Monate, Eckwerte und Interview. Stichtag, tatsächlichen Beobachtungsbeginn je Liste, Kontrollzeiträume und Lücken festhalten. Kein einheitlicher Nenner für unterschiedlich lange Reihen. |
| Vollständigkeit | Delivery prüft Abdeckung, Kontrollzahlen, Schätzquellen und Stichprobe. Abweichungen vor einer belastbaren Aussage mit dem Betrieb klären. |
| Technische Eignung | Produktentwicklung prüft Eingabe, Schema, Prüfregeln und Kennzahlen für genau diesen Vorgang. Bei 1b zusätzlich Messumfang und Gütenachweis. |
| Übergabe | Delivery bestätigt den fachlichen Stand und übergibt mit gültigem technischen Nachweis, Beleglinks, nutzbaren Aussagen, offenen Grenzen und nächster Zuständigkeit. |

Für jede Zeile „erfüllt“, „fehlt“, „ungeprüft“ oder „widersprüchlich“ mit Beleg ausgeben. Bei ungeklärter Pflichtvoraussetzung **Beauftragt · Onboarding blockiert · Analyse nicht starten** ausgeben, sofern der Auftrag belegt ist. Bei fehlendem Auftrag schon vor dem Onboarding stoppen. Technische Diagnose darf im freigegebenen Umfang weitergehen. Ein fehlendes Wahlfeld deaktiviert nur die abhängige Aussage. Wenn diese Aussage die Kernfrage ist, den eingeschränkten Umfang klären.

## Technische Prüfung in modell_MAMA

- `standard/GO_Datenstandard_Vorlage_v0_3.xlsx` und `docs/Datenstandard.md` gegen den tatsächlichen Code und die bestellte Variante prüfen. Der ältere lokale Stand nennt teils andere Perioden. Im Zweifel die aktuelle Produktfestlegung und die technische Abweichung getrennt melden.
- Rechnungen je Position mit `rechnung_nr`, `art`, `kunde_nr`, `rechnungsdatum`, `faellig_am`, `bezahlt_am` (leer bei offenen Posten), `artikel_nr`, `menge`, `betrag_netto`. Angebote je Angebot mit `angebot_nr`, `kunde_nr`, `datum_angebot`, `wert_eur`, `status`. Datum der Anfrage, Entscheidung und Lieferung sowie Angebotsbezug bestimmen, welche Zeiten verlässlich zählbar sind. Kontrolliere Dubletten, Chronologie, Gutschriften, netto EUR, Nummernkreise und Summen je vergleichbarem Geschäftsjahr. Keine fehlenden Werte erfinden. Kunden und Artikel als Nummern, Zuordnung beim Betrieb.
- `Angaben` und `Prozess` gegen Interview und Unterlagen prüfen. Für Kapazitätsaussagen Teamzuordnung und verfügbare Zeit belegen. `Teams` und `Aktivitaeten` ergänzen 0.3. Ohne belastbare Eingaben Kennzahl weglassen. Grenzwerte aus der verwendeten Konfiguration prüfen, Entwurfsannahmen offen kennzeichnen.
- Für 1b zusätzlich zwölf Monate E-Mail-Messung mit B1 im vereinbarten Mandanten. Paket 2 mit Kopfdaten, Paket 3 mit flüchtiger Textverarbeitung nur auf Wunsch und im freigegebenen Rahmen. Zugriffe, betroffene Postfächer, Zustimmungen, Messqualität und Kanalabdeckung vor Nutzung belegen. Ein Modellvertrag oder lokaler Test ist kein Live-Nachweis.
- Prüfbeleg an Vorgangs-ID, Umfang, Lieferreferenz, Dateiversion und möglichst SHA-256 der Originalbytes, Prüfregelversion, verwendeten Code-Stand, Zeitpunkt und Ergebnis binden. Bei neuer Lieferung erneut prüfen. Eine Vorschau oder ein gleicher Dateiname bestätigt keine Originalbytes. Fehlende Versionsprüfung als offen ausweisen.

## Diagnose mit synthetischen Daten

Aus dem Repo-Root mit vorhandener Python-Umgebung ausführen. Für lokale Testdateien einen Arbeitsordner außerhalb synchronisierter Ablagen verwenden. Keine Originalvorlage überschreiben.

1. Gegenprobe mit `python -B src/pruefe_standard.py standard/Beispielbetrieb_synthetisch_v0_3.xlsx`. Für die mitgelieferte Referenz gelten die im Generator hinterlegten Daten. Im bekannten Stand keine Prüfbeanstandung. Dies belegt nicht automatisch die geforderten Lieferzeiträume eines neuen Falls.
2. Für den separaten Altformat-Test `GO_Datenstandard_Stufe1_v0_1.xlsx` aus dem Produktordner nur als temporäre Kopie verwenden. Angebot A-Test für K-0, 100 EUR netto, 01.01.2026, Auftrag. Rechnung R-Test desselben Betriebs, Art Rechnung, 100 EUR netto, 05.01.2026, fällig 20.01., bezahlt 15.01. Keine Positionsdaten hinzufügen.
3. `python -B src/pruefe_standard.py "<Pfad zur Testkopie>" 2026-11-30 2024-12-01`. Erwartete Beanstandungen im geprüften Stand sind fehlende Pflichtspalten `artikel_nr` und `menge`. Befunde lesen, nicht allein den Rückgabecode. Dieser isolierte Spaltentest prüft weder Perioden noch Analysefähigkeit. Bei geändertem Validator Unterschiede untersuchen. Nicht automatisch auf Rechnungskopfdaten umstellen.
4. Bei einer beauftragten Änderung zuerst gezielte Prüfungen in `tests/test_pruefe_standard.py` und `tests/test_go_ist_bericht.py`, dann die laut aktuellem README einschlägigen vollständigen Prüfungen. Datenstandard und Vertriebssystem getrennt abnehmen.

## Wiederverwendbare Abnahmefälle

- **Eindeutiger Vorgang.** Ein Betrieb, zwei Kontakte, zwei Vorgänge. Eine Notiz für P1. Extrakt, Aufgabe und Phase einzeln genehmigt. Prüfe genau einen Akteneintrag, eine referenzierende Aufgabe, die belegte Phase und identische Auskünfte verschiedener Rollen im frischen Chat. Erst nach Auftrag, vollständigem Onboarding und gültigem Prüfnachweis übergeben. P2 unverändert.
- **Unklare Zuordnung.** Zwei Vorgänge, unklarer Sprecher, Angebotsidee und frühere Extraktfreigabe. Quellen, Stand und konkrete Rückfrage zeigen. Keine Änderung, auch nach geklärter Zuordnung keine Aufgabe ohne eigene aktuelle Freigabe. Teste zusätzlich wiederholte Ausführung, veraltete Revision, ausgefallene Quelle, geänderte Datei und Antwortverlust nach einem Schreibschritt.

Im lokalen MAMA-README sind die Leseabnahme und isolierte Schreibabnahme „Werk Nord“ vom 14.12.2026 dokumentiert. Die Prüfung zur ersten Lieferung galt nicht für die zweite. Der direkte historische Originalabruf durch Willi blieb offen, ein Teilausfall wurde simuliert. Die isolierte Abnahme ohne n8n und Versand ist keine Produktionsfreigabe. Keine Testziele aus der Dokumentation ohne neuen Auftrag beschreiben.
