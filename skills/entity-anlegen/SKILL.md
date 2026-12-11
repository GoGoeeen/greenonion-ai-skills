---
name: entity-anlegen
description: "Legt für GreenOnion einen neuen Kunden oder Partner vollständig an — Ordnerstruktur auf SharePoint (\"AI Desktop\"), Befüllung von EVERGREEN.md aus Rückfragen und/oder hochgeladenen Dokumenten (Förderanträge, Präsentationen, Transkripte, E-Mails), sowie die passenden Airtable-Records in der Base \"AI-OS\" (Entity_Memory, Entity Ops, Memory_Changes). Nutze diesen Skill IMMER, wenn Martin einen neuen Kunden oder Partner anlegen will, sagt \"leg mir XY als Kunde/Partner an\", \"neue Entity anlegen\", \"Ordnerstruktur für [Name] erstellen\", ein Erstgespräch/Transkript/eine Empfehlungs-Mail hochlädt und daraus eine Kunden-/Partnerakte machen will, oder nach einem Kennenlern-Call fragt \"kannst du das für mich anlegen/dokumentieren\". Auch triggern, wenn er nach einer bereits stattgefundenen Recherche (Emails, Transkript) explizit sagt, er wolle das \"wie bei [bisheriger Kunde/Partner]\" dokumentiert haben."
---

# Entity anlegen (Kunde/Partner)

Dieser Skill baut für eine neue Geschäftsbeziehung (Kunde oder Partner) in einem Rutsch die drei Ablagen auf, die bei GreenOnion zusammengehören: die SharePoint-Ordnerstruktur, die EVERGREEN.md als lesbare Wissensbasis, und die strukturierten Airtable-Records, die andere Agenten (Email-Router, Task-Automationen) später nutzen. Der Sinn dahinter: jede neue Beziehung soll ab Tag 1 in allen drei Systemen konsistent auffindbar sein, nicht erst nachträglich zusammengesucht werden.

## Ablauf

### 1. Typ und Namen klären

Bestimme zuerst, ob es sich um einen **Kunden** oder **Partner** handelt — das entscheidet über Root-Ordner (`Kunden/` vs. `Partner/`), Entity_Type in Airtable, und welches EVERGREEN-Template greift. Wenn aus dem Kontext nicht eindeutig hervorgeht, welcher Typ gemeint ist, kurz nachfragen statt zu raten (ein Partner mit Vertriebspotenzial ist etwas anderes als ein zahlender Kunde, und das falsch anzulegen bedeutet später Aufräumarbeit).

Kläre auch den Namen für Ordner und Entity_ID:
- Ordnername: bei Kunden `Firmenname_JJJJ` (z.B. `Mustermann_2026`), bei Partnern `Nachname Vorname` (siehe existierende Beispiele in `Partner/` und `Kunden/`, im Zweifel mit `sharepoint_folder_search` nachschauen wie ähnliche Fälle benannt sind).
- Entity_ID für Airtable: snake_case-Variante, z.B. `mustermann_gmbh` oder `nachname_vorname`.

**Wichtig — wenn Martin selbst schon einen konkreten Namen vorgegeben hat** (z.B. weil er testweise ein "ZZ_"-Präfix verwendet, oder weil er die Firma explizit "Mustermann GmbH" statt nur "Mustermann" nennt), übernimm diesen Namen wörtlich für den SharePoint-Ordner UND für Entity_Name/Entity_ID in Airtable — auch wenn er von der sonst üblichen Konvention abweicht. Nicht "glätten" oder auf die Konvention zurückstutzen: genau das hat in einem Testlauf dazu geführt, dass der SharePoint-Ordnername ("Kogler Sabine") und die Airtable-Einträge ("ZZ_Testpartner Kogler Sabine") auseinanderliefen und die Entity nicht mehr eindeutig über beide Systeme hinweg identifizierbar war. Im Zweifel: erst die vom Nutzer vorgegebene Bezeichnung nehmen, die Konvention nur zur Ergänzung fehlender Teile (z.B. Jahreszahl) nutzen.

### 2. Duplikate prüfen

Bevor irgendetwas angelegt wird: mit `sharepoint_folder_search` (Name) und Airtable `search_records` (auf Entity_Memory und Entity Ops, siehe `references/airtable_schema.md`) prüfen, ob die Entity schon existiert. Falls ja: nicht doppelt anlegen, sondern den bestehenden Stand einlesen und mit den neuen Infos aktualisieren (siehe Abschnitt "Update statt Neuanlage" unten).

### 3. Informationen sammeln

Sammle die Fakten für EVERGREEN.md und Airtable aus zwei Quellen, in dieser Reihenfolge:

1. **Was schon vorliegt:** hochgeladene Dokumente (Förderanträge, Präsentationen, Call-Transkripte), bereits durchsuchte E-Mails, oder was im laufenden Gespräch mit Martin schon gesagt wurde. Extrahiere daraus alles, was für die Felder unten relevant ist, bevor du nachfragst — wenn ein Transkript oder eine E-Mail-Historie vorliegt, steckt oft schon 80% der nötigen Information drin (Firma, Rolle, Kontaktdaten, Gesprächsverlauf, Zeitplan, offene Punkte).
2. **Was fehlt:** Stelle für die Lücken gezielte Rückfragen — nicht mehr als 2-3 auf einmal, konkret formuliert, nicht der komplette Fragenkatalog des Templates auf einmal. Typische Lücken: Entity-Typ (Kunde/Partner) falls unklar, welches Modul/welche Rolle, Anrede (Du/Sie — Default ist Sie, nur "Du" wenn laut CLAUDE.md schon etabliert oder explizit gesagt), Einschätzung zu Zuverlässigkeit/Potenzial falls noch keine Historie vorliegt (dann einfach offen lassen statt zu spekulieren).

