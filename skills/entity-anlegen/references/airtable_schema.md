# Airtable-Schema — Base "AI-OS"

Base ID: `{AIRTABLE_BASE_ID}`

Diese IDs sind stabil (Airtable ändert Feld-IDs nicht durch Umbenennen). Vor dem ersten Schreibvorgang trotzdem einmal `list_tables_for_base` gegenlaufen lassen, falls sich das Schema seit dieser Doku geändert hat — aber im Regelfall reichen die IDs unten aus, das spart einen Discovery-Roundtrip.

## Tabelle: Entity_Memory
Table ID: `{AIRTABLE_ENTITY_MEMORY_TABLE_ID}`

Das ist die zentrale Entity/Memory-Tabelle. Für jede neue Kunden- oder Partner-Entity **einen Record** anlegen.

| Feld | Field ID | Typ | Hinweis |
|------|----------|-----|---------|
| Entity_ID | `{AIRTABLE_FIELD_ID}` | multilineText | Primärfeld. snake_case, z.B. `nachname_vorname` oder `firmenname` |
| Entity_Name | `{AIRTABLE_FIELD_ID}` | multilineText | Klarname |
| Entity_Type | `{AIRTABLE_FIELD_ID}` | singleSelect | Choices: `Customer` (`{AIRTABLE_OPTION_ID}`), `Supplier` (`{AIRTABLE_OPTION_ID}`), `Partner` (`{AIRTABLE_OPTION_ID}`), `Internal` (`{AIRTABLE_OPTION_ID}`). Beim Schreiben reicht der Name als String (typecast:true). |
| Memory_Context | `{AIRTABLE_FIELD_ID}` | multilineText | Fließtext-Zusammenfassung: wer, was, warum, Historie, aktueller Stand. Das ist das Feld, das andere Agenten lesen — so schreiben, dass es ohne Zusatzkontext verständlich ist. |
| Last_Updated | `{AIRTABLE_FIELD_ID}` | dateTime | |
| Last_Task_ID / Last_Task_Name / Last_Agent | `{AIRTABLE_FIELD_ID}` / `fldEsRpOZoXulosli` / `{AIRTABLE_FIELD_ID}` | multilineText | Nur befüllen, wenn es einen echten zugehörigen Task/Agent gibt. Nicht erfinden. |
| Memory_Entry_Count | `{AIRTABLE_FIELD_ID}` | number | Bei Neuanlage `1` |
| Memory_Status | `{AIRTABLE_FIELD_ID}` | multilineText | Optional, z.B. "Erstanlage" |
| Notes | `fldyoFPuHCiLxBLlR` | multilineText | Kurze, klar getrennte Einschätzung (z.B. Zuverlässigkeit, Geschäftspotenzial) — getrennt vom Memory_Context, damit Leser schnell die Bewertung finden |
| Source_Task | `{AIRTABLE_FIELD_ID}` | multipleRecordLinks | Nur verlinken, wenn ein echter Tasks-Record existiert |
| Industry | `{AIRTABLE_FIELD_ID}` | singleLineText | |
| Location | `{AIRTABLE_FIELD_ID}` | singleLineText | |
| Company_Size | `{AIRTABLE_FIELD_ID}` | singleLineText | Nur bei Kunden relevant |
| Revenue | `{AIRTABLE_FIELD_ID}` | singleLineText | Nur wenn bekannt, nicht schätzen ohne Kennzeichnung |
| ESG_Maturity | `{AIRTABLE_FIELD_ID}` | singleLineText | Nur bei Kunden mit ESG-Bezug relevant |
| Known_Data | `{AIRTABLE_FIELD_ID}` | multilineText | Optional: strukturierte Zusatzdaten |
| Open_Gaps | `{AIRTABLE_FIELD_ID}` | multilineText | Was fehlt noch, was ist offen |
| Email_Domains | `{AIRTABLE_FIELD_ID}` | multilineText | Kommagetrennt, z.B. `firma.com, firma.at` — wird vom Email Router für Domain-Matching genutzt |
| Evergreen_Path | `{AIRTABLE_FIELD_ID}` | singleLineText | Voller SharePoint-Pfad zur EVERGREEN.md, z.B. `AI Desktop/Partner/Nachname Vorname/Systemdokumente/EVERGREEN.md` |
| Email | `{AIRTABLE_FIELD_ID}` | email | Primäre Kontakt-Email |
| Anrede_Modus | `{AIRTABLE_FIELD_ID}` | singleSelect | Choices: `Sie` (`{AIRTABLE_OPTION_ID}`, Default), `Du` (`{AIRTABLE_OPTION_ID}`). Nur "Du" setzen, wenn laut CLAUDE.md bereits etabliert (siehe Liste in den User-Präferenzen: Roswitha Prommegger, Kevin Möller, Remo Satta, Toni Skalnik/SKAPA) oder Martin es explizit sagt. |

