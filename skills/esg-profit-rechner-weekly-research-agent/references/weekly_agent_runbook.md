# Weekly Agent Runbook

## Zweck

Dieses Runbook beschreibt den woechentlichen Ablauf fuer den Research-Agenten, der neue Studien fuer den ESG-Profit-Rechner sucht und diese gegen die bestehende Knowledge Base prueft.

Der Agent darf keine Eintraege direkt in die produktive Knowledge Base schreiben. Neue Funde kommen immer zuerst in die Review-Queue.

## Verbindliche Eingabedateien

Diese Dateien muessen zu Beginn jedes Laufs geladen werden:

1. `measures.csv`
2. `studies_master.csv`
3. `measure_study_map.csv`
4. `search_taxonomy.csv`
5. `agent_rules.md`
6. `review_queue_template.csv`

## Verbindliche Ladereihenfolge

Der Agent soll die Dateien in genau dieser Reihenfolge laden:

### 1. `agent_rules.md`
Zuerst das Regelwerk lesen, damit die Klassifikation von Anfang an klar ist.

### 2. `measures.csv`
Dann den aktuellen Massnahmenbestand laden.

### 3. `measure_study_map.csv`
Danach die vorhandenen Verknuepfungen zwischen Measures und Studien laden.

### 4. `studies_master.csv`
Dann die bereits bekannten Studien laden.

### 5. `search_taxonomy.csv`
Danach die Suchbegriffe, Synonyme, Ausschlussbegriffe und Suchlogiken laden.

### 6. `review_queue_template.csv`
Zum Schluss die Zielstruktur fuer neue Treffer laden.

## Ziel eines Wochenlaufs

Ein Wochenlauf soll:

- neue potenziell relevante Studien finden
- gegen bestehende Studien pruefen
- gegen bestehende Measures pruefen
- jeden Treffer klassifizieren
- eine neue Review-Datei erzeugen
- eine kurze Wochenzusammenfassung erzeugen

Nicht Ziel eines Wochenlaufs:

- direkte Aenderung von `studies_master.csv`
- direkte Aenderung von `measure_study_map.csv`
- direkte Aufnahme neuer Measures
- automatische Freigabe von Treffern ohne menschliche Pruefung

## Empfohlener Wochenrhythmus

- Frequenz: 1x pro Woche
- Suchfokus: lieber wenige, hochwertige Treffer
- Zielmenge: ca. 10 bis 20 gut gepruefte relevante Kandidaten pro Lauf
- Fallback: wenn es in einer Woche keine guten Treffer gibt, ist ein leerer oder sehr kurzer Report erlaubt

## Standard-Ablauf pro Wochenlauf

### Schritt 1. KB laden
Lade alle verbindlichen Eingabedateien in der festgelegten Reihenfolge.

### Schritt 2. KB analysieren
Ermittle:
- welche Measures schwach belegt sind
- welche Measures nur alte Evidenz haben
- welche Measures wenig Europa-Bezug haben
- welche Themenfelder unterrepraesentiert sind
- welche angrenzenden Themen hohes Potenzial fuer neue Measures haben

### Schritt 3. Suchfelder priorisieren
Leite aus der KB die priorisierten Suchfelder fuer diese Woche ab.

Bevorzugt:
- KMU-relevante Themen
- Studien ab 2023
- Europa-Bezug
- peer-reviewed Evidenz
- klare EUR-Logik

### Schritt 4. Recherche
Nutze die Suchlogik aus `search_taxonomy.csv` und suche in mehreren Varianten:
- measure-bezogen
- outcome-bezogen
- branchenbezogen
- deutsch und englisch
- mit Synonymen
- mit Ausschlussbegriffen

### Schritt 5. Treffer pruefen
Fuer jeden relevanten Treffer pruefen:
- bereits in `studies_master.csv` enthalten?
- passt zu bestehender Measure?
- besserer Beleg fuer bestehende Measure?
- Vertiefung einer bestehenden Measure?
- potenzielle neue Measure?
- nicht neu genug?

### Schritt 6. Treffer bewerten
Bewerte jeden Treffer anhand der definierten Scores:
- novelty_score
- evidence_quality_score
- europe_fit_score
- kmu_fit_score
- eur_quantification_score
- implementation_relevance_score
- causal_strength_score
- overall_priority_score

### Schritt 7. Review-Queue befuellen
Schreibe alle relevanten neuen Treffer in eine neue Wochen-Datei auf Basis von `review_queue_template.csv`.

### Schritt 8. Wochenzusammenfassung erstellen
Erzeuge zusaetzlich eine kurze Markdown-Datei mit:
- Anzahl gesichteter Quellen
- Anzahl relevanter Treffer
- Verteilung nach Klassifikation
- Top-Kandidaten
- moegliche neue Measures
- Unsicherheiten und offene Punkte

## Verbindliche Dateinamen fuer Outputs

Verwende fuer jeden Lauf ein Datumsformat `YYYY-MM-DD`.

### Review-Queue
Dateiname:
`review_queue_YYYY-MM-DD.csv`

Beispiel:
`review_queue_2026-03-06.csv`

### Wochenzusammenfassung
Dateiname:
`weekly_research_summary_YYYY-MM-DD.md`

Beispiel:
`weekly_research_summary_2026-03-06.md`

### Optionales Rohprotokoll
Falls sinnvoll:
`weekly_research_log_YYYY-MM-DD.md`

## Pflichtfelder in der Review-Queue

Jeder neue relevante Treffer soll mindestens diese Felder enthalten:

