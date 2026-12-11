# Migration der GreenOnion-Skills

Stand 11. Dezember 2026. Ausgangspunkt war `main` im Repo `GoGoeeen/greenonion-ai-skills`, Commit `5da1cf5`. Der Migrationsbranch enthält 34 kanonische Skills. Die Quellen ergeben 28 eigenständige und 9 eingebettete Skill-Dateien in OneDrive sowie 13 bisherige Repo-Agenten. Die 37 OneDrive-Dateien ergeben 32 verschiedene Quellnamen. Jeder Quellname ist unten einem Zielpfad zugeordnet.

## Namensabgleich

Die eingebetteten Sustainability-Skills wurden einzeln inventarisiert. Gleichnamige Fassungen wurden bei identischem Inhalt einmal übernommen. Bei Abweichungen wurde die neuere Fassung gewählt. Für Repo-Dateien wurden Versionsangaben und Git-Historie herangezogen, für OneDrive die Änderungszeiten und vorhandene Versionsangaben.

| Quellname | Quelle | Skill im Repo | Ergebnis |
| --- | --- | --- | --- |
| `2-kontaktaufnahme-fr-lead-barrierefreiheit-scan` | OneDrive | [2-kontaktaufnahme-fr-lead-barrierefreiheit-scan](skills/2-kontaktaufnahme-fr-lead-barrierefreiheit-scan/SKILL.md) | Übernommen |
| `aeo-content-optimizer` | OneDrive | [aeo-content-optimizer](skills/aeo-content-optimizer/SKILL.md) | Übernommen |
| `bafg-outreach-generator` | OneDrive | [bafg-outreach-generator](skills/bafg-outreach-generator/SKILL.md) | Übernommen |
| `buchhaltung-monatsabgleich` | OneDrive | [buchhaltung-monatsabgleich](skills/buchhaltung-monatsabgleich/SKILL.md) | Übernommen |
| `competitive-intelligence-monitor` | OneDrive | [competitive-intelligence-monitor](skills/competitive-intelligence-monitor/SKILL.md) | Übernommen |
| `email-stil-martin` | OneDrive | [email-writer-martin](skills/email-writer-martin/SKILL.md) | Konsolidiert |
| `entity-anlegen` | OneDrive | [entity-anlegen](skills/entity-anlegen/SKILL.md) | Übernommen |
| `esg-profit-rechner-weekly-research-agent` | OneDrive | [esg-profit-rechner-weekly-research-agent](skills/esg-profit-rechner-weekly-research-agent/SKILL.md) | Übernommen |
| `fireflies-greenonion-protokoll` | OneDrive | [fireflies-greenonion-protokoll](skills/fireflies-greenonion-protokoll/SKILL.md) | Übernommen |
| `greenonion-corporate-identity` | OneDrive | [greenonion-corporate-identity](skills/greenonion-corporate-identity/SKILL.md) | Übernommen |
| `greenonion-sustainability-orchestrator` | Sustainability-Plugin | [greenonion-sustainability-orchestrator](skills/greenonion-sustainability-orchestrator/SKILL.md) | Übernommen |
| `iris-analyse` | Sustainability-Plugin | [iris-analyse](skills/iris-analyse/SKILL.md) | Übernommen |
| `iris-datenaufbereitung` | Sustainability-Plugin | [iris-datenaufbereitung](skills/iris-datenaufbereitung/SKILL.md) | Übernommen |
| `iris-docx` | Sustainability-Plugin | [iris-docx](skills/iris-docx/SKILL.md) | Übernommen |
| `kmu-digital-barrierefreiheit` | OneDrive | [kmu-digital-barrierefreiheit](skills/kmu-digital-barrierefreiheit/SKILL.md) | Übernommen |
| `leadgen-daily-batch` | OneDrive | [leadgen-daily-batch](skills/leadgen-daily-batch/SKILL.md) | Übernommen |
| `linkedin-content-mining` | OneDrive | [linkedin-content-mining](skills/linkedin-content-mining/SKILL.md) | Übernommen |
| `linkedin-post-generator-martin` | OneDrive | [linkedin-post-generator-martin](skills/linkedin-post-generator-martin/SKILL.md) | Übernommen |
| `llm-council` | OneDrive | [llm-council](skills/llm-council/SKILL.md) | Übernommen |
| `nachhaltigkeitsbericht-vsme-docx` | OneDrive | [nachhaltigkeitsbericht-vsme-docx](skills/nachhaltigkeitsbericht-vsme-docx/SKILL.md) | Übernommen |
| `nachhaltigkeitsbericht-vsme-docx` | Sustainability-Plugin | [nachhaltigkeitsbericht-vsme-docx](skills/nachhaltigkeitsbericht-vsme-docx/SKILL.md) | Mit Einzel-Skill abgeglichen |
| `nachhaltigkeitsbericht-vsme-input` | OneDrive | [nachhaltigkeitsbericht-vsme-input](skills/nachhaltigkeitsbericht-vsme-input/SKILL.md) | Übernommen |
| `nachhaltigkeitsbericht-vsme-input` | Sustainability-Plugin | [nachhaltigkeitsbericht-vsme-input](skills/nachhaltigkeitsbericht-vsme-input/SKILL.md) | Mit Einzel-Skill abgeglichen |
| `nachhaltigkeitsbericht-vsme-kapitel` | OneDrive | [nachhaltigkeitsbericht-vsme-kapitel](skills/nachhaltigkeitsbericht-vsme-kapitel/SKILL.md) | Übernommen |
| `nachhaltigkeitsbericht-vsme-kapitel` | Sustainability-Plugin | [nachhaltigkeitsbericht-vsme-kapitel](skills/nachhaltigkeitsbericht-vsme-kapitel/SKILL.md) | Mit Einzel-Skill abgeglichen |
| `northdata-outreach` | OneDrive | [northdata-outreach](skills/northdata-outreach/SKILL.md) | Übernommen |
| `quellencheck-vsme-bericht` | OneDrive | [quellencheck-vsme-bericht](skills/quellencheck-vsme-bericht/SKILL.md) | Übernommen |
| `schema-markup-generator` | OneDrive | [schema-markup-generator](skills/schema-markup-generator/SKILL.md) | Übernommen |
| `seo-content-brief-writer` | OneDrive | [seo-content-brief-writer](skills/seo-content-brief-writer/SKILL.md) | Übernommen |
| `strategiepapier-update` | OneDrive | [strategiepapier-update](skills/strategiepapier-update/SKILL.md) | Übernommen |
| `task-observer` | OneDrive | [task-observer](skills/task-observer/SKILL.md) | Übernommen |
| `vsme-experte` | OneDrive | [vsme-experte](skills/vsme-experte/SKILL.md) | Übernommen |
| `vsme-experte` | Sustainability-Plugin | [vsme-experte](skills/vsme-experte/SKILL.md) | Mit Einzel-Skill abgeglichen |
| `wcag-conversion-planner` | OneDrive | [wcag-conversion-planner](skills/wcag-conversion-planner/SKILL.md) | Übernommen |
| `wchentliches-update-strategiepapier` | OneDrive | [strategiepapier-update](skills/strategiepapier-update/SKILL.md) | Konsolidiert |
| `wesentlichkeitsanalyse` | OneDrive | [wesentlichkeitsanalyse](skills/wesentlichkeitsanalyse/SKILL.md) | Übernommen |
| `wesentlichkeitsanalyse` | Sustainability-Plugin | [wesentlichkeitsanalyse](skills/wesentlichkeitsanalyse/SKILL.md) | Mit Einzel-Skill abgeglichen |

