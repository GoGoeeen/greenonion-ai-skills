---
name: esg-profit-rechner-weekly-research-agent
description: >
  Wöchentlicher Research-Agent für den GreenOnion ESG-Profit-Rechner. Sucht automatisch
  neue Studien, Reports und Meta-Analysen, die als Evidenzbasis für bestehende oder neue
  Maßnahmen im Rechner dienen können. Prüft jeden Fund gegen die Knowledge Base (measures.csv,
  studies_master.csv, measure_study_map.csv, search_taxonomy.csv), klassifiziert ihn,
  bewertet ihn mit 7 Scores und erstellt eine Review-Queue-CSV sowie eine Markdown-Zusammenfassung.
  Verwende diesen Skill IMMER bei Anfragen wie "starte den Wochenlauf", "weekly research run",
  "neue Studien für den ESG-Rechner suchen", "Research-Agent starten", "KB aktualisieren mit neuen Quellen",
  oder "wöchentliche Recherche". Auch triggern wenn Nutzer die Review-Queue befüllen will oder neue
  Evidenz für bestehende Maßnahmen sucht.
---

# ESG Profit-Rechner – Weekly Research Agent

## Zweck

Dieser Skill führt den vollständigen wöchentlichen Research-Lauf durch:
1. Knowledge Base laden und analysieren
2. Suchfelder priorisieren
3. Externe Recherche (Web Search)
4. Treffer gegen KB abgleichen
5. Klassifizieren und bewerten
6. `review_queue_YYYY-MM-DD.csv` erstellen
7. `weekly_research_summary_YYYY-MM-DD.md` erstellen

**Wichtig:** Der Agent schreibt NIEMALS direkt in die produktive KB. Alle Funde kommen in die Review-Queue.

---

## Schritt 1 – KB laden

Lies zuerst diese Dateien (im assets/-Ordner des Skills):

| Datei | Zweck |
|---|---|
| `assets/agent_rules.md` | Bewertungs- und Klassifikationsregeln (ZUERST lesen) |
| `assets/measures.csv` | Bestehende Maßnahmen des Rechners |
| `assets/measure_study_map.csv` | Maßnahmen-Studien-Zuordnung |
| `assets/studies_master.csv` | Bereits bekannte Studien |
| `assets/search_taxonomy.csv` | Suchbegriffe, Synonyme, Ausschlussbegriffe |
| `assets/review_queue_template.csv` | Zielstruktur für neue Treffer |

**Lade sie in genau dieser Reihenfolge:**
1. `agent_rules.md` (Regeln internalisieren)
2. `measures.csv` (Maßnahmenbestand)
3. `measure_study_map.csv` (bestehende Zuordnungen)
4. `studies_master.csv` (bekannte Studien)
5. `search_taxonomy.csv` (Suchlogik)
6. `review_queue_template.csv` (Output-Template)

---

## Schritt 2 – KB analysieren

Nach dem Laden identifiziere:

- **Schwach belegte Measures** (wenige Studien, niedrige confidence)
- **Veraltete Evidenz** (Studien vor 2020 ohne neuere Ergänzung)
- **Fehlender Europa-Bezug** (nur US/globale Studien)
- **Unterrepräsentierte Cluster** (search_cluster mit wenig Mapping)
- **Lücken in der EUR-Quantifizierbarkeit**

Priorisiere diese für die Wochenrecherche.

---

## Schritt 3 – Suchfelder priorisieren

Leite 5–10 priorisierte Suchfelder ab. Verwende für jedes Suchfeld aus `search_taxonomy.csv`:
- `search_query_primary` → erste Suche
- `search_query_secondary` → falls Ergebnisse dünn
- `search_query_exploratory` → falls weiterhin keine starken Treffer
- `exclude_terms` → aktiv ausschließen
- `preferred_source_types` → bevorzugen

