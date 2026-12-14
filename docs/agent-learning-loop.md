# Lernschleife aus Martins Feedback

Vertrag `greenonion.agent-learning.v1` für den Orchestrator und alle fünf Fachrollen. Ergänzt die [Ergebnisprüfung](agent-outcome-review.md): Dort melden Agenten Befunde, hier verbessert Martins Feedback die nächste Arbeit. Keine automatische Speicherung, kein Modelltraining, kein neuer n8n-Pfad.

1. **Zuordnen.** Der Orchestrator verknüpft konkretes Feedback intern mit Rolle und Ergebnis. Die Rolle klärt, ob es eine Einzelfallkorrektur, eine wiederverwendbare Arbeitsregel oder eine unklare Beobachtung ist. Einen Einzelfall nur im beauftragten Kundenkontext behandeln; ihn nicht als allgemeine Regel übernehmen.
2. **Vorschlagen.** Die zuständige Rolle liefert eine datensparsame Beschreibung, genau einen betroffenen Skill oder Vertrag, eine konkrete Änderung, ein anonymisiertes Vorher/Nachher-Beispiel und ein Abnahmekriterium. Unklarheiten fragt der Orchestrator gezielt bei Martin nach. Ein Vorschlag ist keine Aufgabe in Airtable und keine Freigabe.
3. **Freigeben und versionieren.** Martin entscheidet über die konkrete Fassung und ihren Umfang. Eine inhaltlich revidierte Fassung braucht erneut sein Okay. Nur freigegebene Änderungen als PR samt Tests vorlegen; der Repo-Merge bleibt getrennt. Keine Rohgespräche, Kundennamen, Kontaktdaten oder Freigabegeheimnisse in Skills/Testdaten. Nicht aus unbestätigten Vorschlägen in `MEMORY.md` lernen.
4. **Beim nächsten passenden Auftrag prüfen.** Die Rolle lädt die freigegebene Skill-Fassung ohne alten Chat und gibt den verwendeten Stand plus einen konkreten Beleg der Anwendung zurück. Der Orchestrator prüft das vor der Übergabe. Ohne Nachweis bleibt die Anwendung offen; bei einem Rückfall schlägt die Rolle eine Korrektur vor. Diese Prüfung gibt keine zusätzlichen Schreib- oder Versandbefugnisse.

## Rückmeldung

Intern: `role`, Auftragsreferenz, `skillRef` (Pfad und Commit oder Version), `scope` (`case | reusable | unclear`), knapper Befund, konkrete Abnahme und Stand (`proposed | approved | tested | applied | blocked`). Nur `applied`, wenn das Ergebnis am vereinbarten Kriterium geprüft wurde; ein grüner Fixture-Test ist dafür alleine nicht ausreichend. Im Chat steht eine kurze echte Quellenzeile, z. B. „Marketing: eigener Entwurf · Vertrieb: Kundenkontext · Willi: Synthese“. Ohne Fachrolle „Willi, ohne Fachagent“.

## Abnahme

- Eine Einzelfallkorrektur ändert keinen allgemeinen Skill.
- Ohne Freigabe oder bei neuer Fassung bleibt der Vorschlag unveröffentlicht.
- Alle fünf Rollen können den zentralen Ablauf laden, ohne Kopien des Vertrags.
- Erster Marketing-Test: [Prozesscheck-Erstansprache](../skills/erstansprache-prozesscheck/SKILL.md). Ein frischer Client bekommt nur den Skill-Stand und eine synthetische Firmenbeschreibung. Der Entwurf nennt belegte Neuerung und Kundennutzen, wahrt die Prozessfrage als Hypothese, nennt wenig Einstiegsaufwand und verspricht weder Ersparnis noch Förderung. Erst ein tatsächlich geprüfter nächster Entwurf belegt Anwendung.
