# Airtable Tasks: Bearbeitungsreservierung

Stand: Spezifikation. Martin entscheidet separat über Einrichtung und Freigabe. Bis dahin wird das Feld weder vorausgesetzt noch befüllt.

## Feld

- Tabelle `Tasks`, Feld `bearbeitet_von`.
- Feldtyp **Einzeiliger Text**. Leer bedeutet frei.
- Format im Betrieb: `<fach-agent>/<lauf-id>`, zum Beispiel `vertrieb/pilot-20270112-001`. Jede Ausführung hat eine eindeutige Lauf-ID. In das Feld gehören weder Kundenangaben noch Zugangsdaten.

## Konvention nach Freigabe

1. Der Agent liest den Datensatz über seine Task-ID unmittelbar vor dem Start. Ist das Feld belegt, meldet er die bestehende Reservierung und startet die fachliche Bearbeitung erst nach Klärung.
2. Ist das Feld leer, setzt der ausführende Agent vor der fachlichen Arbeit seinen Laufwert. Er liest den Datensatz zurück und beginnt erst nach Bestätigung seines eigenen Werts.
3. Der Agent hält Ergebnis und Abschlussstatus fest. Auch bei kontrolliertem Abbruch gibt er seine Reservierung frei, sobald er die Arbeit beendet hat.
4. Vor dem Leeren liest der Agent das Feld erneut. Er leert nur den eigenen Laufwert und prüft das leere Feld erneut. Bei Eigentümerwechsel, fehlender Verbindung oder unklarem Status meldet er den Blocker an Martin.
5. Nach einem Absturz bleibt die Reservierung zur Prüfung sichtbar. Martin räumt sie nach überprüftem Stillstand des betreffenden Laufs auf.

Lesen, Schreiben und Rücklesen sind getrennte Schritte. Das Feld ist eine kooperative Reservierung. Parallel konkurrierende Schreibvorgänge können damit allein nicht atomar ausgeschlossen werden. Für den Pilot übernimmt eine einzige zuständige Zuteilung die Koordination. Parallele Zuteilung derselben Task-ID erfordert eine separat freigegebene atomare Reservierung.

Der Ablauf ändert weder Altpfade in Airtable und n8n noch andere Felder der Tasks-Tabelle.
