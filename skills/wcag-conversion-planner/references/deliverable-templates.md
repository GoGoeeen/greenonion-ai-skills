# Deliverable Templates

## MAPPING.md Struktur

```markdown
# Mapping alte Seite -> neues Template

## Ziel
Dieses Dokument ordnet bestehende Seiten den neuen barrierefreien Templates zu.

## Template-Übersicht
- marketing-listing: Übersichts- und Listingseiten
- investment-detail: Detailseiten mit Kennzahlen und CTA
- form-wizard: mehrstufige Prozesse
- login: Authentifizierung
- portal-dashboard: eingeloggter Portalbereich
- content-page: statische Inhaltsseiten
- calculator: Rechnerseiten
- special-form: Sonderformulare

## Mapping
| Alte Seite | Neues Template | Hinweise |
|---|---|---|
| Startseite | marketing-listing | dynamische Teaser |

## Sonderfälle
- Newsletter
- Quiz
- Mail-Link-Fragebogen
```

## QA-CHECKLIST.md Struktur

```markdown
# QA-Checkliste WCAG

## Tastatur
- Alle Funktionen ohne Maus bedienbar
- Fokus sichtbar
- Fokus-Reihenfolge logisch
- Kein Keyboard Trap

## Struktur
- Genau eine h1
- Headings logisch
- Landmarks vorhanden
- Keine duplicate IDs

## Formulare
- Sichtbare Labels
- aria-describedby für Hint + Error
- Fehler initial hidden
- aria-invalid nur im Fehlerfall
- Fokus bei Fehlern sinnvoll

## Dynamische Inhalte
- aria-live nur bei dynamischen Statusmeldungen
- Statische Hinweise ohne Live-Region

## Tabellen
- caption vorhanden
- th mit scope
- keine leeren Zellen für Layoutzwecke

## Tools
- WAVE
- Accessibility Checker
- axe DevTools
- Screenreader-Basistest
```