### Bisherige Repo-Agenten

| Agent | Kanonischer Skill |
| --- | --- |
| `bafg-outreach-generator` | [bafg-outreach-generator](skills/bafg-outreach-generator/SKILL.md) |
| `competitive-intelligence-monitor` | [competitive-intelligence-monitor](skills/competitive-intelligence-monitor/SKILL.md) |
| `email-draft` | [email-writer-martin](skills/email-writer-martin/SKILL.md) |
| `email-writer-martin` | [email-writer-martin](skills/email-writer-martin/SKILL.md) |
| `greenonion-corporate-identity` | [greenonion-corporate-identity](skills/greenonion-corporate-identity/SKILL.md) |
| `kreditkarten-abgleich` | [buchhaltung-monatsabgleich](skills/buchhaltung-monatsabgleich/SKILL.md) |
| `linkedin-post-generator` | [linkedin-post-generator-martin](skills/linkedin-post-generator-martin/SKILL.md) |
| `newsletter-generator-kunden` | [newsletter-generator](skills/newsletter-generator/SKILL.md) |
| `newsletter-generator-partner` | [newsletter-generator](skills/newsletter-generator/SKILL.md) |
| `partner-lead-research` | [partner-lead-research](skills/partner-lead-research/SKILL.md) |
| `partner-lead-research-esg` | [partner-lead-research](skills/partner-lead-research/SKILL.md) |
| `strategiepapier-update` | [strategiepapier-update](skills/strategiepapier-update/SKILL.md) |
| `task-router` | [task-router](skills/task-router/SKILL.md) |

