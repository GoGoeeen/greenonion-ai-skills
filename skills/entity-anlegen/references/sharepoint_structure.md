# SharePoint-Struktur & Graph-API-Workarounds

## Site und Drive

Die "AI Desktop"-Ordnerstruktur liegt auf der SharePoint-Site **AIDesktop**, nicht im persönlichen OneDrive von Martin (auch wenn CLAUDE.md von `~\OneDrive - GreenOnion FlexCo\AI Desktop\` spricht — lokal gesynct, aber die Schreib-Tools arbeiten auf dem SharePoint-Drive).

Drive ID (stabil, per `sharepoint_folder_search` mit Query "AI Desktop" oder "Partner"/"Kunden" ermittelbar, falls sie sich doch mal ändert):

```
{SHAREPOINT_DRIVE_ID}
```

Root-Pfade:
- Kunden: `Kunden/`
- Partner: `Partner/`
- Vorlagen: `Kunden/_VORLAGE/` bzw. `Partner/_VORLAGE/` (jeweils mit `01_Briefing/`, `02_Analyse/`, `03_Deliverables/`, `04_Kommunikation/`; **Achtung**: der Live-Ordner `Kunden/_VORLAGE` hat aktuell keinen `Systemdokumente`-Unterordner mehr, `Partner/_VORLAGE` schon. Deshalb liegt in diesem Skill jeweils ein eigenes EVERGREEN-Template als Asset bei — nicht blind von der Live-Vorlage abhängig machen.)

## Ordnerstruktur pro neuer Entity

```
Kunden/[Kundenname_JJJJ]/          bzw.   Partner/[Nachname Vorname]/
├── 01_Briefing/
├── 02_Analyse/
├── 03_Deliverables/
├── 04_Kommunikation/
└── Systemdokumente/
    └── EVERGREEN.md
```

Namenskonvention: Kunden nach CLAUDE.md als `Kundenname_JJJJ` (z.B. `Mustermann_2026`), Partner als `Nachname Vorname` (Beobachtung aus dem existierenden `Partner/Prommegger Roswitha/`-Ordner — bei Unsicherheit lieber Martin kurz fragen als raten).

## Werkzeuge: was funktioniert, was nicht

Der Zapier-basierte OneDrive-Connector hat einige kaputte/fehlende Actions. Diese Reihenfolge hat sich als zuverlässig erwiesen:

1. **Ordner/Dateien finden:** `sharepoint_folder_search` (Name, Teilstring) bzw. `sharepoint_search` (Volltext/Dateiname). Liefert `file:///{driveId}/{itemId}`-URIs.
2. **Ordnerinhalt auflisten:** `onedrive_make_api_get_request` mit direkter Graph-URL:
   `https://graph.microsoft.com/v1.0/drives/{driveId}/root:/{Pfad mit Leerzeichen, unencoded}:/children`
3. **Ordner erstellen:** `onedrive_create_folder` (das native Tool) ist in dieser Umgebung **kaputt** ("doesn't have an action with type of write and action folderCreate"). Stattdessen `onedrive_make_api_mutating_request`:
   - `method: POST`
   - `url: https://graph.microsoft.com/v1.0/drives/{driveId}/root:/{Elternpfad}:/children`
   - `headers: {"Content-Type": "application/json"}` (ohne diesen Header schlägt der Request fehl — "Entity only allows writes with a JSON Content-Type header")
   - `body: {"name": "Systemdokumente", "folder": {}, "@microsoft.graph.conflictBehavior": "fail"}` (als JSON-String übergeben)
   - Bei "Name already exists" ist der Ordner schon da — kein Fehler, einfach weitermachen und die ID per `children`-Listing holen.
4. **Datei erstellen/überschreiben (z.B. EVERGREEN.md):** Zweistufig, weil ein direktes PUT mit Markdown-Body im ersten Versuch öfter mit falschem Content-Type oder als literaler JSON-String landet:
   - Schritt A: Leere/Platzhalter-Datei anlegen via `onedrive_make_api_mutating_request` PUT auf
     `https://graph.microsoft.com/v1.0/drives/{driveId}/items/{parentFolderId}:/EVERGREEN.md:/content`
   - Schritt B: Danach den **echten Markdown-Inhalt** per PUT auf
     `https://graph.microsoft.com/v1.0/drives/{driveId}/items/{neueDateiId}/content`
     mit `headers: {"Content-Type": "text/plain; charset=utf-8"}` und dem kompletten Markdown-Text als `body` (kein JSON-Wrapper, der Text selbst ist der Body).
   - Antwort enthält `file_size` — damit verifizieren, dass der Inhalt (nicht nur ein Platzhalter) tatsächlich geschrieben wurde.
5. **Downloaden/Lesen einer bestehenden Datei:** `read_resource` mit `file:///{driveId}/{itemId}` (aus `sharepoint_folder_search`/`sharepoint_search` oder aus dem `children`-Listing). Funktioniert für Textdateien zuverlässig; für Ordner-URIs liefert `read_resource` einen Fehler ("neither file nor folder") — dafür stattdessen das `children`-Listing per Graph-API nutzen.

## Vor dem Anlegen: Duplikate prüfen

Immer zuerst `sharepoint_folder_search` mit dem (Nach-)Namen/Firmennamen laufen lassen. Wenn der Ordner schon existiert, nicht neu anlegen — stattdessen den bestehenden Stand lesen (EVERGREEN.md falls vorhanden) und darauf aufbauen.
