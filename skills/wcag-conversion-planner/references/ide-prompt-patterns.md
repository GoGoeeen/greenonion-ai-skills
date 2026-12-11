# IDE-Prompt-Patterns

## Neuer HTML-Template-Prompt

```text
Wir arbeiten im Projekt "<projektname>".

Ziel:
Erstelle die Datei <pfad/datei.html> als barrierefreie Beispielseite / Template-Seite.

Vorbereitung:
Bitte ansehen:
- templates/master.html
- layouts/<layout>.html
- components/<komponente>.html

Wichtig:
- bestehende Struktur, Klassen und Patterns übernehmen
- keine neuen Komponenten bauen
- keine neuen Klassen erfinden, wenn passende Klassen vorhanden sind

Erstellen:
Datei:
<pfad/datei.html>

Inhalt:
<kurze Beschreibung>

Platzhalter verwenden:
##PLACEHOLDER_1##
##PLACEHOLDER_2##

Accessibility:
- html lang="de"
- sinnvoller title
- genau eine h1
- logische Heading-Struktur
- sichtbare Labels bei Formularen
- aria-describedby korrekt bei Hint + Error
- Fehlertexte initial hidden
- kein initiales aria-invalid
- keine unnötigen Live-Regions
- keine duplicate IDs
- keine leeren hrefs
- Tastaturbedienung erhalten

Nach Umsetzung ausgeben:
1. Datei erstellt
2. verwendetes Layout
3. verwendete Komponenten
4. wichtige Accessibility-Entscheidungen
5. Annahmen oder offene Punkte
```

## Korrektur-Prompt

```text
Wir arbeiten im Projekt "<projektname>".

Ziel:
Korrigiere die bestehende Datei <pfad> gezielt.
Keine Struktur neu bauen. Nur die folgenden Punkte ändern:

1. <konkrete Änderung>
2. <konkrete Änderung>

Nicht ändern:
- Klassen
- IDs, außer explizit genannt
- JS-Hooks
- Layout-Struktur

Nach Umsetzung bestätigen:
1. Datei aktualisiert
2. welche Punkte geändert wurden
3. ob Annahmen getroffen wurden
```

## README-Prompt

```text
Erstelle oder aktualisiere README.md im Projekt-Root.

Die README muss enthalten:
- Projektübersicht
- Projektstruktur
- Layout-Regeln
- Komponenten-Regeln
- Platzhalter-System
- Formularregeln
- ID-Regeln
- Accessibility-Regeln
- QA-Checkliste
- Verweis auf MAPPING.md
- Integrationsstrategie
- ToDos für IT

Stil:
- Deutsch
- kurz
- technisch
- keine Marketing-Sprache
```