`evergreen.md` befindet sich je Skill unter `references/evergreen.md`. Bei mehreren bisherigen Agenten verweist diese Datei auf die Fassungen unter `references/<agent>/evergreen.md`. Der bisherige Agent `email-draft` hatte keine Evergreen-Datei.

## Dubletten und Versionsentscheidungen

Die Diffs zeigen jeweils die bereinigten Quellen. Beim Newsletter-Vergleich steht die Kundenfassung links und die Partnerfassung rechts. Für OneDrive-Vorfassungen, die bisher nicht in Git standen, enthält der erste Migrationscommit eine bereinigte Momentaufnahme. Die laufende Fassung steht im endgültigen Layout. Ein Merge-Commit erhält beide Migrationscommits auf `main`.

| Vergleich | Entscheidung und erhaltener Inhalt | Zeilenvergleich |
| --- | --- | --- |
| Partnerrecherche allgemein und ESG | Die ESG-Fassung dokumentiert die Version 2.2 vom 8. Juni 2026. Pflichtfelder, Modulzuordnung, Confidence-Kriterien und Self-Check bleiben erhalten. Die allgemeine Fassung bleibt für branchenoffene Recherche inklusive kompaktem Report und Quellenstandard anwendbar. | [Diff](migration-diffs/partner-lead-research.diff) |
| Mail-Stil und Mail-Writer | Der Writer vom 29. Mai 2026 bestimmt Register und Varianten. Die Stilfassung vom 27. Mai 2026 ergänzt Betreff-, Einstiegs- und Lesetest, Korrekturen und Mehrwertprüfung. Echte Mailbeispiele wurden durch fiktive Beispiele ersetzt. | [Diff](migration-diffs/email-stil-und-writer.diff) |
| Mail-Writer und Entwurfsworkflow | Der Entwurfsworkflow vom 6. Juli 2026 ist bei Widersprüchen maßgeblich. Er ergänzt die Quellenhierarchie, den Umgang mit offenen Fakten, die Freigabe und Angebotsbezüge. Register, CTA und Outreach des Writers bleiben als Detailregeln erhalten. | [Diff](migration-diffs/email-writer-und-draft.diff) |
| Mail-Stil und Entwurfsworkflow | Der Entwurfsworkflow ist jünger. Der Lesetest und die Variationslogik bleiben anwendbar, soweit sie mit dem Entwurfsworkflow und Martins aktuellen Vorgaben zusammenpassen. | [Diff](migration-diffs/email-stil-und-draft.diff) |
| Newsletter für Kunden und Partner | Beide Fassungen tragen den 28. Mai 2026. Zwei Zielgruppenprofile erhalten ihre eigene Struktur, Sprache und CTA-Regeln. Der gemeinsame Einstieg wählt nach Publikum. | [Diff](migration-diffs/newsletter-kunden-partner.diff) |
| Kreditkarte und Monatsbuchhaltung | Die OneDrive-Fassung vom 30. Juli 2026 steuert den kombinierten Monatsabgleich und die Outlook-Suche. Die Kreditkartenregeln vom 28. Mai 2026 ergänzen Excel-Aufbau, Händlerfälle, Idempotenz und technische Ausgabe. Private Kontodaten und konkrete interne System-IDs wurden ersetzt. | [Diff](migration-diffs/buchhaltung.diff) |
| Wöchentliches Update und Strategiepapier | Der kurze Alias vom 27. April 2026 nennt Vertrieb, operatives Geschäft und Cashflow. Die detaillierte Fassung vom 26. Juli 2026 deckt diese Punkte ab und ergänzt Evidenz, Stoppsignale und die sieben Pflichtfragen. | [Diff](migration-diffs/strategie-alias.diff) |
| Strategiepapier in Git und OneDrive | Die jüngere OneDrive-Fassung ergänzt den Evidenzcheck, Vorbefunde, Stoppsignale und den Umgang mit nicht verfügbaren Quellen. Die Repo-Vorfassung bleibt in der vorhandenen Git-Historie. | [Diff](migration-diffs/strategie-repo.diff) |
| LinkedIn in OneDrive und Git | Die Repo-Fassung vom 4. September 2026 löst die OneDrive-Fassung vom 26. Juli 2026 ab. Die September-Fassung ersetzt die ältere Positionierung und setzt auf belegte eigene Vorgänge. | [Diff](migration-diffs/linkedin.diff) |
| Wesentlichkeitsanalyse als Plugin und Einzel-Skill | Die eigenständige Fassung vom 27. Mai 2026 ist gegenüber der Plugin-Fassung vom 23. März 2026 maßgeblich. Beide Fassungen und die abweichenden Scoring-Kriterien bleiben nachvollziehbar. Die lokale Office-Arbeitsmappe wird als Eingabe dokumentiert. | [Diff](migration-diffs/wesentlichkeitsanalyse.diff) |

