# Nachtrag zur Skill-Migration

Prüfstand 11. Dezember 2026. Ausgangspunkt ist `main` nach PR #1, Commit `8726ca0`. Der Branch `skills-nachtrag` ergänzt zwei Skills samt Index. Die Prüfung des Altverlaufs und der Aufrufer war lesend. Die beobachteten Pfade sind Diagnose und Grundlage für die nächste Änderung.

## 1. Fehlende Skills

| Gesuchter Skill | Ergebnis | Fundort und Umfang |
| --- | --- | --- |
| `vsme-qualitaetscheck` | [Nachgetragen](skills/vsme-qualitaetscheck/SKILL.md) | `_System/_to_delete/Skills_2026-12-11/_Bundles/greenonion-sustainability.plugin`, Eintrag `skills/vsme-qualitaetscheck/`. Der Nachtrag enthält `SKILL.md` sowie die beiden Referenzen `pruef-dimensionen.md` und `industrie-benchmarks.md`. Prüfmatrix und Vergleichswerte sind als archivierter Stand gekennzeichnet. |
| `interaktives-angebot` | [Nachgetragen](skills/interaktives-angebot/SKILL.md) | Lokale Claude-Skill- und Plugin-Installation unter dem Namen `greenonion-interaktives-angebot`. Die installierten Fassungen und die ältere lokale Kopie waren bytegleich. Die Repo-Fassung verwendet den vereinbarten Namen, ein fiktives Kundenbeispiel und den Repo-Verweis auf die Corporate Identity. Veröffentlichungsfreigabe und getrennte Übergabe des Angebotskennworts sind im Ablauf festgehalten. |
| `file-operator` | In den geprüften Quellen nicht vorhanden | Airtable enthält einen Agenten mit dem Altpfad `agents/file-operator/skill.md`. Eine zugehörige Skill-Datei war im OneDrive-Archiv, den erreichbaren lokalen Skill- und Plugin-Ordnern, ergänzenden lokalen Ablagen und der Git-Historie des Zielrepos nicht auffindbar. |

Die Suche umfasste auch die 24 ZIP-, Skill- und Plugin-Pakete im OneDrive-Archiv. Lokale Befunde beziehen sich auf den erreichbaren Windows-Rechner. Die neuen Dateien und der Bericht wurden vor dem Commit auf Zugangsdaten, konkrete Kundendaten und interne Kennungen geprüft.

## 2. API-Schlüssel im Altverlauf

| Merkmal | Befund |
| --- | --- |
| Repo-Sichtbarkeit | **Öffentlich**, anhand der GitHub-Repo-Metadaten bestätigt |
| Datei | `agents/bafg-outreach-generator/skill.md`, Zeile 28 im Alt-Commit |
| Einführender Commit | `b9151abb5f0c49a16333c3f19ff0e52dc4a45bd0` vom 31. Mai 2026, weiterhin in der Historie von `main` |
| Dienst | Interne Report-Link-API auf `flow.greenonion.services`, Endpoint `/api/internal/report-link` |
| Konfigurationsname | `INTERNAL_API_SECRET` |
| Status | Konfigurationsverweis im migrierten Skill. Gültigkeit des historischen Werts ungeprüft. Rotation durch Martin beim Dienst. |

## 3. Verweise auf alte Skill-Pfade

### Airtable

Die Schemas von 57 Tabellen in elf erreichbaren Bases wurden auf `GitHub_Skill_Path` geprüft. Das Feld steht in **AI-OS → Agents**. Alle 14 Datensätze wurden gelesen. Die Tabelle zeigt den gespeicherten Wert, einschließlich der Kurzformen, aus denen bisherige Workflows den alten Pfad zusammensetzen.

| Ort in AI-OS → Agents | Alter Feldwert | Neuer Pfad |
| --- | --- | --- |
| email-writer-martin | `email-writer-martin` | `skills/email-writer-martin/SKILL.md` |
| kreditkarten-abgleich | `kreditkarten-abgleich` | `skills/buchhaltung-monatsabgleich/SKILL.md` |
| Newsletter-generator Partner | `newsletter-generator-partner` | `skills/newsletter-generator/SKILL.md` |
| competitive-intelligence-monitor | `agents/competitive-intelligence-monitor` | `skills/competitive-intelligence-monitor/SKILL.md` |
| strategiepapier-update | `agents/strategiepapier-update` | `skills/strategiepapier-update/SKILL.md` |
| Newsletter-generator Kunden | `newsletter-generator-kunden` | `skills/newsletter-generator/SKILL.md` |
| bafg-outreach-generator | `agents/bafg-outreach-generator` | `skills/bafg-outreach-generator/SKILL.md` |
| Partner-Lead-Research-ESG | `partner-lead-research-esg` | `skills/partner-lead-research/SKILL.md` |
| Partner-Lead-Research | `partner-lead-research` | `skills/partner-lead-research/SKILL.md` |
| file-operator | `agents/file-operator/skill.md` | Kein Skill im Zielrepo (keine Quelldatei gefunden) |
| outreach-orchestrator | `outreach-orchestrator` | Kein Skill im Zielrepo (kein gleichnamiger Skill im Repo) |
| Email-Draft-Agent | `email-draft` | `skills/email-writer-martin/SKILL.md` |
| task-router | `task-router` | `skills/task-router/SKILL.md` |
| LinkedIn-post-generator | `linkedin-post-generator` | `skills/linkedin-post-generator-martin/SKILL.md` |

Die derzeitigen n8n-Ausdrücke setzen Präfix und Dateiname selbst hinzu. Die neuen vollständigen Repo-Pfade setzen voraus, dass die Aufrufer sie entsprechend verarbeiten. Bei den drei Ordnerwerten mit `agents/` und beim bereits vollständigen `file-operator`-Pfad würde unverändertes Voranstellen von `agents/` den Präfix verdoppeln.

