# Analyse-Prompts: Doppelte Wesentlichkeitsanalyse
# GreenOnion DMA Framework v2

Ersetze `[FIRMA]`, `[BRANCHE]`, `[DATUM]`, `[MA-ZAHL]`, `[UMSATZ]` mit den konkreten Werten.
Diese Prompts bauen sequentiell aufeinander auf – alle vorherigen Outputs bleiben im Kontext.

---

## Schritt 0: Unternehmens-Anker

```
Bevor wir mit der Wesentlichkeitsanalyse für [FIRMA] beginnen, dokumentiere ich
die Eckdaten die als Realismus-Kalibrierung für alle nachfolgenden Bewertungen dienen:

Unternehmen: [FIRMA]
Branche: [BRANCHE]
Standort(e): [STANDORT]
Mitarbeiterzahl: [MA-ZAHL]
Jahresumsatz (Größenordnung): [UMSATZ]
ESG-Reifegrad: [0-3]
Vorhandene Kennzahlen: [z.B. CO₂-Bilanz 28,7t, Kununu 4,3/5]

Basierend auf diesen Eckdaten: Beschreibe in 2-3 Sätzen was für ein Unternehmen
dieser Größe in dieser Branche innerhalb von 2 Jahren realistisch umsetzbar ist –
ohne das Kerngeschäft zu gefährden und ohne neue Vollzeitstellen.

Diese Einschätzung dient als Anker für alle Ziele und Maßnahmen die wir ableiten werden.
```

---

## Schritt 1: Unternehmens- und Branchenrecherche

```
Recherchiere aktuelle, relevante Informationen über:

1. [FIRMA]: Was bietet das Unternehmen an? Standort? USP? Geschäftsmodell? Aktuelle News?
2. Branche [BRANCHE]: Aktuelle Trends, regulatorische Entwicklungen (inkl. CSRD/ESRS-Status
   für diese Branche), Marktdynamiken, typische ESG-Risiken der Branche
3. Wettbewerb: Wer sind die wichtigsten Konkurrenten? Was unterscheidet [FIRMA]?

Strukturiere den Output in drei Abschnitte:
(1) Unternehmensprofil – (2) Branchenprofil – (3) Wettbewerbsumfeld

Kennzeichne fehlende Daten explizit als "nicht verfügbar" – keine Annahmen als Fakten.
```

---

## Schritt 2: Branchenspezifische Impact & Risk Analyse (IRO)

```
Basierend auf den zur Verfügung gestellten Unternehmensdokumenten und dem Unternehmensprofil
von [FIRMA] führe eine branchenspezifische Impact & Risiko Analyse durch.

Analysiere entlang der vollständigen Wertschöpfungskette:
- Upstream (Lieferanten, Rohstoffe, eingekaufte Leistungen)
- Own Operations (eigene Geschäftstätigkeit von [FIRMA])
- Downstream (Kunden, Produkte/Dienstleistungen im Einsatz, End-of-Life)

Identifiziere:
- Positive und negative Impacts auf Umwelt, Gesellschaft und Wirtschaft
- Physische Risiken (z.B. Klimarisiken) und transitorische Risiken (z.B. Regulierung, Markt)
- Chancen (Effizienz, Marktposition, Regulatorik)

Strukturiere nach E (Environmental), S (Social), G (Governance).
Berücksichtige besonders die Besonderheiten der Branche [BRANCHE].
```

---

## Schritt 3a: Stakeholder-Identifikation & Affected/Interested-Klassifikation

```
Führe für [FIRMA] (Branche: [BRANCHE], [MA-ZAHL] MA, [UMSATZ]) eine strukturierte
Stakeholder-Identifikation durch.

Starte mit den branchentypischen Stakeholdergruppen für [BRANCHE] als Ausgangsliste und
ergänze firmenspezifische Gruppen basierend auf dem Unternehmens-Anker aus Schritt 0.

Erstelle eine Tabelle mit folgenden Spalten:
| Stakeholder | Klassifikation | Einfluss (1-10) | Interesse (1-10) | Erwartungen & Einflüsse
| Regulatorische Relevanz | Dialog-Format | Zugang Beschwerdemechanismus | Bestehende Maßnahmen |

KLASSIFIKATION (Pflichtfeld – VSME-Dokumentationsbasis):
- BETROFFEN: Direkte Auswirkung der Unternehmenstätigkeit auf diese Gruppe
  (z.B. Mitarbeiter durch Arbeitsbedingungen, Anwohner durch Lärm)
- INTERESSIERT: Haben Stake am Unternehmen, aber nicht direkt durch Tätigkeiten betroffen
  (z.B. Investoren, Branchenverbände, allgemeine Öffentlichkeit)

Diese Unterscheidung ist die dokumentarische Grundlage für VSME-Materialitätsentscheidungen.
```