## Tabelle: Entity Ops
Table ID: `{AIRTABLE_ENTITY_OPS_TABLE_ID}`

Health-Tracking-Tabelle fürs Ops-Cockpit. **Einen Record pro Entity**, parallel zu Entity_Memory.

| Feld | Field ID | Typ | Hinweis |
|------|----------|-----|---------|
| Entity ID | `{AIRTABLE_FIELD_ID}` | singleLineText | Primärfeld, gleicher Wert wie Entity_Memory.Entity_ID |
| Entity Name | `{AIRTABLE_FIELD_ID}` | singleLineText | |
| Entity Type | `{AIRTABLE_FIELD_ID}` | singleSelect | Choices: `Customer` (`{AIRTABLE_OPTION_ID}`), `Product` (`{AIRTABLE_OPTION_ID}`), `Partner` (`{AIRTABLE_OPTION_ID}`), `Supplier` (`{AIRTABLE_OPTION_ID}`), `Internal` (`{AIRTABLE_OPTION_ID}`), `Unknown` (`{AIRTABLE_OPTION_ID}`) |
| AI Desktop Path | `{AIRTABLE_FIELD_ID}` | singleLineText | z.B. `AI Desktop/Kunden/Firma_2026/` |
| Memory Present | `{AIRTABLE_FIELD_ID}` | singleSelect | `Yes`/`No`/`Unknown` |
| EVERGREEN Present | `{AIRTABLE_FIELD_ID}` | singleSelect | `Yes`/`No`/`Unknown` |
| Last Task | `{AIRTABLE_FIELD_ID}` | singleLineText | Kurzbeschreibung letzter Aktion |
| Last File Write | `{AIRTABLE_FIELD_ID}` | singleLineText | Pfad der zuletzt geschriebenen Datei |
| Open Review | `{AIRTABLE_FIELD_ID}` | singleSelect | `Yes`/`No`/`Unknown` — bei Neuanlage i.d.R. `No` |
| Health Status | `{AIRTABLE_FIELD_ID}` | singleSelect | Choices: `OK`, `Review`, `Missing EVERGREEN`, `Missing Memory`, `Needs Setup`. Bei sauberer Neuanlage: `OK`. Wenn Infos fehlen und noch nachgefragt werden müssen: `Needs Setup`. |
| Next Action | `{AIRTABLE_FIELD_ID}` | multilineText | Konkrete nächste Aktion, mit Datum/Trigger wenn möglich |
| Last Reviewed | `{AIRTABLE_FIELD_ID}` | singleLineText | Datum (TT.MM.JJJJ) |

## Tabelle: Memory_Changes
Table ID: `{AIRTABLE_MEMORY_LOG_TABLE_ID}`

Audit-Log. **Bei Neuanlage einer Entity pro relevantem befülltem Feld (oder gebündelt als ein "Create"-Eintrag) einen Record anlegen**, damit nachvollziehbar ist, wann/wodurch die Entity entstanden ist.

| Feld | Field ID | Typ | Hinweis |
|------|----------|-----|---------|
| Entity_ID | `{AIRTABLE_FIELD_ID}` | singleLineText | Primärfeld |
| Change_Type | `fldvYAsEtFsmaoQVW` | singleSelect | Bei Neuanlage: `Create` (falls diese Option noch nicht existiert, mit `typecast:true` anlegen lassen oder vorher `get_table_schema` prüfen) |
| Field | `{AIRTABLE_FIELD_ID}` | singleLineText | Welches Feld/welcher Bereich betroffen ist, z.B. "Entity_Memory + Entity Ops + EVERGREEN.md" |
| Old_Value | `{AIRTABLE_FIELD_ID}` | multilineText | Bei Neuanlage leer/"—" |
| New_Value | `fldWfUvjmPsZqgOud` | multilineText | Kurzzusammenfassung was geschrieben wurde |
| Source_Task | `{AIRTABLE_FIELD_ID}` | multipleRecordLinks | Nur verlinken, wenn ein echter Tasks-Record existiert |
| Created_At | `{AIRTABLE_FIELD_ID}` | dateTime | Aktuelles Datum/Zeit |

## Vor dem Schreiben: Duplikate prüfen

Immer zuerst `search_records` auf Entity_Memory UND Entity Ops mit dem (Nach-)Namen/Firmennamen laufen lassen. Wenn ein Record existiert, **updaten statt duplizieren** (`update_records_for_table`), und einen Memory_Changes-Eintrag mit Old_Value/New_Value statt eines neuen Entity-Records schreiben.
