# Vorgänge mit Willi

## Aus Quellen lesen

Martin nutzt den privaten Chat mit Willi. Die erste Antwort soll ohne Klick verständlich sein. Notion kann nach Schlagzahl filtern, sobald Produkt und Phase eindeutig zuordenbar sind. Für die vollständige Auskunft aktuelle Quellen zusammenführen. Gleiche Quellenstände müssen bei jedem Assistenten und in jeder internen Ansicht dieselben Werte ergeben.

| Wert | Führende Quelle und Grenze |
|---|---|
| Betrieb, Name, Aktenpfad | Airtable AI-OS, `Entity_Memory.Entity_ID`, `Entity_Name`, `Evergreen_Path`. `Memory_Changes` unterstützt den Nachweis, kein zweiter Projektstatus. |
| Vorgang, Produkt, Phase, Pause, Absage | Notion-Projektseite mit Seiten-ID und `Entity_ID`. „Leads, Kunden, Partner“ als Kandidat prüfen. „Alle Projekte (Archiv)“ nicht als aktive Pipeline verwenden. `Projekt` und `Status` waren für Schlagzahl unvollständig. „In Bearbeitung“ belegt keine konkrete Phase. |
| Kontakt und Rolle je Vorgang, Entscheidungsfrage, Vereinbarung | Bestätigter datierter Eintrag in `Systemdokumente/EVERGREEN.md` samt Belegreferenz. Originale wie Auftrag und Angebot bleiben in der Akte. Lokal und SharePoint sind Zugriffe auf dieselbe Datei. Abweichende Versionen klären. |
| Aufgabe, fachliche Zuständigkeit, Frist, Ausführungsstatus | Airtable AI-OS `Tasks`, Record-ID, `Entity_ID`, `Task Name`, `faellig_am`, `Status`, `Last Modified Time`. `Assigned Agent` bearbeitet, `bearbeitet_von` reserviert. Beides kann vom Verpflichteten abweichen. `Commitment_Status_KI` ist ein Hinweis. `Commitment_Status_Manuell` schützt vor automatischer Änderung. |
| Aktionsfreigabe | Zugehöriger Airtable-Review mit konkreter Aktion, Fassung, Reichweite und Beleg für Martins Entscheidung. `Review_Task_ID` ist nur eine Referenz. `Approved` allein genügt nicht. |
| Analysebereitschaft | MAMA-Prüfergebnis für den konkreten Vorgang, Umfang und Lieferstand gemäß [Übergabe](uebergabe.md). |

Verifiziere die tatsächlichen Verknüpfungen. Beim Abgleich fehlten durchgängig belegte Projekt- und Kontaktreferenzen sowie ein strukturiertes Feld für den fachlich Verpflichteten in Tasks. Kontakte in Notion als Text sind keine IDs. Bestehende stabile Kontakt-ID, Entity-ID und Notion-Seiten-ID getrennt auflösen. Ein Betrieb kann mehrere Vorgänge mit jeweils mehreren Personen haben. Verknüpfe jeden betroffenen Schritt und Beleg eindeutig mit einem Vorgang. Eine Domain, der Name, der jüngste Fall oder die Entity allein reichen dafür nicht.

Bei einem Kundenbriefing nach globaler Regel direkt Entity_Memory und relevanten Verlauf in Airtable lesen, danach das referenzierte lokale Evergreen. Für die Vorgangsauskunft zusätzlich die zuständigen Quellen prüfen. Bei fehlender Verbindung oder strittigem Status beide Stände mit Quelle und Datum zeigen, eine konkrete Klärungsfrage stellen und am betroffenen Vorgang nichts ändern. Andere eindeutige Vorgänge weiter anzeigen. Keine eigene fachliche Datenhaltung, keine Spiegelpflege von Notions `Next steps`, `Nächste Aktion bis` oder Gesprächskommentaren.

## Auswahl je Anfrage

Bei einem tatsächlichen Abruf Uhrzeit und Datum in Europe/Vienna, Umfang, fehlende Quellen und bei Konflikten den letzten belegten Stand nennen. Bei einer Simulation den fiktiven Stichtag kennzeichnen und keinen Abruf behaupten. Alle relevanten Ergebnisseiten lesen. Bei unvollständiger Abfrage ausdrücklich „Aufgabenstand unbekannt“ oder die betroffene Lücke anzeigen.