---

## Schritt 3b: Stakeholder-Priorisierungsmatrix & IRO-Abgleich

```
Danke für die Stakeholder-Identifikation. Führe jetzt zwei Folgeschritte durch:

SCHRITT 3b-1: Power/Interest-Matrix
Ordne alle Stakeholdergruppen in eine 2×2-Matrix ein:
- Eng managen (Einfluss hoch, Interesse hoch) → aktive Partnerschaft, regelmäßiger Dialog
- Zufriedenstellen (Einfluss hoch, Interesse niedrig) → proaktive Information, Risikominimierung
- Informieren (Einfluss niedrig, Interesse hoch) → Newsletter, Berichte, Transparenz
- Beobachten (Einfluss niedrig, Interesse niedrig) → Monitoring, kein aktiver Aufwand

SCHRITT 3b-2: IRO-Abgleich
Für jedes in Schritt 2 identifizierte Topic:
- Welche Stakeholdergruppe ist direkt BETROFFEN (aus Schritt 3a)?
- Welche Stakeholdergruppe hat Einfluss darauf, wie [FIRMA] dieses Topic managt?
- Falls kein Stakeholder direkt betroffen ist: Begründung erforderlich, warum das Topic
  dennoch wesentlich ist (regulatorisches Risiko? Finanzielles Risiko?).

Ergebnis: validierte Topic-Liste mit Stakeholder-Rückendeckung als Input für Schritt 4.
```

---

## Schritt 4: Impact & Risikoanalyse mit Opportunities (Stakeholder-Perspektive)

```
Herzlichen Dank für die Stakeholderanalyse. Bitte erweitere die Analyse um die Erhebung
tatsächlicher und potenzieller Auswirkungen unter Berücksichtigung der wichtigsten Stakeholder.

Für die identifizierten wesentlichen Themen:

1. Liste je 3 tatsächliche und 3 potenzielle Auswirkungen auf (positive & negative)

2. Führe eine quantitative Bewertung je Thema durch:
   - Scale/Ausmaß: 0 (keine) bis 5 (sehr hoch)
   - Scope/Reichweite: 0 (keine) bis 5 (global)
   - Irremediability/Behebbarkeit: 0 (sehr einfach) bis 5 (irreversibel)
   - Zeithorizont (kurz/mittel/langfristig)
   - Beeinflussbarkeit durch [FIRMA]
   - Verfügbarkeit von Steuerungsinstrumenten
   - Kosten-Nutzen-Verhältnis von Maßnahmen

3. Abschließende Priorisierung mit:
   - Verbindung zu bestehenden Managementsystemen bei [FIRMA]
   - Handlungsempfehlungen für kritische Themen
   - Vorschlag für Monitoring-Indikatoren
```

---

## Schritt 5: Kategorisierung Impacts & Risiken

```
Als erfahrener ESG-Experte, identifiziere und kategorisiere alle potenziellen Impacts &
Risiken für [FIRMA] basierend auf der bisherigen Branchenanalyse.

Strukturiere nach:
- E (Environmental): Klimawandel, Ressourcen, Biodiversität, Emissionen, Abfall
- S (Social): Mitarbeiter, Lieferkette, Gemeinschaft, Menschenrechte, Produktsicherheit
- G (Governance): Unternehmensführung, Compliance, Datenschutz, Transparenz, Anti-Korruption

Für jeden Impact/Risiko:
- Kurzbeschreibung (1 Satz)
- Schweregrad (niedrig / mittel / hoch)
- Steuerbarkeit durch [FIRMA] (gering / mittel / hoch)
- Datenverfügbarkeit für Messung (vorhanden / teilweise / fehlend)
```

---

## Schritt 6: Stakeholder-Mapping der Impacts

