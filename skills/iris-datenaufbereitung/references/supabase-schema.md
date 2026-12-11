# Supabase Schema-Referenz: greenonion-kundendaten

**Projekt-ID:** `nvaipudveoaeoweglxig`
**Projekt-Name:** greenonion-kundendaten
**Region:** eu-central-1 (Frankfurt)
**Monatliche Kosten:** ~$10 (Pro Plan)

Dieses Projekt enthält alle Kundendaten für die IRIS-Pipeline.
RLS ist aktuell auf allen Tabellen deaktiviert (internes Tool — bei Öffnung für externe Zugriffe aktivieren).

---

## Tabelle: `kunden`

Stammdaten pro Unternehmen. Ein Eintrag pro Firma, unabhängig von Berichtsjahr.

| Spalte | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ✅ | PK, auto-generiert |
| `erstellt_am` | timestamptz | ✅ | auto |
| `aktualisiert_am` | timestamptz | ✅ | auto via Trigger |
| `firma` | text | ✅ | Firmenname |
| `nace_code` | text | — | z.B. "43.34-1" |
| `rechtsform` | text | — | GmbH, AG, etc. |
| `standort` | text | — | Hauptsitz (Ort, Land) |
| `bilanzsumme_eur` | numeric | — | in EUR |
| `umsatz_eur` | numeric | — | in EUR |
| `ma_gesamt_vze` | integer | — | Vollzeitäquivalente |
| `kontakt` | jsonb | — | `{"name": "...", "email": "..."}` |
| `gf_name` | text | — | Geschäftsführer-Name |
| `homepage` | text | — | URL |
| `partner_id` | uuid | — | zuständiger GreenOnion-Berater |
| `hubspot_company_id` | text | — | HubSpot-Verknüpfung |
| `status` | text | ✅ | `aktiv` / `archiviert` / `interessent` |

**Eindeutiger Identifier:** Firma-Name (case-insensitive ILIKE-Suche empfohlen)

---

## Tabelle: `kunden_dokumente`

Metadaten zu hochgeladenen Kundendokumenten. Eigentliche Dateien im Supabase Storage.

| Spalte | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ✅ | PK, auto-generiert |
| `kunden_id` | uuid | ✅ | FK → kunden.id |
| `erstellt_am` | timestamptz | ✅ | auto |
| `dateiname` | text | ✅ | Originalname |
| `dokumenttyp` | text | — | Firmenpräsentation / Energierechnung / Jahresabschluss / CO2-Report / HR-Auswertung / ISO-Zertifikat / Entsorgungsnachweis / Wasserrechnung / Interview / Sonstiges |
| `storage_path` | text | — | Pfad im Supabase Storage |
| `externe_url` | text | — | URL wenn extern gehostet |
| `verarbeitet` | boolean | ✅ | false = noch nicht extrahiert |
| `vsme_felder_extrahiert` | jsonb | — | Array der extrahierten VSME-Felder |

---

## Tabelle: `iris_projekte`

Ein Eintrag pro Kunde pro Berichtsjahr. Tracking des Phasen-Fortschritts.

| Spalte | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ✅ | PK, auto-generiert |
| `kunden_id` | uuid | ✅ | FK → kunden.id |
| `erstellt_am` | timestamptz | ✅ | auto |
| `aktualisiert_am` | timestamptz | ✅ | auto via Trigger |
| `berichtsjahr` | integer | ✅ | z.B. 2024 |
| `status` | text | ✅ | `datenaufbereitung` → `analyse_bereit` → `analyse_laeuft` → `bericht_fertig` → `abgeschlossen` |
| `phase1_dokumente_extrahiert` | boolean | ✅ | default false |
| `phase2_co2_validiert` | boolean | ✅ | default false |
| `phase3_vsme_status_ermittelt` | boolean | ✅ | default false |
| `phase4_recherche_durchgefuehrt` | boolean | ✅ | default false |
| `phase5_interview_verarbeitet` | boolean | ✅ | default false |
| `bereit_fuer_analyse` | boolean | ✅ | default false — wird true nach HARD STOP Bestätigung |
| `daten_vollstaendigkeit_prozent` | integer | — | 0-100 |
| `vsme_disclosures_vollstaendig` | integer | — | Anzahl vollständig erfüllter Disclosures |
| `vsme_disclosures_teilweise` | integer | — | Anzahl teilweise erfüllter Disclosures |
| `vsme_disclosures_fehlend` | integer | — | Anzahl fehlender Disclosures |