**Suchvarianten pro Feld:**
- Maßnahme direkt (DE + EN)
- Wirkhebel / Business Outcome
- Branchenbezug + KMU
- Europa + Zielgröße
- Synonyme aus Taxonomie

---

## Schritt 4 – Externe Recherche

Nutze das `web_search`-Tool für jedes priorisierte Suchfeld. Führe **mindestens 3 Suchen pro priorisiertem Suchfeld** durch (primary, secondary, exploratory).

**Bevorzuge:**
- Peer-reviewed Journals
- Meta-Analysen
- IZA, OECD, Fraunhofer, Eurostat, EIB
- Universitäre Working Papers
- Institutionelle Reports mit klarer Methodik

**Suche NICHT nach (Ausschlussbegriffe aktiv anwenden):**
- Vendor Marketing ohne Datenbasis
- Generische ESG-Artikel ohne Wirklogik
- Rein regulatorische Übersichten
- Blog-Posts ohne Evidenz

---

## Schritt 5 – Treffer prüfen (KB-Abgleich)

Für **jeden** relevanten Treffer zwingend prüfen:

1. Ist die Studie bereits in `studies_master.csv`? → Dublette überspringen
2. Passt sie zu einer Measure aus `measures.csv`?
3. Ist der Wirkmechanismus schon in `measure_study_map.csv` abgedeckt?
4. Liefert sie nur Bestätigung des Bekannten?
5. Liefert sie methodisch stärkere / aktuellere Evidenz?
6. Liefert sie neue operative Tiefe?
7. Könnte sie eine neue eigenständige Maßnahme begründen?

---

## Schritt 6 – Klassifizieren

Ordne jeden Treffer **genau einer** dieser Klassen zu:

### `better_evidence`
- Maßnahme existiert bereits
- Wirkmechanismus bekannt
- Neue Quelle ist methodisch besser, neuer, europäischer oder KMU-relevanter

### `deepening_existing_measure`
- Maßnahme existiert bereits
- Quelle liefert neue Tiefe (Branche, KPI, Operationalisierung)
- Kein eigenständiger neuer Maßnahmenblock

### `potential_new_measure`
**Nur wenn ALLE 3 gelten:**
- Eigenständiger, klar benennbarer Handlungshebel
- Eigenständiger wirtschaftlicher Effekt modellierbar
- Nicht nur Untervariante einer bestehenden Maßnahme

**Zusatztest (mindestens 3 von 4 mit Ja):**
1. Eigenständiger Handlungshebel?
2. Eigenständiger Nutzer-Input realistisch?
3. Separater wirtschaftlicher Output / trennbare Zielgröße?
4. Sinnvoll als eigener Maßnahmenblock darstellbar?

**Wenn Abgrenzung zu `deepening_existing_measure` unklar:** → Konservativ als `deepening_existing_measure` klassifizieren UND `manual_review` empfehlen.

### `not_new_enough`
- Nur thematisch ähnlich
- Keine neue wirtschaftliche Logik
- Keine bessere Evidenz

---

## Schritt 7 – Bewerten (7 Scores, Skala 1–5)

| Score | 1 | 3 | 5 |
|---|---|---|---|
| `novelty_score` | Nichts Neues | Spürbare Ergänzung | Klar neue Logik |
| `evidence_quality_score` | Schwach/unklar | Brauchbar | Peer-reviewed, stark |
| `europe_fit_score` | Kaum übertragbar | Plausibel | Direkter EU/DACH-Bezug |
| `kmu_fit_score` | Nur Großkonzern | Teilweise übertragbar | Klar für KMU |
| `eur_quantification_score` | Kaum monetarisierbar | Indirekt | Klarer EUR-Hebel |
| `implementation_relevance_score` | Zu abstrakt | Grundsätzlich brauchbar | Rechnerlogik direkt |
| `causal_strength_score` | Bloße Korrelation | Wahrscheinlich kausal | Gut belegte Kausalität |

### `overall_priority_score` (gewichtete Gesamtbewertung)

