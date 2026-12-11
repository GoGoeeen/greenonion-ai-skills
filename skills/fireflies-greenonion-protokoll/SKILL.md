---
name: fireflies-greenonion-protokoll
description: "Erstellt aus Fireflies-Meetings oder exportierten Fireflies-Transkripten automatisch ein bereinigtes deutsches Gesprächsprotokoll als geprüfte PDF im verbindlichen GreenOnion-Layout. Verwenden bei Anfragen nach Meetingprotokollen, Gesprächsnotizen, Beschlüssen oder Aufgabenlisten aus Fireflies, besonders wenn GreenOnion-CI, Logo, Teilnehmer, Themen, Entscheidungen und Verantwortlichkeiten gefordert sind."
---

# Fireflies GreenOnion Protokoll

Ein Fireflies-Meeting in ein sachliches, kompaktes Gesprächsprotokoll überführen und mit dem lokalen Renderer als GreenOnion-PDF ausgeben.

## Ablauf

1. Meeting bestimmen.
   - Fireflies-Link oder Meeting-ID direkt verwenden.
   - Bei relativen Angaben wie "gestern" die Zeitzone Europe/Vienna und das tatsächliche Meetingdatum verwenden.
   - Mit den verfügbaren Fireflies-Tools mindestens Metadaten, Zusammenfassung und Transkript abrufen.
   - Falls Fireflies nicht erreichbar ist, nach dem Fireflies-Markdown-Export oder Transkript fragen.
2. Inhalt aufbereiten.
   - `references/content_rules.md` vollständig lesen.
   - Titel, Datum, Teilnehmer, Projektbezug, Themen, nummerierte Abschnitte und Aktionen erfassen.
   - Nichts erfinden. Unsichere Namen, Zahlen oder Termine als offenen Punkt kennzeichnen.
3. JSON erstellen.
   - Das Schema aus `references/input_schema.md` verwenden.
   - Die Datei ausschließlich in `work/` des aktuellen Projekts speichern.
4. PDF rendern.
   - Das gebündelte Skript ausführen:

```powershell
python scripts/go_render_minutes.py --input work/meeting_minutes.json --output outputs/GreenOnion_Gespraechsprotokoll_<Thema>_<YYYYMMDD>.pdf --work-dir work/rendered_minutes
```

   - Den im Workspace gebündelten Python-Interpreter bevorzugen.
   - Wenn der Headless-Browser durch die Sandbox blockiert wird, gezielt die Freigabe für diesen lokalen Rendervorgang anfordern.
5. Ergebnis prüfen.
   - Die PDF mit dem PDF-Skill rendern und alle Seiten visuell prüfen.
   - Text extrahieren und auf Titel, Teilnehmer, Aktionen, Nullzeichen und fehlende Glyphen prüfen.
   - Sicherstellen, dass Logo, Gilroy-Schrift, A4-Ränder, Tabellen und Seitenumbrüche korrekt sind.
   - Nur die fertige PDF aus `outputs/` verlinken.

## Verbindliche Regeln

- Sprache: Deutsch, professionell, direkt und neutral.
- Layout und Assets nicht frei neu gestalten. Das Skript und die gebündelten Assets verwenden.
- Offensichtliche Fireflies-Erkennungsfehler nur bei eindeutigem Kontext korrigieren.
- Aussagen, Beschlüsse und Aufgaben voneinander trennen.
- Verantwortliche und Termine nur nennen, wenn sie im Meeting belegt sind.
- Kundendaten lokal verarbeiten. Keine weiteren externen Dienste ohne ausdrückliche Freigabe verwenden.
- Primärausgabe ist PDF. Eine HTML-Zwischenversion bleibt in `work/`.

## Ressourcen

- `scripts/go_render_minutes.py`: validiert das JSON, erzeugt das HTML und rendert die PDF.
- `references/input_schema.md`: Eingabeschema und Beispiel.
- `references/content_rules.md`: Regeln für Bereinigung und redaktionelle Verdichtung.
- `assets/`: GreenOnion-Logo.
- Die drei lizenzierten Gilroy-Dateien `Gilroy-Regular.ttf`, `Gilroy-Bold.ttf` und `Gilroy-Black.ttf` über `GREENONION_FONT_DIR` aus einem lokalen Ordner bereitstellen.
