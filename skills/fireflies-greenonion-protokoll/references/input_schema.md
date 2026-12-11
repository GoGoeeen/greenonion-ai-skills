# Eingabeschema

Das Rendering-Skript erwartet UTF-8-JSON mit dieser Struktur:

```json
{
  "title": "GreenOnion & Raiffeisen Salzburg Update",
  "date": "15. Juli 2026, 13:30 Uhr",
  "metadata": [
    {
      "label": "Teilnehmer GreenOnion",
      "value": "Martin Watzka"
    },
    {
      "label": "Teilnehmer Kunde",
      "value": "Vorname Nachname"
    },
    {
      "label": "Projektbezug",
      "value": "Pilotprojekt und Folgethemen"
    }
  ],
  "topics": [
    "Status des Pilotprojekts",
    "Nächste Schritte und Verantwortlichkeiten"
  ],
  "sections": [
    {
      "title": "1. Status Pilotprojekt",
      "items": [
        "Der **Pilotbericht ist abgeschlossen**.",
        "Die Freigabe durch den Kunden steht noch aus."
      ]
    }
  ],
  "actions": [
    {
      "action": "Finalen Bericht übermitteln",
      "owner": "GreenOnion",
      "note": "Nach Freigabe durch den Kunden"
    }
  ],
  "footer_note": "Protokoll erstellt auf Basis der automatischen Gesprächsaufzeichnung."
}
```

## Regeln

- `title`, `date`, `metadata`, `topics`, `sections` und `actions` sind Pflichtfelder.
- `metadata` enthält 1 bis 6 Einträge.
- Jeder Abschnitt benötigt `title` und mindestens einen Eintrag in `items`.
- Jede Aktion benötigt `action`, `owner` und `note`. Unbekannte Angaben als "Offen" kennzeichnen.
- In Themen und Abschnittspunkten sind `**fett**` und `*kursiv*` erlaubt.
- Keine HTML-Tags in das JSON schreiben.
- `footer_note` ist optional. Ohne Wert wird der Standardhinweis verwendet.
