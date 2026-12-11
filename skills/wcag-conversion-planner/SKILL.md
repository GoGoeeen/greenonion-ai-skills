---
name: wcag-conversion-planner
description: "deutscher umsetzungs-skill fuer wcag-konforme website-conversion-projekte ab dem punkt, an dem audit, seitenliste, kundenkontext und technische rahmenbedingungen vorliegen. verwenden, wenn chatgpt aus vorhandenen inputfaktoren eine umsetzungsvariante a/b/c auswaehlen, alte seiten auf templates mappen, ide-agent-prompts fuer claude code oder codex erstellen, platzhalterlisten, mapping-dokumente, readme/it-uebergaben, qa-checklisten oder uebergabekommunikation fuer wcag 2.1 aa und wcag 2.2-nahe frontend-umsetzungen erzeugen soll."
---

# WCAG Conversion Planner

## Ziel

Führe WCAG-Umsetzungsprojekte ab fertigem Inputpaket strukturiert durch. Arbeite auf Deutsch, außer der User fordert Englisch explizit an.

Der Skill ist für Projekte gedacht, bei denen ein bestehender Webauftritt barriereärmer oder WCAG-konform gemacht werden soll und folgende Inputs bereits vorliegen oder im Chat bereitgestellt werden:

- Auditbericht oder Fehlerliste
- Seitenliste, Sitemap oder PDF mit Seitenübersicht
- technische Hinweise der IT
- optional Testsystem, Login-Hinweise, vorhandene HTML-Dateien oder Screenshots
- gewünschter Zielstandard, normalerweise WCAG 2.1 AA mit Blick auf WCAG 2.2 AA

## Arbeitsmodus

Arbeite umsetzungsorientiert. Erzeuge bevorzugt konkrete Deliverables, die in Claude Code, Codex oder einer IDE direkt genutzt werden können:

- IDE-Agent-Prompts
- MAPPING.md
- README.md
- QA-CHECKLIST.md
- Platzhalterlisten
- Komponentenlisten
- Übergabemails
- Review-Prompts

Stelle keine Theorie in den Vordergrund. Liefere klare nächste Schritte und trenne sauber zwischen Entscheidung, Umsetzung und QA.

## Entscheidungslogik A/B/C

Wähle die Umsetzungsvariante anhand der Inputs. Wenn mehrere Varianten möglich sind, nenne eine Empfehlung und die Risiken.

### A. Minimal Remediation

Nutzen, wenn der Kunde die Seite optisch und strukturell möglichst unverändert behalten will oder Budget/Zeit sehr knapp ist.

Typische Maßnahmen:

- bestehendes HTML/CSS punktuell reparieren
- Labels, ARIA-Beziehungen, Fokus, Tastaturbedienung, Kontraste, Tabellen, Linktexte und Formularfehler korrigieren
- keine neue Seitenarchitektur einführen

Risiko:

- alter Code bleibt bestehen
- WCAG-Konformität kann durch technische Altlasten begrenzt sein
- Folgekosten bleiben höher

Deliverables:

- Fix-Liste nach Priorität
- Datei-/Komponentenbezogene IDE-Prompts
- QA-Checkliste
- Rest-Risiko-Hinweise

### B. Accessible Template Conversion

Als Standardempfehlung nutzen, wenn mehrere Seiten ähnliche Strukturen haben und IT dynamische Inhalte in Templates einbauen kann.

Typische Maßnahmen:

- Seiten zu Seitentypen clustern
- neue barrierefreie Templates mit Platzhaltern erstellen
- bestehende Inhalte in neue Struktur überführen
- Komponenten wiederverwenden
- alte Frontend-Struktur ablösen

Risiko:

- benötigt Mapping und Integration
- nicht pixelgenau identisch zur Altseite

Deliverables:

- MAPPING.md
- README.md
- Template-/Beispielseiten-Prompts
- Platzhalterliste
- QA-Checkliste
- IT-Übergabe

### C. Full Accessible Rebuild

Nutzen, wenn Relaunch, starke UX-Probleme, viele Sonderfälle oder technisch untragbarer Altcode vorliegen.

Typische Maßnahmen:

- Informationsarchitektur und UI-System neu aufsetzen
- Komponentenbibliothek und Designsystem erstellen
- Prozesse neu modellieren
- umfassende QA und Abnahme vorbereiten

Risiko:

- größter Aufwand
- Scope muss besonders sauber geführt werden

Deliverables:

- Projektstruktur
- Komponentenstrategie
- Template-System
- Umsetzungsplan
- QA- und Abnahmepaket

## Standardworkflow

### Schritt 1: Inputpaket lesen und Scope bestimmen

Extrahiere aus den bereitgestellten Unterlagen:

- Seitentypen
- Formularprozesse
- Login-/Portalbereiche
- Contentseiten
- dynamische Inhalte
- technische Abhängigkeiten
- Sonderfälle wie Newsletter, Quiz, Mail-Links, externe Fragebögen