- `review_id`
- `research_date`
- `candidate_title`
- `author_or_institution`
- `publication_year`
- `region`
- `source_type`
- `link_or_identifier`
- `matched_measure_id`
- `matched_measure_name`
- `matched_existing_study_id`
- `classification`
- `novelty_score`
- `evidence_quality_score`
- `europe_fit_score`
- `kmu_fit_score`
- `eur_quantification_score`
- `implementation_relevance_score`
- `causal_strength_score`
- `overall_priority_score`
- `short_reasoning`
- `key_finding`
- `eur_logic_hint`
- `recommended_action`
- `reviewer_notes`

## Erlaubte Klassifikationen

- `better_evidence`
- `deepening_existing_measure`
- `potential_new_measure`
- `not_new_enough`

## Erlaubte Empfehlungen

- `add_as_better_evidence`
- `add_as_deepening`
- `assess_as_new_measure`
- `monitor_only`
- `discard`
- `manual_review`

## Entscheidungslogik fuer Freigabe durch einen Menschen

Nach jedem Wochenlauf soll ein Mensch die Review-Queue pruefen.

### Freigabeprozess

#### Fall A. Better Evidence
Wenn der Treffer klar besser ist als bestehende Evidenz:
- Freigabe zur Aufnahme in `studies_master.csv`
- Mapping in `measure_study_map.csv` ergaenzen oder aktualisieren

#### Fall B. Deepening Existing Measure
Wenn der Treffer eine bestehende Measure sinnvoll vertieft:
- in `studies_master.csv` aufnehmen
- Mapping als Vertiefung kennzeichnen
- keine neue Measure anlegen

#### Fall C. Potential New Measure
Wenn der Treffer wie eine neue Measure aussieht:
- nicht direkt freigeben
- zuerst fachliche Pruefung
- danach separate Entscheidung:
  - neue Measure anlegen
  - oder als Vertiefung einer bestehenden Measure behandeln

#### Fall D. Not New Enough
- nicht in die KB uebernehmen
- nur dokumentieren, falls fuer spaetere Referenz sinnvoll

## Aktualisierung der KB nach menschlicher Pruefung

Nur nach Freigabe duerfen diese Dateien angepasst werden:

### `studies_master.csv`
Ergaenzen, wenn:
- neue Studie tatsaechlich relevant ist
- Metadaten ausreichend sauber sind
- Dubletten geprueft wurden

### `measure_study_map.csv`
Ergaenzen oder aktualisieren, wenn:
- die Zuordnung zur Measure klar ist
- die Klassifikation klar ist
- die Relation nachvollziehbar dokumentiert ist

### `measures.csv`
Nur anpassen, wenn:
- eine potenzielle neue Measure fachlich bestaetigt wurde
- Handlungshebel, Input, Output und EUR-Logik klar beschreibbar sind

## Mindeststandard fuer hohe Prioritaet

Ein Treffer darf nur dann `overall_priority_score` 4 oder 5 erhalten, wenn mindestens gilt:

- `evidence_quality_score >= 4`
- `kmu_fit_score >= 3`
- `eur_quantification_score >= 3`
- `implementation_relevance_score >= 3`

Wenn diese Bedingungen nicht erfuellt sind, darf der Treffer nicht als hoch priorisiert gelten.

## Umgang mit Unsicherheit

Wenn Informationen fehlen oder unklar sind:
- nichts erfinden
- konservativ klassifizieren
- `unknown`, `unclear` oder `needs_manual_review` verwenden

Wenn die Abgrenzung zwischen `deepening_existing_measure` und `potential_new_measure` unklar ist:
- konservativ als `deepening_existing_measure` einstufen
- zusaetzlich `manual_review` empfehlen

## Umgang mit Dubletten

Vor Aufnahme in die KB immer pruefen:
- existiert dieselbe Studie schon?
- existiert dieselbe Studie in anderer Schreibweise?
- handelt es sich nur um eine Zusammenfassung eines bereits bekannten Originals?

Bei Zweifeln:
- nicht automatisch uebernehmen
- fuer manuelle Pruefung markieren

## Qualitaetssicherung

Vor Abschluss jedes Wochenlaufs pruefen:

1. Wurden alle Pflichtdateien geladen?
2. Wurden die Regeln aus `agent_rules.md` eingehalten?
3. Wurden Dubletten geprueft?
4. Wurde jeder relevante Treffer klassifiziert?
5. Wurde fuer jeden Treffer eine Empfehlung vergeben?
6. Wurde eine Review-Datei erstellt?
7. Wurde eine Wochenzusammenfassung erstellt?
8. Wurde die produktive KB unangetastet gelassen?

## Praktische Empfehlung fuer die erste Betriebsphase

In den ersten 4 bis 8 Wochen den Agenten bewusst konservativ fahren:

- lieber weniger Treffer
- lieber mehr `manual_review`
- lieber keine automatische KB-Aenderung
- Fokus auf Qualitaet der Review-Queue
- Fokus auf Lernschleife: wo klassifiziert der Agent gut, wo stolpert er?

Danach kann die KB weiter geschaerft werden, zum Beispiel durch:
- bessere Such-Taxonomie
- sauberere Study-Metadaten
- staerkere Mapping-Regeln
- definierte Schwellwerte je Themenfeld

## Endzustand

Wenn das Runbook sauber eingehalten wird, entsteht ein kontrollierter Prozess:

1. KB lesen
2. gezielt suchen
3. konservativ klassifizieren
4. Review-Queue erstellen
5. menschlich pruefen
6. nur freigegebene Inhalte in die KB uebernehmen

So bleibt die Knowledge Base sauber und der Agent wird mit der Zeit besser statt chaotischer.