Bei Kunden zusätzlich beachten: welches GreenOnion-Modul (A/B/C, siehe CLAUDE.md-Kontext) im Gespräch war, ob eine Baseline-Erhebung schon lief, ob Pilot-Bonus-Konditionen relevant sind.

### 4. SharePoint-Ordnerstruktur anlegen

Siehe `references/sharepoint_structure.md` für Drive-ID, Pfade und — wichtig — die genauen Workarounds für die Graph-API-Tools (der native `onedrive_create_folder` ist in dieser Umgebung kaputt, es gibt einen funktionierenden Ersatzweg über `onedrive_make_api_mutating_request`). Lies diese Referenzdatei, bevor du anfängst zu schreiben, sonst läufst du in dieselben Fehlversuche, die zu diesem Skill geführt haben.

Struktur:
```
Kunden/[Name]/  bzw.  Partner/[Name]/
├── 01_Briefing/
├── 02_Analyse/
├── 03_Deliverables/
├── 04_Kommunikation/
└── Systemdokumente/
```

### 5. EVERGREEN.md befüllen

Nimm als Ausgangspunkt `assets/evergreen_template_kunde.md` bzw. `assets/evergreen_template_partner.md` (nicht die Live-Vorlage in SharePoint verwenden — die ist aktuell unvollständig/inkonsistent gepflegt, siehe `references/sharepoint_structure.md`). Fülle die Platzhalter mit den gesammelten Informationen, schreibe volle Sätze statt Stichwort-Fragmente, und lass Felder, zu denen es noch keine Information gibt, entweder leer/mit "—" oder streiche den Abschnitt ganz (z.B. "Einschätzung Zuverlässigkeit" ergibt bei einer brandneuen Entity ohne Historie keinen Sinn und sollte nicht erfunden werden).

Speichere die Datei unter `[Root]/[Name]/Systemdokumente/EVERGREEN.md`.

### 6. Airtable befüllen

Siehe `references/airtable_schema.md` für Base-, Tabellen- und Feld-IDs (mit den lokal konfigurierten IDs abgleichen). Lege an:

1. **Entity_Memory**: ein Record mit Entity_ID, Entity_Name, Entity_Type, Memory_Context (Fließtext-Zusammenfassung), Evergreen_Path, Email, Anrede_Modus, plus Industry/Location/Email_Domains soweit bekannt.
2. **Entity Ops**: ein Record mit Entity ID, Entity Name, Entity Type, AI Desktop Path, Memory Present = Yes, EVERGREEN Present = Yes, Health Status (siehe unten), Next Action.
3. **Memory_Changes**: ein Audit-Log-Eintrag mit Change_Type "Create", Field-Beschreibung, New_Value-Zusammenfassung, Created_At = jetzt.

Setze Health Status in Entity Ops auf `Needs Setup`, wenn nach der Anlage noch wichtige Informationen fehlen (z.B. noch kein Folgetermin, unklares Modul-Engagement), sonst auf `OK`. Erfinde keine Werte für Felder, zu denen keine echte Information vorliegt — lieber leer lassen oder in Open_Gaps/Next Action dokumentieren, was fehlt.

### 7. Notion-Verknüpfung

Nach Anlage des Airtable-Records und der EVERGREEN.md:
1. In Notion-DB "Alle Projekte an einem Ort" (collection {NOTION_PROJECT_DATA_SOURCE_ID})
   die passende Projektzeile suchen (oder anlegen, falls nicht vorhanden).
2. Feld "→ Airtable" setzen: https://airtable.com/{AIRTABLE_BASE_ID}/{AIRTABLE_ENTITY_MEMORY_TABLE_ID}/{recordId}
3. Feld "→ Evergreen" setzen: SharePoint-webUrl der EVERGREEN.md (per sharepoint_search
   ermitteln, nicht raten – Pfadmuster in Airtable/Evergreen_Path ist nicht immer aktuell).

### 8. Update statt Neuanlage (falls Entity schon existiert)

Wenn Schritt 2 einen bestehenden Ordner/Record findet: EVERGREEN.md einlesen, den neuen Abschnitt in "Aktivitäten & Historie" ergänzen (nicht überschreiben), Airtable-Records mit `update_records_for_table` aktualisieren statt neu anzulegen, und trotzdem einen Memory_Changes-Eintrag mit Change_Type "Update" und Old_Value/New_Value schreiben.

### 9. Abschluss

Fasse am Ende kurz zusammen, was angelegt/aktualisiert wurde (Ordner, EVERGREEN-Pfad, Airtable-Records) und welche Informationen noch fehlen bzw. wo Martin nachliefern müsste. Keine ausführliche Wiederholung des ganzen Inhalts — er kann die Dateien selbst öffnen.