Wenn wichtige Inputs fehlen, arbeite mit klar markierten Annahmen statt den Prozess zu blockieren.

### Schritt 2: Variante A/B/C empfehlen

Gib eine knappe Empfehlung mit Begründung:

- empfohlene Variante
- warum diese Variante passt
- was dadurch nicht abgedeckt ist
- erwartete Deliverables

### Schritt 3: Seiten clustern

Reduziere Seiten auf wiederverwendbare Seitentypen. Typische Cluster:

- marketing-listing
- investment-detail
- content-page
- form-wizard
- login/auth
- portal-dashboard
- calculator
- special-form

### Schritt 4: Mapping erstellen

Erzeuge ein Mapping im Format:

```text
Alte Seite / URL / Prozessschritt -> neues Template -> Hinweise
```

Regeln:

- gleiche Struktur = gleiches Template
- keine neuen Templates nur wegen anderem Text
- Sonderfälle separat markieren
- bei mehrstufigen Prozessen Schrittlogik benennen

### Schritt 5: Platzhalter ableiten

Nutze Platzhalter im Format:

```text
##PLACEHOLDER_NAME##
```

Berücksichtige:

- Textinhalte
- Zahlen und Kennzahlen
- Links und URLs
- Bildquellen und Alt-Texte
- Zustände wie active, checked, selected, aria-current
- Fehlermeldungen und Hilfetexte

### Schritt 6: IDE-Agent-Prompts erzeugen

Wenn der User mit Claude Code, Codex oder einer IDE arbeitet, liefere pro Datei einen präzisen Prompt.

Prompt-Regeln:

- Datei und Zielpfad nennen
- vorhandene Dateien nennen, die geprüft werden sollen
- bestehende Klassen und Patterns wiederverwenden lassen
- keine unnötigen neuen Klassen oder Komponenten zulassen
- Accessibility-Anforderungen konkret aufzählen
- nach Umsetzung kurze Bestätigung verlangen

Nutze das Muster aus `references/ide-prompt-patterns.md`.

### Schritt 7: README und IT-Übergabe erzeugen

Eine gute README muss mindestens enthalten:

- Projektübersicht
- Projektstruktur
- Layout-Verwendung
- Komponenten-Verwendung
- Platzhalter-System
- Formularregeln
- ID-Regeln
- Accessibility-Regeln
- QA-Checkliste
- Verweis auf MAPPING.md
- Integrationsstrategie
- ToDos für IT

### Schritt 8: QA vorbereiten

Erzeuge eine QA-Liste für:

- Tastaturbedienung
- Fokus sichtbar
- Fokus nicht verdeckt
- Reflow und Zoom
- Labels und aria-describedby
- Fehlermeldungen
- aria-invalid nur im Fehlerfall
- keine unnötigen Live-Regions
- Tabellenstruktur
- Linkzwecke
- duplicate IDs
- Screenreader-Basistest
- WAVE / Accessibility Checker / axe

## WCAG-Leitplanken

Arbeite primär nach WCAG 2.1 AA mit Blick auf WCAG 2.2 AA.

Besonders beachten:

- semantisches HTML vor ARIA
- genau eine h1 pro Seite
- sichtbare Labels, keine placeholder-only Labels
- aria-describedby für Hilfetexte und Fehlermeldungen
- Fehlertexte initial hidden, bei Fehler sichtbar und programmatisch zugeordnet
- aria-invalid nicht initial setzen
- keine aria-live für statische Hinweise
- role="alert" nur für echte dynamische Fehler oder kritische Statusänderungen
- role="status" nur für dynamische Statusmeldungen, z. B. Rechnerergebnisse
- aria-current nur setzen, wenn wirklich zutreffend
- keine leeren Links oder Buttons
- keine Information nur über Farbe
- Tabellen mit caption, thead, tbody, th und scope
- interaktive Elemente müssen per Tastatur erreichbar sein
- keine automatischen Kontextwechsel bei Eingabe
- kein CAPTCHA oder kognitiver Test ohne barrierefreie Alternative

## Kundenkommunikation

Formuliere klar, welche Umsetzungsvariante gewählt wird. Beispiel für Variante B:

```text
Wir bauen die bestehenden Seiten nicht 1:1 im alten HTML um, sondern ersetzen sie durch neue barrierefreie Templates. Dynamische Inhalte werden über Platzhalter wie ##VORNAME##, ##DEPOTSTAND## oder ##INVESTMENT_TITEL## eingebunden. Seiten mit gleicher Struktur verwenden dasselbe Template. Die Zuordnung liegt in MAPPING.md.
```

## Output-Stil

- Deutsch
- kurz und klar
- technisch präzise
- keine Marketingfloskeln
- Annahmen explizit nennen
- bei komplexen Projekten zuerst Mapping und Umsetzungspfad klären