### n8n

Geprüft wurden **118 Workflows** der verbundenen Instanz. 93 Definitionen waren über MCP lesbar. Die 25 dort ausgeblendeten inaktiven Definitionen wurden über den JSON-Export der Oberfläche ergänzt und anhand ihrer Workflow-IDs abgeglichen. Die 55 aktiven Workflows wurden einschließlich ihres veröffentlichten Stands geprüft. Vier Workflows enthalten zehn einschlägige Stellen.

| Ort | Zustand | Alter Pfad | Neuer Pfad |
| --- | --- | --- | --- |
| AI Desk Improvement Workflow V1 / GitHub: SHA der aktuellen skill.md holen / parameters.url | Aktiv | `agents/{{ $json.github_skill_path }}/skill.md` | `skills/<kanonischer-name>/SKILL.md` |
| AI Desk Improvement Workflow V1 / GitHub: SHA für Approve holen / parameters.url | Aktiv | `agents/{{ $json.GitHub_Skill_Path \|\| $json.fields?.GitHub_Skill_Path }}/skill.md` | `skills/<kanonischer-name>/SKILL.md` |
| AI Desk Improvement Workflow V1 / GitHub: skill.md schreiben / parameters.url | Aktiv | `agents/{{ $json.github_skill_path }}/skill.md` | `skills/<kanonischer-name>/SKILL.md` |
| AI Desk Improvement Workflow V1 / Slack: Approve Bestätigung / parameters.text (Zeile 4) | Aktiv | `agents/{{ $('GitHub Write vorbereiten').item.json.github_skill_path }}/skill.md` | `skills/<kanonischer-name>/SKILL.md` |
| AI Desk Improvement Workflow V1 / GitHub: Aktuelle skill.md laden / parameters.url | Aktiv | `agents/{{ $('Airtable: Agent-Record laden').item.json.GitHub_Skill_Path \|\| $('Airtable: Agent-Record laden').item.json.fields?.GitHub_Skill_Path }}/skill.md` | `skills/<kanonischer-name>/SKILL.md` |
| Orchestrator AI Desk Core v2.6 / Get_GitHub_Skill / parameters.url | Aktiv | `agents/{{ $("Airtable_Agent_Lookup").item.json.GitHub_Skill_Path \|\| $("Airtable_Agent_Lookup").item.json.fields?.GitHub_Skill_Path }}/skill.md` | `skills/<kanonischer-name>/SKILL.md` |
| Orchestrator AI Desk Core v2.6 / Get_GitHub_Evergreen / parameters.url | Aktiv | `agents/{{ $("Airtable_Agent_Lookup").item.json.GitHub_Skill_Path \|\| $("Airtable_Agent_Lookup").item.json.fields?.GitHub_Skill_Path }}/evergreen.md` | `skills/<kanonischer-name>/references/evergreen.md` |
| Partner Lead Research Subworkflow / GitHub Skill laden / parameters.url | Aktiv | `agents/{{ $json.fields.GitHub_Skill_Path \|\| $json.GitHub_Skill_Path }}/skill.md` | `skills/partner-lead-research/SKILL.md` |
| Write partner-lead-research skill.md v1.1 to GitHub / Get Current SHA / parameters.filePath | Inaktiv | `agents/partner-lead-research/skill.md` | `skills/partner-lead-research/SKILL.md` (bisheriger Inhalt in `references/allgemeine-partnerrecherche.md`) |
| Write partner-lead-research skill.md v1.1 to GitHub / Write skill.md v1.1 / parameters.filePath | Inaktiv | `agents/partner-lead-research/skill.md` | `skills/partner-lead-research/SKILL.md` (bisheriger Inhalt in `references/allgemeine-partnerrecherche.md`) |

Bei dynamischen Pfaden entscheidet der bisherige Agentenname über das Ziel gemäß der Airtable-Tabelle. Der [Migrationsbericht aus PR #1](MIGRATIONSBERICHT.md#bisherige-repo-agenten) enthält die vollständige Zuordnung. Für Newsletter und Partnerrecherche liegen die bisherigen Evergreen-Fassungen unter `skills/<kanonischer-name>/references/<bisheriger-agent>/evergreen.md`. Die gemeinsame `references/evergreen.md` verweist auf beide Fassungen. `email-draft` hatte keine eigene Evergreen-Datei.

### Geplante Aufgaben und lokale Anweisungsdateien

| Quelle | Geprüft | Treffer |
| --- | --- | --- |
| Windows-Aufgabenplanung | 221 sichtbare Aufgaben, einschließlich Aktion, Argumenten und Arbeitsverzeichnis | Keine direkten Verweise in den geprüften Feldern |
| Claude | Anweisungen aller sechs sichtbaren geplanten Aufgaben, einschließlich pausierter Aufgaben | Keine direkten Verweise auf die alten Repo-Pfade |
| ChatGPT | Anweisungen aller sechs abrufbaren Automationen | Keine direkten Verweise auf die alten Repo-Pfade |
| n8n-Zeitpläne | 24 Definitionen mit Zeitplan- oder Cron-Trigger | `AI Desk Improvement Workflow V1`; die Fundstellen stehen oben |
| `C:/Dev` | Neun `AGENTS.md` und acht `CLAUDE.md` im erreichbaren Arbeitsbestand, einschließlich mehrzeiliger Pfadsuche | Keine Treffer. Generierte Cache- und Testverzeichnisse waren ausgenommen oder teilweise nicht lesbar. |

Die Pfade und Konfigurationen in Airtable, n8n und den Aufgaben bleiben unverändert.
