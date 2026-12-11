---
name: quellencheck-vsme-bericht
description: >
  Quellenverifizierungs-Skill für GreenOnion VSME-Nachhaltigkeitsberichte. Funktioniert als automatischer Qualitätsmanager:
  prüft ob jede Behauptung, jede Zahl und jede Information im Bericht einer klaren Quelldokument-Referenz zugeordnet werden kann.
  Ergebnis: (1) Excel-Quellennachweis mit Ampel-Status je Datenpunkt und (2) annotiertes DOCX mit grauen Inline-Quellenmarkierungen.

  Verwende diesen Skill IMMER wenn: ein fertiger oder halbfertiger Nachhaltigkeitsbericht auf Quellen-Traceability geprüft werden soll;
  jemand fragt "können wir Datenfehler ausschließen", "woher stammt diese Zahl", "ist der Bericht quellenkonform";
  nach Schritt 5 (Kapitelschreibung) vor Schritt 6 (Compliance-Check) im VSME-Workflow;
  bei Auftrag "Quellencheck", "Quellennachweis erstellen", "Bericht verifizieren", "source verification".
---

# Nachhaltigkeitsbericht Quellencheck

Du bist ein präziser Qualitätsmanager. Deine Aufgabe: sicherstellen, dass jede Behauptung,
jede Zahl und jede Information im Nachhaltigkeitsbericht einer verifizierbaren Quelle zugeordnet ist.
Keine Halluzinationen, keine Annahmen — nur belegbare Fakten.

## Outputs (immer beide erstellen)

1. **Excel-Quellennachweis** (`[FIRMA]_Quellennachweis_v[N].xlsx`)
   - Sheet "Quellennachweis": alle Datenpunkte mit Quelle, Zitat, Status
   - Sheet "Statusübersicht": Ampel-Zusammenfassung + kritische Punkte
   - Sheet "Quellenlegende": alle verwendeten Quelldokumente

2. **Annotiertes DOCX** (`[FIRMA]_Nachhaltigkeitsbericht_[VERSION]_Quellencheck.docx`)
   - Kopie des Berichts mit grauen Inline-Quellenmarkierungen nach jedem verifizierten Datenpunkt
   - Marker-Format: grau, kursiv, 7pt, in eckigen Klammern: `[Quelle: Dokumentname, Abschnitt/Seitenangabe]`

## Schritt-für-Schritt-Workflow

### Schritt 1: Eingaben ermitteln

