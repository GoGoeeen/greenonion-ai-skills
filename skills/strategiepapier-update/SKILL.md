---
name: strategiepapier-update
description: "Wöchentlicher Update-Skill für das GreenOnion Strategiepapier (läuft automatisiert jeden Freitag per Scheduled Task, oder auf Zuruf). Sammelt eigenständig Evidenz aus Strategiepapier, Akquise-Check-Reports und Notion-Pipeline, berechnet Vorbefunde und Stoppsignal-Ampeln (Kill-Kriterium 30.09., Fallback 15.08.), stellt Martin die sieben Pflichtfragen mit Vorbefund zu Cash, Pipeline, Projekten, People und Prioritäten, und aktualisiert dann das Strategiepapier als neue versionierte MD-Datei. Verwende diesen Skill IMMER wenn Martin sagt \"Strategiepapier aktualisieren\", \"wöchentliches Update\", \"Freitagscheck\", \"Montagscheck\", \"Pipeline aktualisieren\", \"Strategiepapier pflegen\" oder ähnliches. Auch triggern wenn Martin das Strategiepapier hochlädt und fragt \"was müssen wir updaten\" oder \"lass uns das durchgehen\"."
---

# Strategiepapier-Update: Wöchentlicher Pflegeworkflow

[Evergreen](references/evergreen.md)

## Zweck

15-Minuten-Slot, einmal pro Woche (Freitag automatisiert per Scheduled Task um 05:07, oder auf Zuruf jederzeit). Der Skill sammelt die Evidenz selbst, berechnet Vorbefunde und Stoppsignal-Ampeln, stellt Martin sieben Pflichtfragen mit vorausgefülltem Vorbefund, und schreibt danach das Strategiepapier als neue versionierte Datei. Kein Blabla, keine Wiederholungen, kein Aufwärmen.

## Ablauf

### Schritt 1: Evidenz einsammeln

Nur diese drei Quellen, sonst nichts. Keine Datensammlung aus CRM, Mail, Sevdesk, HubSpot oder anderen Tools, das System existiert so nicht mehr und kostet nur Tokens.

a) Neueste Datei `GreenOnion_Strategiepapier_*.md` aus `~\OneDrive - GreenOnion FlexCo\AI Desktop\Intern\Strategie\` lesen (Kontext, nicht zusammenfassen). Existiert keine solche Datei: Notion-Strategieseite ([NOTION-PROJEKTDATENBANK]) als Basis nutzen und mit diesem Lauf die erste versionierte Datei anlegen.
b) Die Akquise-Check-Reports dieser Woche aus `~\OneDrive - GreenOnion FlexCo\AI Desktop\Sales\Pipeline-Reports\` lesen (Dateimuster `JJJJ-MM-TT_Akquise-Check.md`, Läufe Mo/Mi/Fr; fehlen Dateien oder der Pfad: in einer Zeile notieren und weitermachen).
c) Eine einzige Abfrage der Notion-Projektdatenbank ([NOTION-PROJEKTDATENBANK], Data Source: `NOTION_PROJECT_DATA_SOURCE_ID` aus der lokalen Konfiguration) für den aktuellen Pipeline-Stand.

### Schritt 2: Vorbefunde und Stoppsignale berechnen

Vor dem Fragenstellen berechnen:
- Bereinigte gewichtete Pipeline (Regeln wie im Akquise-Check: Deals ohne Entscheider, Datum oder Closing-% zählen nicht, On Hold zählt 0)
- Terminierte Eingänge 30 Tage
- Überfällige Forderungen
- MRR zugesagt vs. aktiv
- Stand Kill-Kriterium 30.09. (DZ Liesing kontrahiert ODER zwei weitere Deals vergleichbarer Größe, UND mindestens 2 Kunden zahlen Betrieb ab Monat 1)
- 15.08.-Fallback (kein zweites kontrahiertes Planungsprojekt bis 15.08.: Entscheidung fällig)

Stoppsignal-Ampeln (Definitionen aus der Strategie):
- Cash-In-Trajektorie vs. 10.000 EUR Minimum und 15.000 EUR Ziel bis 31.08.2026
- Weniger als 2 qualifizierte Erstgespräche pro Woche in 3 Folgewochen (aus den Wochenangaben der letzten Strategiepapier-Versionen)
- Akquiseanteil unter 30 Prozent in 2 Folgewochen (aus Martins Wochenangaben)
- Kundenspezifischer Anteil über 70 Prozent bei mehreren Projekten

Konsistenz-Check: Weichen Kill-Kriterium, Cash-Ziele oder Fokus zwischen Strategiepapier, Notion-Strategieseite und diesem Skill ab, benenne die Abweichung und frage Martin, welche Version gilt.

### Schritt 3: Sieben Pflichtfragen stellen

Alle sieben Fragen in einer einzigen Nachricht stellen, nummeriert, knapp, jede mit Vorbefund aus Schritt 2 in Klammern, damit Martin nur korrigieren statt erinnern muss. Nicht aufteilen, nicht dramatisieren.

```
Wöchentlicher Check. Bitte kurz antworten, dann aktualisiere ich das Papier.

