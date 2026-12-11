# task-observer Installation

## Ergebnis

Der Skill wurde aus der bereitgestellten Markdown-Datei als installierbarer Skill vorbereitet:

```text
KI_AUSGABE/task-observer/SKILL.md
```

## Installation

Kopiere den gesamten Ordner `task-observer` in dein lokales Skills-Verzeichnis.
Der Dateiname muss dort `SKILL.md` bleiben.

Typische Zielstruktur:

```text
[skills-directory]/task-observer/SKILL.md
```

## Aktivierungsanweisung

Damit der Skill zuverlässig bei operativen Arbeitssessions geladen wird, füge diese Anweisung in deine Projekt- oder Agenten-Instruktionen ein:

```markdown
At the start of any task-oriented session where you will use tools and produce
deliverables, invoke the task-observer skill before beginning work. This
ensures skill improvement opportunities are captured throughout the session.

When loading any skill, check the observation log for OPEN observations
tagged to that skill. Apply their insights to the current work, even if
the skill file has not been updated yet. This enables immediate application
of observations before they are permanently integrated during the weekly
review.
```

## Initialisierte Arbeitsdateien

Zusätzlich wurden leere Startdateien für Beobachtungen vorbereitet:

```text
KI_AUSGABE/skill-observations/log.md
KI_AUSGABE/skill-observations/cross-cutting-principles.md
KI_AUSGABE/skill-observations/last-review-date.txt
```

Diese Dateien gehören in den persistenten Workspace, den der Skill für Beobachtungen verwenden soll.