- **Heute** zuerst überfällige und heute fällige bestätigte Schritte, dann offene Freigaben, Blockaden und Fälle ohne nächsten Schritt. Wartepositionen bei Kunden mitführen. Eine Zeile je Vorgang mit Betrieb, Phase, letzter bestätigter Vereinbarung samt Datum, wer was bis wann tut und geprüften Links. Früheste offene bestätigte Frist wählen, bei Gleichstand nach Aufgaben-ID sortieren. Weitere Aufgaben zählen, undatierte getrennt kennzeichnen. Ohne bestätigte Aufgabe „kein nächster Schritt bestätigt“. Pausen nur zur fälligen Wiedervorlage, Absagen mit offenen Aufgaben als Klärfall.
- **Alle** Gesamtzahl und Zahl je Phase, angewandte Filter, pausierte und abgesagte Fälle gesondert. Bei mehreren Treffern zum Betrieb eine Auswahl mit Kontakt, Vorgang, Phase und Vereinbarung anbieten.
- **Gespräch vorbereiten** Entscheidungsfrage, Ansprechpartner und Rolle, Phase, letzte Vereinbarung, alle offenen Schritte, Zuständigkeit, Termin, fehlende Freigaben, letzte drei bestätigte Ereignisse mit Datum und Beleg, passende Frage und Unterlage aus [Vertrieb](vertrieb.md).
- **Freigaben** Extrakt, einzelne Aufgaben und Phase mit genauer Fassung, Wirkung und Quelle getrennt vorlegen. **Analyse** Erfüllt, fehlt, ungeprüft oder widersprüchlich je Voraussetzung, jeweils mit Beleg und Zuständigkeit.

Nur verifizierte Ziele verlinken, lokal bei Bedarf den geprüften Pfad angeben. Keine öffentlichen Links erzeugen. Ein anklickbarer Verweis belegt keine Leseberechtigung.

## Einmal erfassen und sicher weiterarbeiten

1. Notiz einmal entgegennehmen. Bei einem autorisierten Transkript Sprecher, wörtliche Aussage, Zahlen, Quellversion und Zuordnung prüfen. Idee, Absicht, Vereinbarung und Auftrag unterscheiden.
2. Faktenextrakt mit Ziel und Revision, jede Aufgabe mit Verantwortlichem und Datum sowie jeden Phasenwechsel separat vorlegen. Eine Antwort kann mehrere eindeutig bezeichnete Fassungen freigeben. Änderungen erneut vorlegen. Eine Extraktfreigabe erlaubt nur die bezeichnete Ablage. Ohne Martins ausdrückliche Aufgabenfreigabe keine operative Transkriptaufgabe in Airtable, auch nicht im Backlog. Kein Versand, keine Statusänderung aus einer Idee.
3. Vor einer genehmigten Änderung Quelle, Berechtigung und Ziel erneut lesen. Stabile Referenz je Vorgang, Quellereignis, Aktion und Revision prüfen. Bei bestehendem Ergebnis nachlesen, bei neuer Revision auch auf bereits vorhandene Vorgänger prüfen. Nur die genehmigte Differenz an der führenden Quelle schreiben. Aufgabe mit Beleg verknüpfen, Gesprächsnotiz nicht kopieren.
4. Ergebnis am Ziel nachlesen. Pro Aktion Zielreferenz und „bestätigt“, „fehlgeschlagen“, „unbestätigt“ oder „nicht ausgeführt“ melden. Nach Antwortverlust zuerst nachlesen. Bei Unklarheit abhängige Schritte anhalten, keine blinde Wiederholung. Erfolgreiche Schritte erhalten. Pausen oder Absagen mit Grund, Datum und bisheriger Phase belegen. Weder automatisch wieder starten noch Aufgaben schließen.

## Nur bei Integrationsaufträgen

In `greenonion-product-cockpit` die tatsächlichen Verträge in `app/ai-desk-task.ts`, `app/project-cockpit.tsx`, `worker/index.ts` und `worker/ai-desk-router.ts` prüfen. Die Lesewege `/api/ai-desk/entities`, `/api/ai-desk/follow-ups`, `/api/ai-desk/tasks/{taskId}` und `/api/projects/{projectId}/checklist-summary` haben unterschiedliche Reichweiten. Eine Cockpit-Projekt-ID nicht ungeprüft mit der Notion-Seiten-ID gleichsetzen. `dueAt` und `reason` aus einer Queue sind kein vollständiger Aufgabenbestand. `confirm-transcript` ist keine Freigabe zur Aufgabenanlage.

n8n orchestriert. Aktive Version und Nebenpfade vor Nutzung prüfen. In „Transcript Intake“ war der frühere automatische Action-Item-Zweig gesperrt, andere Review- und Archivzweige bestanden weiter. „AI Desk: Commitment Kontext (lesend)“ las Backlog je Entity und Fristen aus Freitext. Beides ist kein Nachweis einer vollständigen, sicheren Freigabekette. Beim Lesen keinen Workflow starten. Das vorhandene Cockpit erst erweitern, wenn trotz Chat und Filter ein konkreter wiederkehrender Handgriff belegt ist. Keine öffentliche Ansicht.