1. Cash-Stand heute (EUR) und nächster erwarteter Eingang mit Datum? (Vorbefund einsetzen)
2. Pipeline-Änderungen: neue Deals, verlorene Deals, geänderte Closing-Wahrscheinlichkeiten oder Beträge? (Vorbefund einsetzen)
3. Abgeschlossene Projekte oder neue Aufträge diese Woche?
4. People/Channel: Änderungen bei Team, Partnern, Referrals? Wie viele Erstgespräche haben die zwei Vertriebsmitarbeiter diese Woche erzeugt, und wie hoch war Dein Akquiseanteil (Stunden oder Prozent)?
5. Friedhof: Irgendetwas, das raus oder rein soll?
6. Strategische Änderungen: Produkt, Positionierung, Preise? (Nur mit Begründung und Evidenz; Strategieänderungen außerhalb dieses Termins gibt es nicht.)
7. Top-3-Prioritäten für die nächste Woche?
```

Auf Martins Antworten warten. Keine Vermutungen, keine eigenständigen Updates. Wenn Martin nicht innerhalb des Laufs antwortet: Fragen stehen lassen, nichts updaten, keine Vermutungen ins Papier schreiben.

### Schritt 4: Antworten verarbeiten

Antworten durchgehen. Wenn etwas unklar oder widersprüchlich ist, eine gezielte Rückfrage stellen. Nicht mehrere auf einmal. Dann direkt zum Update.

### Schritt 5: Strategiepapier aktualisieren

Vollständige MD-Datei ausgeben mit:
- Datum im Header auf heute aktualisiert
- Alle geänderten Abschnitte eingearbeitet
- Status-Header (Abschnitt 1) immer neu schreiben, weil Cash und Pipeline sich jede Woche ändern
- Dateiname: `GreenOnion_Strategiepapier_YYYY-MM-DD.md`, im selben Ordner wie die bisherigen Versionen

Auch ohne inhaltliche Änderung: neue Datei mit aktualisiertem Status-Header und dem Vermerk "keine inhaltliche Änderung, Evidenz unverändert" ablegen. Jede inhaltliche Änderung bekommt eine Zeile: was, warum, welche Evidenz.

Die Top-3-Prioritäten im Papier sind Input für den Montags-/Mittwochs-/Freitags-Akquise-Check, der die neueste Papier-Version liest. Ändern sich Kill-Kriterium, Cash-Ziele oder Fokus, weise Martin ausdrücklich darauf hin, dass der Kontext-Block des Tasks `projekt-akquise-check` angepasst werden muss, damit beide Tasks synchron bleiben.

Abschluss-Output: Ampel-Kurzprotokoll (Cash, Pipeline, Stoppsignale, Kill-Kriterium-Countdown) plus die Top-3-Prioritäten. Sonst nichts.

## Inhaltliche Regeln beim Schreiben

Diese Regeln gelten für jede Version des Strategiepapiers:

- Kein Nachhaltigkeitsjargon: kein "holistisch", "ganzheitlich", "Synergien", kein "ESG" als Buzzword
- Keine Em-Dashes (— oder –), stattdessen Komma, Punkt, Doppelpunkt oder neuer Satz
- Zahlen immer in EUR, keine Abstraktionen
- Risikohinweise klar benennen, nicht wegoptimieren
- Friedhof ist kein Mülleimer: nur rein was wirklich tot oder geparkt ist, mit kurzem Grund
- Twin Transition ist internes Kompasswort, taucht nach außen nie auf

## Struktur des Strategiepapiers (sieben Abschnitte, immer gleich)

1. Status-Header (Cash, Pipeline-Klammer, Betriebsmodus)
2. Strategische Klammer (Positionierung, Zielgruppe, Engpass-Thema)
3. Produktportfolio (Hauptprodukt, zweite Schiene, Akquise-Motor, Eingestampft)
4. Pipeline-Aggregation (gewichtet, drei Kategorien, Risikohinweise)
5. People und Channel (Intern, Vertrieb extern, Partner aktiv, Partner Wartestellung, Investoren, Referral)
6. Aktive Projekte (je ein Absatz pro Projekt, Status und nächste Aktion)
7. Friedhof

## Wichtig

Das Papier ist maximal drei A4-Seiten. Wenn es länger wird, kürzen, nicht dehnen. Detail gehört in Notion, nicht ins Strategiepapier.