**Eindeutiger Identifier pro Projekt:** `(kunden_id, berichtsjahr)` — vor INSERT prüfen!

---

## Tabelle: `iris_kontext`

Versionierte JSON-Snapshots der iris_context.json. Mehrere Versionen pro Projekt möglich.

| Spalte | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ✅ | PK, auto-generiert |
| `projekt_id` | uuid | ✅ | FK → iris_projekte.id |
| `erstellt_am` | timestamptz | ✅ | auto |
| `version` | integer | ✅ | Startet bei 1, auto-increment |
| `kontext` | jsonb | ✅ | Vollständige iris_context.json als JSON-Blob |
| `datenquellen` | text[] | — | Liste der verwendeten Quellen |
| `fehlende_felder` | text[] | — | Liste noch fehlender VSME-Felder |
| `ist_final` | boolean | ✅ | false = Entwurf, true = für iris-analyse freigegeben |

**Unique Constraint:** `(projekt_id, version)` — kein Überschreiben, nur neue Versionen!

**Versionslogik:**
```sql
SELECT COALESCE(MAX(version), 0) + 1 AS naechste_version
FROM iris_kontext WHERE projekt_id = '[uuid]';
```

---

## Tabelle: `iris_fragebogen`

Residual-Fragebögen: generiert, verschickt und beantwortet.

| Spalte | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | uuid | ✅ | PK, auto-generiert |
| `projekt_id` | uuid | ✅ | FK → iris_projekte.id |
| `erstellt_am` | timestamptz | ✅ | auto |
| `fragen` | jsonb | — | Strukturiertes JSON aller Fragen |
| `fragen_anzahl_pflicht` | integer | — | Anzahl Rot-Fragen |
| `fragen_anzahl_empfohlen` | integer | — | Anzahl Gelb-Fragen |
| `fragen_anzahl_optional` | integer | — | Anzahl Grün-Fragen |
| `fragebogen_md` | text | — | Markdown-Version zum direkten E-Mail-Versand |
| `verschickt_am` | timestamptz | — | null = noch nicht verschickt |
| `verschickt_an` | text | — | E-Mail-Adresse |
| `antworten` | jsonb | — | Rohantworten als JSON |
| `beantwortet_am` | timestamptz | — | null = noch nicht beantwortet |
| `status` | text | ✅ | `entwurf` → `verschickt` → `beantwortet` → `integriert` |

---

## Häufige Queries

### Alle offenen Projekte
```sql
SELECT k.firma, ip.berichtsjahr, ip.status, ip.daten_vollstaendigkeit_prozent
FROM iris_projekte ip
JOIN kunden k ON k.id = ip.kunden_id
WHERE ip.status != 'abgeschlossen'
ORDER BY ip.aktualisiert_am DESC;
```

### Letzte iris_context.json für ein Projekt
```sql
SELECT kontext, version, erstellt_am
FROM iris_kontext
WHERE projekt_id = '[uuid]'
ORDER BY version DESC
LIMIT 1;
```

### Projekt-Übersicht mit Phase-Status
```sql
SELECT k.firma, ip.berichtsjahr,
  ip.phase1_dokumente_extrahiert AS p1,
  ip.phase2_co2_validiert AS p2,
  ip.phase3_vsme_status_ermittelt AS p3,
  ip.phase4_recherche_durchgefuehrt AS p4,
  ip.phase5_interview_verarbeitet AS p5,
  ip.bereit_fuer_analyse,
  ip.daten_vollstaendigkeit_prozent
FROM iris_projekte ip
JOIN kunden k ON k.id = ip.kunden_id
WHERE k.firma ILIKE '%[FIRMA]%';
```

---

## Supabase MCP Nutzung

Für Lese- und Schreibzugriff aus dem Skill heraus:
- MCP-Tool: `mcp__cc5e1873-9f1e-4c85-9945-74b592546143__execute_sql`
- Projekt-ID immer mitgeben: `nvaipudveoaeoweglxig`

---

## Hinweise

- **RLS** ist aktuell auf allen Tabellen deaktiviert (internes Tool, kein Endkunden-Zugriff)
- Bei Bedarf an externem Zugriff (z.B. Next.js-Fragebogen-Frontend) RLS aktivieren und Policies definieren
- Alle Timestamps in UTC (Supabase-Default)
- jsonb-Felder sind schemalos — Struktur wird durch `iris-context-schema.json` vorgegeben