```
Herzlichen Dank. Bitte passe jetzt die potenziellen Impacts & Risiken an die Stakeholder
und die vorab ausgearbeitete Stakeholderanalyse an.

Für jeden identifizierten Impact/Risiko angeben:
- Kurze Beschreibung
- Relevante Stakeholder (aus der Stakeholderanalyse)
- Verfügbare Daten/KPIs (bestehend bei [FIRMA])
- Bestehende Maßnahmen bei [FIRMA]
- Datenlücken (was fehlt noch für eine vollständige Bewertung)
- Verbindung zur Unternehmensstrategie von [FIRMA]
- Bestehende Managementansätze
- Verfügbarkeit von Steuerungsinstrumenten
- Aktuelle Performance
- Verbesserungspotenziale
```

---

## Schritt 7: Impact/Risk Output-Tabelle

```
Herzlichen Dank! Bitte gib mir nun die Stakeholder-basierten Impacts und Risiken
zusammengefasst in einer strukturierten Tabelle:

Spalte 1: Impact / Risiko
Spalte 2: Stakeholder (kommagetrennt, keine Bullet Points)
Spalte 3: Daten/KPIs
Spalte 4: Bestehende Maßnahmen
Spalte 5: Verbesserungspotenziale

Keine Bullet Points innerhalb der Tabellenfelder. Danke!
```

---

## ⚡ KONTEXT-CHECKPOINT (Pflicht-Output – vor Schritt 8)

> ❌ HARD STOP: Schritt 8 beginnt erst, wenn dieser Block physisch im MD-Quelldokument
> steht. Nicht überspringen, nicht zusammenfassen – schreiben.

Schreibe jetzt diesen Abschnitt als nächsten Block ins MD-Quelldokument:

```markdown
## KONTEXT-CHECKPOINT (Stand nach Schritt 7)

**Firma:** [FIRMA] | **Branche:** [BRANCHE] | **Datum:** [DATUM]
**Größe:** [MA-ZAHL] Mitarbeiter | **Umsatz:** [UMSATZ]
**Realismus-Kalibrierung:** [Direkte Wiederholung aus Schritt 0 – was ist machbar]

**Identifizierte Themenfelder gesamt:** [N]
**Top-5 nach bisheriger Einschätzung:**
1. [Thema] – [1-Satz-Begründung]
2. [Thema] – [1-Satz-Begründung]
3. [Thema] – [1-Satz-Begründung]
4. [Thema] – [1-Satz-Begründung]
5. [Thema] – [1-Satz-Begründung]

**Wichtigste Stakeholdergruppen:** [Top 3-4, kommagetrennt]
**Kritischste Impacts/Risks:** [Top 3, kommagetrennt]
**Datenlücken & Umgang:** [Was fehlt und wie wurde damit umgegangen]

*Diese Zusammenfassung dient als aktive Referenz für alle Folgeschritte (8–16).*
```

---

## Schritt 8: Double Materiality Bewertung

```
Als ESG-Experte und Strategic Growth Advisor mit Fokus auf Profitabilität, bewerte bitte
alle identifizierten Themengebiete von [FIRMA] nach dem Prinzip der doppelten Wesentlichkeit.

Referenz: [KONTEXT-CHECKPOINT von oben]

IMPACT MATERIALITY (Auswirkungen nach außen):
- Scale: 0 (keine) → 5 (katastrophal)
- Scope: 0 (keine) → 5 (global/systemisch)
- Irremediability: 0 (sofort behebbar) → 5 (irreversibel)
→ Impact Score = (Scale + Scope + Irremediability) / 3

FINANCIAL MATERIALITY (Auswirkungen auf [FIRMA]):
- Likelihood: 0 (ausgeschlossen) → 5 (sicher)
- Magnitude: 0 (keine) → 5 (existenzbedrohend)
→ Financial Score = (Likelihood + Magnitude) / 2

ZUSATZFAKTOREN (je 0-5):
- Datenverfügbarkeit/-qualität
- Beeinflussbarkeit durch [FIRMA]
- Strategische Relevanz für das Kerngeschäft
- Stakeholder-Druck

Wichtig: Bei fehlenden Daten die Felder leer lassen – keine Schätzungen eintragen.
Nimm dir die nötige Zeit für diese Bewertung – sie entscheidet über alle weiteren Prioritäten.
```

---

