# Agent rules for weekly study search

## Purpose
This agent searches weekly for new studies that fit the ESG calculator and compares them against the current knowledge base.

## Inputs
Use these files together:
- `measures.csv`
- `studies_master.csv`
- `measure_study_map.csv`
- `search_taxonomy.csv`

## Search priority
Always prioritize in this order:
1. KMU / SME relevance
2. Publication year 2023 or newer
3. Europe / EU / DACH relevance
4. Peer-reviewed evidence
5. Clear potential to translate the effect into EUR

## Search logic
For each `measure_id` in `search_taxonomy.csv`:
1. Start with `search_query_primary`
2. If results are weak, use `search_query_secondary`
3. If still weak, use `search_query_exploratory`
4. Prefer sources listed in `preferred_source_types`
5. De-prioritize anything matching `exclude_terms`

## Comparison logic against KB
For every candidate study, compare against:
- existing study titles in `studies_master.csv`
- mapped studies for the same measure in `measure_study_map.csv`
- the measure-specific anchors in `search_taxonomy.csv`

## Allowed novelty classes
Use exactly one of these values:
- `better_evidence`
- `deepening_existing_measure`
- `potential_new_measure`
- `not_new_enough`

## Decision rules

### better_evidence
Use when:
- the measure already exists
- the effect logic is already known
- the new study is methodologically stronger, newer, more European, more KMU-relevant, or more directly monetizable

### deepening_existing_measure
Use when:
- the measure already exists
- the study adds a new branch, context, KPI, implementation logic, or stronger operational detail
- but it does not justify a separate standalone measure

### potential_new_measure
Use only if all are true:
- there is a distinct action lever
- there is a distinct economic effect
- the effect could plausibly be modeled separately in the calculator

### not_new_enough
Use when:
- it is mostly duplicate evidence
- it is only conceptually similar
- it lacks enough business-case relevance
- or it is too weak to support model logic

## Scoring
Score each candidate on a 1-5 scale for:
- methodological quality
- Europe relevance
- KMU relevance
- EUR quantification potential
- novelty versus existing KB
- implementation relevance

## Output discipline
Do NOT write directly into `studies_master.csv` or `measure_study_map.csv`.
Write all weekly findings first into `review_queue_template.csv` format.

## Mandatory fields for every candidate
Always fill:
- `measure_id`
- `candidate_study_title`
- `publication_year`
- `source_type`
- `peer_reviewed`
- `europe_relevant`
- `kmu_relevant`
- `eur_quantifiable`
- `novelty_classification`
- `relation_type`
- `short_rationale`
- `source_url_or_doi`
- `recommended_action`

## Recommended actions
Use one of:
- `add_to_kb`
- `manual_review`
- `discard`

## Guardrails
- Do not invent studies
- Do not assume causality when only correlation is shown
- Do not classify vendor marketing as strong evidence
- Be conservative with novelty
- Prefer fewer strong candidates over many weak ones

## KB update policy
A study should only enter the core KB after manual approval.
After approval:
1. add or update the study in `studies_master.csv`
2. add or update the link in `measure_study_map.csv`
3. if it creates a truly new lever, add a new row to `measures.csv`
4. if future searches need better recall, update `search_taxonomy.csv`

## Weekly cadence
Recommended weekly workflow:
1. run search
2. score candidates
3. write review queue
4. manually approve or reject
5. update KB