**Pflicht-Mindeststandard für Score 4 oder 5:**
- `evidence_quality_score >= 4`
- `kmu_fit_score >= 3`
- `eur_quantification_score >= 3`
- `implementation_relevance_score >= 3`

Wenn diese Bedingungen NICHT erfüllt: `overall_priority_score` maximal 3, egal wie interessant die Studie erscheint.

---

## Schritt 8 – Review-Queue befüllen

Erstelle `review_queue_YYYY-MM-DD.csv` auf Basis von `review_queue_template.csv`.

**Pflichtfelder pro Eintrag:**

```
review_id, search_run_date, measure_id, measure_name, candidate_study_title,
author_or_institution, publication_year, region, country_if_specific,
source_type, peer_reviewed, europe_relevant, kmu_relevant, eur_quantifiable,
matched_existing_study_id, matched_existing_study_title, match_confidence,
novelty_classification, relation_type, economic_effect_type,
key_metric_or_finding, short_rationale, source_url_or_doi, source_file_path,
review_status, reviewer_notes, recommended_action, created_by_agent_version
```

**Erlaubte `recommended_action`-Werte:**
- `add_as_better_evidence`
- `add_as_deepening`
- `assess_as_new_measure`
- `monitor_only`
- `discard`
- `manual_review`

**Bei Unsicherheit:** Nutze `unclear`, `unknown`, `needs_manual_review` – erfinde KEINE Metadaten.

---

## Schritt 9 – Wochenzusammenfassung

Erstelle `weekly_research_summary_YYYY-MM-DD.md` mit:

```markdown
# Weekly Research Summary – YYYY-MM-DD

## 1. Executive Summary
- Gesuchte Themenfelder: X
- Gesichtete Quellen: X
- Relevante Treffer: X
- better_evidence: X
- deepening_existing_measure: X
- potential_new_measure: X
- not_new_enough: X

## 2. Top 5 Kandidaten
[Für jeden: Titel | Klassifikation | Measure | Warum relevant | Empfehlung]

## 3. Mögliche neue Maßnahmen
[Nur echte potential_new_measure Kandidaten]

## 4. Schwächen und Unsicherheiten
[Unklare Quellen, fehlende Europa-Daten, schwache Monetarisierung, fragliche Kausalität]

## 5. Empfohlene nächste Schritte
[Priorisierte Aktionen für manuelle Review]
```

---

## Qualitätssicherung vor Abschluss

Vor Abgabe prüfen:
- [ ] Alle 6 KB-Dateien geladen?
- [ ] Regeln aus `agent_rules.md` eingehalten?
- [ ] Dubletten gegen `studies_master.csv` geprüft?
- [ ] Jeder Treffer klassifiziert?
- [ ] Jeder Treffer hat `recommended_action`?
- [ ] Mindeststandard für `overall_priority_score` eingehalten?
- [ ] Review-Queue CSV erstellt?
- [ ] Wochenzusammenfassung MD erstellt?
- [ ] Produktive KB unverändert?

---

## Output-Dateinamen

```
review_queue_YYYY-MM-DD.csv
weekly_research_summary_YYYY-MM-DD.md
```

Beispiel für Lauf am 2026-03-06:
```
review_queue_2026-03-06.csv
weekly_research_summary_2026-03-06.md
```

---

## Guardrails (absolut, keine Ausnahmen)

- Erfinde keine Studien oder Metadaten
- Unterstelle keine Kausalität wenn nur Korrelation belegt
- Klassifiziere konservativ, lieber `not_new_enough` als falsch-positiv
- Schreibe NIEMALS direkt in `studies_master.csv`, `measure_study_map.csv` oder `measures.csv`
- Wenige, starke Treffer > viele schwache Treffer (Ziel: 10–20 pro Lauf)
- Wenn ein Treffer keinen klaren EUR-Hebel hat: `overall_priority_score` ≤ 3