## Ausgeschlossene Standard-Skills

`docx`, `pdf`, `pptx`, `xlsx`, `canvas-design`, `doc-coauthoring`, `skill-creator`, `web-artifacts-builder`, `schedule`, `setup-cowork`, `handoff`, `consolidate-memory`, `mcp-builder`

## Lose Dateien und Sonderordner zur Entscheidung

- Sieben n8n-Dateien: `n8n-code-javascript.skill`, `n8n-code-python.skill`, `n8n-expression-syntax.skill`, `n8n-mcp-tools-expert.skill`, `n8n-node-configuration.skill`, `n8n-validation-expert.skill`, `n8n-workflow-patterns.skill`.
- Futurist: `Futurist/futurist.skill`.
- Weitere lose Dateien: `.placeholder`, `.write_test`, `buchhaltung-monthly-close_skill_v0.1.md`, `nachhaltigkeitsbericht-vsme-input.zip`.
- `greenonion-ci/` ist leer. Der belegte Skill liegt unter `greenonion-corporate-identity`.
- `_Meta/` enthält die alte Inventur und Skill-Beobachtungen. Die Sammlung bleibt im Altbestand. An die Stelle des alten Index tritt die neue README.
- Die Plugin-Hülle `greenonion-sustainability-plugin/` enthält Installationsmetadaten. Ihre neun Skill-Einträge sind oben erfasst. Eine neue Plugin-Veröffentlichung gehört zu einem eigenen Auftrag.

### Inhalt von _Bundles

- `_Bundles/.placeholder`
- `_Bundles/Nachhaltigkeits-Skills.zip`
- `_Bundles/Nachhaltigkeits-Skills_Export/nachhaltigkeitsbericht-vsme-docx.zip`
- `_Bundles/Nachhaltigkeits-Skills_Export/nachhaltigkeitsbericht-vsme-input.zip`
- `_Bundles/Nachhaltigkeits-Skills_Export/nachhaltigkeitsbericht-vsme-kapitel.zip`
- `_Bundles/Nachhaltigkeits-Skills_Export/quellencheck-vsme-bericht.zip`
- `_Bundles/Nachhaltigkeits-Skills_Export/vsme-experte.zip`
- `_Bundles/Nachhaltigkeits-Skills_Export/wesentlichkeitsanalyse.zip`
- `_Bundles/bafg-outreach-generator-v2.skill`
- `_Bundles/bafg-outreach-generator.skill`
- `_Bundles/competitive-intelligence-monitor.skill`
- `_Bundles/frontend-design.plugin`
- `_Bundles/greenonion-ci-OLD-standalone.md`
- `_Bundles/greenonion-ci-old-logo-pngs/Asset 11-8.png`
- `_Bundles/greenonion-ci-old-logo-pngs/Asset 12-8.png`
- `_Bundles/greenonion-ci-old-logo-pngs/Briefvorlage_GO.docx`
- `_Bundles/greenonion-ci-old-logo-pngs/IRIS_Präsentation_0,3.pptx`
- `_Bundles/greenonion-ci-old-logo-pngs/Nur_Zwiebel_quadratisch.png`
- `_Bundles/greenonion-ci-old-logo-pngs/email-signatur.html`
- `_Bundles/greenonion-sustainability.plugin`
- `_Bundles/kmu-digital-barrierefreiheit.zip`
- `_Bundles/linkedin-post-generator-martin.skill`
- `_Bundles/vsme-experte.skill`

## Prüfung vor der Veröffentlichung