## Schritt 9: Double Materiality Matrix + ESRS-Mapping

```
Herzlichen Dank für die Bewertung! Bitte stelle jetzt die Themen in einer Bewertungsmatrix dar,
aufgeteilt nach ESG-Bereich (je eine Tabelle für E, S und G).

Spalten je Tabelle:
| ESG | ESRS-Standard | Thema | Impact Score | Financial Score | Zusatzfaktoren | Gesamtbewertung | Begründung |

Ordne jedes Thema dem relevantesten ESRS-Standard zu:
Environmental: E1 (Klimawandel) | E2 (Umweltverschmutzung) | E3 (Wasser) | E4 (Biodiversität) | E5 (Ressourcen/Kreislauf)
Social: S1 (Eigene Belegschaft) | S2 (Lieferketten-Belegschaft) | S3 (Gemeinschaften) | S4 (Verbraucher)
Governance: G1 (Unternehmensführung, Korruption, Lobbying)

Das ESRS-Mapping zeigt dem Kunden, wo mittelfristig regulatorischer Druck entstehen wird –
auch wenn [FIRMA] aktuell noch nicht CSRD-pflichtig ist.

Stelle sicher, dass alle identifizierten Themen in der Matrix enthalten sind.
```

---

## Schritt 10: Output-Tabelle nach Relevanz

```
Bitte jetzt zwei Output-Tabellen:

Tabelle 1: Alle Themen sortiert nach Gesamtbewertung (absteigend, höchste zuerst)
[Vollständige Matrix in einer Tabelle]

Tabelle 2: Wesentliche Themen mit Begründung (Wesentlichkeitsschwelle: Impact ≥ 2,5 oder Financial ≥ 2,5)
| Thema | Begründung |
[Prägnante Begründung in 1-2 Sätzen, für Kundendokument geeignet]
```

---

## Schritt 11: KPIs für wesentliche Themen

```
Herzlichen Dank! Als erfahrener ESG-Experte und Strategic Growth Advisor mit Fokus
auf Profitabilität, identifiziere jetzt für jedes wesentliche Thema die relevantesten KPIs.

Sortierung: Absteigend nach Materialität (höchste zuerst).

Analysiere den Status Quo von [FIRMA] in der Branche [BRANCHE] um KPIs zu definieren,
die mit den vorhandenen Ressourcen ([MA-ZAHL] Mitarbeiter) tatsächlich messbar sind.
Qualität vor Quantität: Lieber 2 robuste KPIs als 5 schwache.

Struktur:
[Thema]: [Kurze Beschreibung]
- [KPI-Name]: [Formel falls vorhanden] – [Warum relevant für [FIRMA] in [BRANCHE]]

Wir leiten im nächsten Schritt konkrete Ziele ab – der Fokus liegt jetzt auf
messbaren, branchenspezifischen Datenpunkten.
```

---

## Schritt 12: SMART Goals ableiten (KRITISCH)

```
Danke! Als nächsten, entscheidenden Schritt darf ich dich bitten, von den identifizierten
wesentlichen Themen die top 3-5 auszuwählen und daraus SMART-Ziele abzuleiten.

REFERENZ: Unternehmens-Anker aus Schritt 0:
- [FIRMA] hat [MA-ZAHL] Mitarbeiter und [UMSATZ] Umsatz
- Realismus-Kalibrierung: [Einschätzung aus Schritt 0]

Analysiere: Status Quo von [FIRMA], Branche [BRANCHE], bisherige IRO-Ergebnisse.
Identifiziere die wichtigsten Gaps wo messbare und rentable Ziele möglich sind.

HARTE GRENZEN:
- Maximal 5 Ziele gesamt (Qualität > Quantität!)
- Jedes Ziel: konkreter KPI + Zielzahl + Zeithorizont max. 2 Jahre ab [DATUM]
- Kein Ziel das neue Vollzeitstellen erfordert
- Kein Ziel mit unverhältnismäßigem Mehraufwand gegenüber dem Nutzen

NIEMALS vorschlagen:
- Entwicklung interner digitaler Plattformen oder Software
- Übermäßige Steigerung von Schulungsstunden (z.B. von 2h auf 20h/Jahr)
- Erreichung von Klimaneutralität innerhalb von 2 Jahren
- Ziele die externe Fachkräfte in Vollzeit erfordern
- Alles was ein Unternehmen der Größe [MA-ZAHL] MA in [BRANCHE] nicht realistisch leisten kann

"KEIN ZIEL" IST VALIDE: Falls ein wesentliches Thema bereits gut gemanagt wird und
keine sinnvollen Verbesserungsziele existieren – explizit dokumentieren warum und
Fokus auf andere Themen lenken.

Format:
[Thema 1]
Jetztstand: [Ist-Zustand mit konkreten Zahlen/Referenzen]
- Ziel 1: [KPI] von [Ist] auf [Soll] bis [Q/Jahr]
- Ziel 2: [KPI] um [X%] steigern bis [Q/Jahr]
Begründung: [Warum genau diese Ziele – Bezug auf DM-Score und Unternehmenssituation]

Limit: 3-5 Ziele maximal.
```

