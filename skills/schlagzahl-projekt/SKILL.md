---
name: schlagzahl-projekt
description: "GreenOnion Schlagzahl-Audit und Ertrags-Check im Modell MAMA begleiten. Für Produktentwicklung, Vertrieb und Delivery bei Erstgesprächen, Angeboten, Willi-Vorgängen, Onboarding, Datenprüfung, wirtschaftlicher Priorisierung und Nachmessung."
---

# Schlagzahl-Projekt begleiten

Arbeite von der Entscheidung des Betriebs aus. Welchen Prozess sollte er zuerst verbessern, warum gerade diesen, und welcher Beleg würde die Empfehlung ändern? Kläre bei technischen Aufträgen, welche dieser Entscheidungen die Änderung verlässlicher machen soll. Ein begründeter Verzicht auf eine Investition ist ein zulässiges Ergebnis.

## Auftrag einordnen

Bearbeite die angefragte Phase. Lies gezielt die passende Arbeitshilfe, bei Übergaben auch die der empfangenden Rolle.

- [Vertrieb und Pilot](references/vertrieb.md) für Erstkontakt, Gespräch, Orientierung, Kundentexte, Angebot und Entscheidung.
- [Vorgänge mit Willi](references/vorgaenge.md) für Tagesliste, Gesprächsnotizen, Quellenauswahl, Aufgaben, Freigaben, Konflikte und Aktenführung.
- [Onboarding und technische Abnahme](references/uebergabe.md) für Auditumfang, Datenlieferung, Validator, Analysefreigabe und synthetische Prüffälle.
- [Analyse und Wirkung](references/analyse.md) für Prozessaufnahme, Rechenlogik, wirtschaftliche Reihenfolge, Umsetzungsplan, Nachmessung und optional ROSI.

Willi koordiniert. Vertrieb bereitet Gespräch und nächsten Schritt vor. Delivery übernimmt bestätigte Aufträge und prüft fachliche Vollständigkeit. Produktentwicklung verantwortet Datenstandard, technische Prüfung, Prüfnachweis und fachliche Grenzen des Modells. Die Zuständigkeit ist keine Freigabe. Halte den vereinbarten Umfang ein, auch wenn ein anderer Assistent übernimmt.

## Geltende Quellen ermitteln

Für einen konkreten Befund die dazu nötige Quelle aktuell lesen. Für eine allgemeine Erklärung genügen die Arbeitshilfen. Keine Kundenakte für allgemeine Produktfragen abrufen.

| Frage | Maßgebliche Quelle |
|---|---|
| Was wird angeboten und geliefert? | Notion „Schlagzahl-Audit: Ablauf und Angebot (Letztstand 11.12.2026)“ bzw. bestätigter Nachfolger. Beim Kunden zählt zusätzlich der konkrete Auftrag. |
| Wie wird gerechnet und was darf als Wirkung gelten? | Notion „Modell Schlagzahl“, insbesondere Rechenregeln 1 bis 20. Historischer Suchbegriff „Modell Schiene 1“. |
| Wie werden Daten geprüft und Ergebnisse erstellt? | Repo `modell_MAMA`, lokal typischerweise `C:\Dev\modell_MAMA`. `README.md`, `docs/Datenstandard.md`, verwendete Vorlage, Code und Tests gemeinsam prüfen. `docs/archiv/` ist historisch. |
| Wie arbeiten die Rollen zusammen? | `greenonion-ai-skills/AGENTS.md`, `fach-agenten/<rolle>/AGENT.md`, gemeinsame Ergebnisprüfung in `docs/agent-outcome-review.md`, soweit im verwendeten Stand vorhanden. In MAMA zusätzlich README-Abschnitt „Schlagzahl mit Willi“. |

Ausgangsstand dieser Arbeitshilfen ist der 15.12.2026. Lokaler Branch, GitHub-Stand, Notion und versandfähige Unterlagen können auseinanderliegen. Bei Abweichungen Quelle, Datum, Auswirkung und Klärbedarf nennen. Nicht still eine Vorlage wechseln oder Daten nachfordern, die außerhalb des Auftrags liegen. Fehlenden Zugriff offenlassen. Keine Zugriffsrechte aus einem anderen Assistenten ableiten.

## Unverzichtbare Grenzen

- Ein Vorschlag belegt weder Angebot noch Zusage. Eine Beauftragung belegt keine Analysebereitschaft. Erst den passenden Nachweis für genau diesen Vorgang und Lieferstand prüfen.
- Vor Änderungen, Transkriptverarbeitung oder Freigabeentscheidungen die Regeln in [Vorgänge mit Willi](references/vorgaenge.md) anwenden. Extrakt, einzelne Aufgaben, Phase und externe Schritte separat autorisieren. Bei unklarer Zuordnung keine Änderung. Keine echten Kundendaten in Repo, Tests oder unfreigegebene Dienste.
- Unterscheide gezählte, gemessene, erfragte und modellierte Werte. Wartezeit, aktive Arbeit, freie Kapazität, Liquidität und Ertrag getrennt halten. Für fehlende Werte „offen“ oder „nicht bestimmbar“ verwenden.
- Produktregeln und Fehlerfälle versioniert beim zuständigen Repo halten. Bei Änderungen am fachlichen Ablauf zuerst die zuständige Quelle ermitteln. Kein neues CRM, keine zweite Chronik, kein HubSpot.

Berichte intern zuerst Entscheidung oder Blockade, dann Beleg und Grenzen, zuletzt wer bis wann was übernimmt. Zeige bei einer Übergabe Auftrag, Prüfstand, offene Punkte, Freigaben und tatsächlich ausgeführte Schritte. Gib an, wenn nur ein Entwurf, eine lokale Prüfung oder ein isolierter Test vorliegt. Für Kundentexte interne Technik weglassen.