Die neuen Texte, Skripte, bereinigten Vorfassungen und Diffs wurden auf API-Schlüssel, Zugangsdaten, konkrete System-IDs, Bankdaten und Kundendaten geprüft. Interne Werte wurden in lokale Konfigurationsverweise überführt. Eine echte Kundenreferenz wurde durch ein neutrales Schema und echte Mailauszüge wurden durch fiktive Beispiele ersetzt. Die bereits vorhandenen Commits bleiben unverändert in der Git-Historie.

| Skill | Lokal benötigte oder ausgeschlossene Datei | Grund |
| --- | --- | --- |
| `fireflies-greenonion-protokoll` | `assets/Gilroy-Black.ttf` | Lizenz für öffentliche Weitergabe ungeprüft |
| `fireflies-greenonion-protokoll` | `assets/Gilroy-Bold.ttf` | Lizenz für öffentliche Weitergabe ungeprüft |
| `fireflies-greenonion-protokoll` | `assets/Gilroy-Regular.ttf` | Lizenz für öffentliche Weitergabe ungeprüft |
| `greenonion-corporate-identity` | `assets/Gilroy-Black.ttf` | Lizenz für öffentliche Weitergabe ungeprüft |
| `greenonion-corporate-identity` | `assets/Gilroy-Bold.ttf` | Lizenz für öffentliche Weitergabe ungeprüft |
| `greenonion-corporate-identity` | `assets/Gilroy-Regular.ttf` | Lizenz für öffentliche Weitergabe ungeprüft |
| `greenonion-corporate-identity` | `templates/Briefvorlage_GO.docx` | Lokale Office-Datei mit internen Daten oder Metadaten |
| `greenonion-corporate-identity` | `templates/IRIS_Praesentation_0-3.pptx` | Lokale Office-Datei mit internen Daten oder Metadaten |
| `kmu-digital-barrierefreiheit` | ursprüngliche Kundenreferenz | Kundendaten, ersetzt durch anonymes Referenzschema |
| `leadgen-daily-batch` | `_LeadGen_Master.xlsx` | Lokale Office-Datei mit internen Daten oder Metadaten |
| `vsme-experte` | `references/efrag_mapping_digital_platforms.pdf` | Externe Publikation, Bezugsquelle dokumentiert |
| `vsme-experte` | `references/esg_fragen_kompass_oekb.md` | Externe Publikation, Bezugsquelle dokumentiert |
| `vsme-experte` | `references/vsme_disclosures_basic_comprehensive.xlsx` | Lokale Office-Datei mit internen Daten oder Metadaten |
| `vsme-experte` | `references/vsme_standard_de.pdf` | Externe Publikation, Bezugsquelle dokumentiert |
| `wesentlichkeitsanalyse` | `assets/1. Wesentlichkeitsanalyse GO improved.xlsx` | Lokale Office-Datei mit internen Daten oder Metadaten |

## Offene Fragen und Übergang

- **Agentenzuordnung.** Die im Auftrag erwähnte Tabelle lag in den verfügbaren Quellen nicht vor. Die README übernimmt belegte Repo-Zuordnungen und kennzeichnet die übrigen als offen.
- **Lose Dateien.** Discovery, Freigabe und mögliche spätere Migration der oben genannten Inhalte liegen bei Martin.
- **Aktive Aufrufer.** Die Repo-Dokumentation verwendet die neuen Pfade. Vor Nutzung müssen externe Aufrufer, die bisher `agents/<name>/skill.md` erwarten, die Zuordnung aus diesem Bericht berücksichtigen. Airtable bleibt unverändert. Welche externen Aufrufer derzeit aktiv sind, wurde nicht geprüft.
- **Operative Freigabe.** Regeln zu konkreten Förderprogrammen, Stichtagen, Preisen und Marktangeboten wurden als vorhandener Skill-Stand übernommen. Vor Anwendung ist die Aktualität anhand der zuständigen Quellen zu prüfen. Dokumentierte Konnektor-Abläufe erhalten keine Live-Freigabe durch diesen PR.
- **Lokale Anlagen.** Die als lokal gekennzeichneten Vorlagen und lizenzierten Schriften werden bei Bedarf vom berechtigten Anwender bereitgestellt. Dateien mit Kundendaten verbleiben in der freigegebenen Ablage.
- **Archivierung.** OneDrive-Skills und `C:/Dev/tmp` werden erst nach Martins Merge und dem verifizierten Stand auf GitHub verschoben.