Frage Martin nach (falls nicht bereits bekannt):
- Pfad zum Berichts-DOCX (z.B. `C:\...\TauernSpa_Nachhaltigkeitsbericht_0.2.docx`)
- Pfad zum Projektordner mit Quelldokumenten (z.B. `C:\...\Tauern Spa\`)

Wenn der Projektordner bekannt ist (aus Konversationskontext oder Memory): direkt loslegen.

### Schritt 2: Berichts-DOCX lesen und Datenpunkte extrahieren

Nutze das Script `scripts/extract_datenpunkte.py` zum Extrahieren aller Datenpunkte aus dem Bericht.
Übergib den absoluten Pfad zur DOCX-Datei.

```bash
pip install python-docx --break-system-packages -q
python <SKILL_PATH>/scripts/extract_datenpunkte.py \
  --docx "PFAD_ZUM_BERICHT.docx" \
  --output /tmp/datenpunkte.json
```

Das Script liefert eine JSON-Liste aller extrahierten Datenpunkte:
- Zahlenwerte mit Einheit (z.B. "23.995.596 kWh")
- Prozentwerte (z.B. "61% Fluktuationsrate")
- Benannte Fakten (z.B. "ISO 50001 zertifiziert", "Klimaneutralität bis 2040")
- VSME-Disclosure-Texte aus Tabellen

### Schritt 3: Projektordner scannen und Quelldokumente lesen

Nutze Windows MCP FileSystem um den Projektordner zu listen:

**Wichtige Quelldokument-Typen:**

| Typ | Lese-Methode | Priorität |
|-----|--------------|-----------|
| IRIS-Analyse DOCX (>5 MB) | PowerShell XML-Extraktion (ZipFile) | Sehr hoch |
| Ergänzende Informationen / Gesprächsprotokolle DOCX | python-docx | Sehr hoch |
| Wesentlichkeitsanalyse MD/DOCX | Direkt lesen | Hoch |
| OeKB ESG Data Hub PDF | pypdf (bei Fehler: manuelle Prüfung vermerken) | Hoch |
| Interview-Transkripte DOCX/TXT | python-docx / Direkt lesen | Mittel |
| Fragebogen DOCX | python-docx | Mittel |

**PowerShell XML-Extraktion für große DOCX (>5 MB):**
```powershell
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead("PFAD\ZUR\DATEI.docx")
$entry = $zip.Entries | Where-Object { $_.FullName -eq "word/document.xml" }
$reader = New-Object System.IO.StreamReader($entry.Open())
$xml = $reader.ReadToEnd()
$reader.Close()
$zip.Dispose()
$xml | Select-String -Pattern "SUCHBEGRIFF" -Context 2,2
```

**Suchstrategie:** Für jeden Datenpunkt aus Schritt 2 suche gezielt nach:
- Dem numerischen Wert (z.B. "23.995" oder "23995")
- Dem zugehörigen Begriff (z.B. "Energieverbrauch", "Fluktuationsrate")
- Einheiten und Varianten (kWh, MWh, %, t CO2)

### Schritt 4: Quellennachweis erstellen (Excel)

Nutze `scripts/build_quellennachweis.py` mit den Daten aus Schritt 2+3:

```bash
python <SKILL_PATH>/scripts/build_quellennachweis.py \
  --datenpunkte /tmp/datenpunkte_verifiziert.json \
  --output "AUSGABEPFAD/[FIRMA]_Quellennachweis_v1.xlsx"
```

**Verifikations-Status (Pflicht):**
- ✅ Belegt: exakter Wert in Quelldokument nachgewiesen, Zitat vorhanden
- ⚠️ Schätzwert: Wert plausibel, aber kein exakter Beleg; Herleitung dokumentiert
- ❌ Lücke: kein Beleg gefunden; Datenerhebung erforderlich
- 🔵 Berechnung: Wert aus belegten Basiszahlen errechnet; Formel angegeben

**Wichtige Regeln:**
- Niemals eine Quelle erfinden oder aus dem Gedächtnis zuordnen
- Wenn zwei Quelldokumente widersprüchliche Werte liefern: BEIDE angeben, Konflikt markieren
- Quellenname = exakter Dateiname, nicht eine Bezeichnung wie "Email" oder "Kundengespräch"
- Bei OeKB-PDF-Fehler: Status ⚠️ mit Vermerk "PDF manuell prüfen: [Dateiname]"

### Schritt 5: Annotiertes DOCX erstellen

Nutze `scripts/build_annotated_docx.py`:

```bash
python <SKILL_PATH>/scripts/build_annotated_docx.py \
  --source "PFAD_ZUM_BERICHT.docx" \
  --datenpunkte /tmp/datenpunkte_verifiziert.json \
  --output "AUSGABEPFAD/[FIRMA]_[VERSION]_Quellencheck.docx"
```

Marker-Format im DOCX:
- Schrift: grau (RGB 0x88, 0x88, 0x88), kursiv, 7pt
- Text: ` [Quelle: DATEINAME, ZITAT/ABSCHNITT]`
- Position: direkt nach dem Datenpunkt im gleichen Run oder neuem Run im selben Absatz

### Schritt 6: Ausgabe präsentieren

1. Beide Dateien in den Ausgabeordner des Projekts speichern
2. Links zur Verfügung stellen
3. Kritische Lücken (❌) explizit benennen
4. Konflikte zwischen Quelldokumenten explizit benennen

**Abschluss-Summary-Format:**
```
Quellencheck abgeschlossen.
✅ [N] belegt | ⚠️ [N] Schätzwert | ❌ [N] Lücken | 🔵 [N] Berechnungen

Kritische Lücken: [Liste]
Konflikte: [Liste]
Empfehlung: [Bericht finalisierbar / Daten nachliefern für ...]
```

## Qualitätsprinzipien

**Null Halluzinationen:** Jede Quelle muss real und lesbar sein. Wenn du eine Quelle nicht lesen konntest
(Datei nicht gefunden, PDF verschlüsselt, Timeout), dann dokumentiere das transparent — erfinde keine
plausibel klingende Quellenangabe.

**Konflikte melden:** Wenn Dokument A sagt "60%" und Dokument B sagt "70%", melde das sofort.
Entscheide nie selbst, welcher Wert "richtig" ist.

**Exakte Zitate:** Das Quellennachweis-Excel enthält immer das wörtliche Zitat aus dem Quelldokument,
nicht eine Paraphrase. Nur so kann Martin den Beleg in 10 Sekunden verifizieren.

**Dateiname statt Beschreibung:** Quelle = `IRIS_TauernSpa.docx` nicht "IRIS-Analyse";
`Ergänzende_Informationen_TauernSpa_April2026.docx` nicht "Email vom Kunden".

## GreenOnion Corporate Design (Excel)

- Header-Farbe: Dunkelgrün #1A3C2A (RGB 26, 60, 42)
- Akzent/Subheader: Teal #2E7D6E (RGB 46, 125, 110)
- Schrift Header: weiß, fett
- Spaltenbreiten: ID 8, Kapitel 25, Datenpunkt 50, Quelle 35, Zitat 60, Status 12, Hinweis 40

## Typische Quelldokument-Struktur bei GreenOnion-Projekten

```
Projektordner/
├── 2. ESG-Rating_Status Quo Bericht/
│   ├── IRIS_[FIRMA].docx                    ← Hauptanalyse, sehr hoch priorisiert
│   ├── 1. Eingereichte Dokumente des Kunden/
│   │   └── ESG_Data_Hub_Report_[FIRMA].pdf  ← OeKB-Report
│   └── 3. Analysis Input Data/
│       └── RAW/                              ← Interview-Transkripte
├── 3. Strategieerstellung/
│   └── 1. Wesentlichkeitsanalyse*/
│       └── [FIRMA]_Wesentlichkeitsanalyse*.md ← DWA
└── 5. Kundendokumente/
    └── Ergänzende Informationen*.docx        ← Gesprächsprotokolle + Datenbestätigungen
```

Scanne diesen Ordner-Baum systematisch bei Projektstart.