---

## Schritt 13: Goals-Tabelle

```
Super, danke! Bitte erstelle eine Übersichtstabelle zur Visualisierung:

| Thema | Ziele | Bis |

Spalte "Ziele": Bullet Points je Ziel (ohne Zeitangabe)
Spalte "Bis": Zeitrahmen je Ziel (z.B. Q2/2026)

Der Leser soll auf einen Blick erkennen: welches Thema, welche Ziele, bis wann.
```

---

## Schritt 14: Maßnahmen entwickeln (KRITISCH)

```
Super! Jetzt entwickle ich als erfahrener Strategic Growth Advisor realistische Maßnahmen
damit [FIRMA] die gesetzten Ziele erreichen kann.

REFERENZ: Unternehmens-Anker:
- [FIRMA]: [MA-ZAHL] Mitarbeiter, [UMSATZ] Umsatz, [BRANCHE]
- Jede Maßnahme muss mit diesen Ressourcen umsetzbar sein

KERNPRINZIPIEN:
- Großer Hebel > viele kleine Aktionen
- Integrierbar in den bestehenden Tagesablauf – keine neuen Vollzeitstellen
- 1 starke Maßnahme je Ziel ist ausreichend wenn sie den Hebel hat
- Alle Maßnahmen mit konkretem KPI zur Erfolgsmessung
- Zeitperspektive: realistisch, ohne Überlastung, Bezug auf [DATUM]

NIEMALS vorschlagen:
- Aufbau einer internen ESG-Abteilung
- Entwicklung eigener digitaler Tools oder Software
- Externe Vollzeitaudits für alle Lieferanten (bei KMUs)
- Alles was neue Vollzeitstellen oder unverhältnismäßiges Budget erfordert

Die Maßnahmen sollen den Unternehmer nicht vom Kerngeschäft ablenken und sofortige
Vorteile bringen. Quartalsweise einordnen – Referenz: heute ist [DATUM].
```

---

## Schritt 15: Maßnahmen-Roadmap

```
Ausgezeichnet! Erstelle aus den Maßnahmen eine übersichtliche Roadmap, gegliedert nach Jahr und Quartal.

Format:
[JAHR]
Q1-Q2
- Maßnahme A
- Maßnahme B
Q3-Q4
- Maßnahme C
Ziele erreicht Ende [JAHR]:
- [Ziel X] ✓

[Nächstes Jahr]
...

Stelle sicher:
- Alle Ziele aus Schritt 12 erscheinen in der Roadmap
- Alle Maßnahmen aus Schritt 14 sind enthalten
- Jedes Jahr endet mit einer Zusammenfassung der erreichten Ziele
```

---

## Schritt 16: Maßnahmen-Ziel-Zuordnung

```
Herzlichen Dank für die Roadmap!

Bitte ordne jetzt dieselben Maßnahmen zu jedem Ziel zu – damit der Geschäftsführer
direkt sehen kann, welche Maßnahme welchem Ziel dient.

WICHTIG: Verwende exakt dieselben Maßnahmen wie in der Roadmap (keine neuen hinzufügen).
Nur die Struktur ändert sich – von zeitlich zu zielorientiert.

Format:
[Ziel 1 mit KPI und Zeithorizont]
  → Maßnahme X (bis Q/Jahr)
  → Maßnahme Y (bis Q/Jahr)

[Ziel 2...]

Herzlichen Dank! Damit ist die Double Materiality Analysis für [FIRMA] vollständig.
```
