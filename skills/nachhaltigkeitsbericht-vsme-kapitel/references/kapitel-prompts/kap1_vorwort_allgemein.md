# Kapitel-Prompts: Vorwort & Kapitel 1

---

## VORWORT DES GESCHÄFTSFÜHRERS

### Daten aus JSON laden
```
meta.gf_name
meta.firma
meta.berichtsjahr
unternehmen.gf_vorwort_zitat
esg_ziele_massnahmen.ziele[0..2]  ← Top-3 Ziele
```

### Struktur (fix, ~300 Wörter)
1. Persönliche Eröffnung (1 Satz)
2. Was dieser Bericht darstellt (2-3 Sätze)
3. Was das Unternehmen bereits erreicht hat (2-3 Sätze, aus JSON)
4. Die 2-3 wichtigsten Ziele (aus JSON)
5. Dank an Stakeholder (1-2 Sätze)
6. Unterschrift: [GF-Name], Geschäftsführer, [Firma]

### Prompt
```
Schreibe das Vorwort des Geschäftsführers für den Nachhaltigkeitsbericht
[BERICHTSJAHR] der [FIRMA].

Ton: Persönlich, erste Person Singular ("Ich freue mich..."), warm aber sachlich.
Keine Werbesprache. Keine Superlative ohne Beleg.

GF-Name: [meta.gf_name]
Kernzitat/Ton aus Interview: [unternehmen.gf_vorwort_zitat]
Top-Ziele die erwähnt werden sollen:
  - [ziele[0].beschreibung] bis [ziele[0].ziel_datum]
  - [ziele[1].beschreibung] bis [ziele[1].ziel_datum]
  - [ziele[2].beschreibung] bis [ziele[2].ziel_datum]

Wichtig:
- Das ist der ERSTE Nachhaltigkeitsbericht des Unternehmens → darauf eingehen
- Kein VSME-Standard-Jargon im Vorwort
- Ende mit vollständiger Unterschriftenzeile
```

### Platzhalter-Behandlung
- `gf_name` = null → `[DATENPUNKT FEHLT: Name Geschäftsführer]`
- `gf_vorwort_zitat` = null → Ton aus Firmenpräsentation/Homepage ableiten
- Keine Ziele vorhanden → generisches Vorwort ohne Zielnennung

---

## KAPITEL 1.1: UNTERNEHMENSPROFIL UND -HISTORIE

### Daten aus JSON laden
```
meta.firma, meta.rechtsform, meta.gruendungsjahr
meta.hauptsitz, meta.weitere_standorte
meta.ma_gesamt_fte, meta.umsatz_eur
unternehmen.geschaeftstätigkeit_text
unternehmen.hauptprodukte
unternehmen.maerkte
unternehmen.kunden_beispiele
unternehmen.meilensteine
unternehmen.wertschoepfungskette_*
```

### Struktur (~400–500 Wörter)
1. Eröffnungssatz: Firma, Gründung, Rechtsform, Sitz
2. Geschäftstätigkeit & Kernprodukte (aus JSON, wörtlich bevorzugen)
3. Märkte & Kunden
4. Wichtige Meilensteine (als Bullet-Liste mit Jahreszahlen)
5. Wertschöpfungskette (Upstream → Operations → Downstream)

### Prompt
```
Schreibe den Abschnitt "Unternehmensprofil und -historie" für den
Nachhaltigkeitsbericht der [FIRMA].

Verwende ausschließlich folgende Daten — nichts ergänzen oder erfinden:

Basisdaten:
  Gegründet: [meta.gruendungsjahr] | Sitz: [meta.hauptsitz]
  Rechtsform: [meta.rechtsform] | Mitarbeiter: [meta.ma_gesamt_fte]
  Umsatz: [meta.umsatz_eur] (falls verfügbar, sonst weglassen)
  Weitere Standorte: [meta.weitere_standorte]

Geschäftstätigkeit (wörtlich aus Quelle übernehmen, leicht redigieren):
  [unternehmen.geschaeftstätigkeit_text]

Hauptprodukte/-dienstleistungen:
  [unternehmen.hauptprodukte]

Märkte und Kunden:
  [unternehmen.maerkte]
  Referenzkunden: [unternehmen.kunden_beispiele]

Meilensteine:
  [unternehmen.meilensteine]

Wertschöpfungskette:
  Upstream: [unternehmen.wertschoepfungskette_upstream]
  Operations: [unternehmen.wertschoepfungskette_operations]
  Downstream: [unternehmen.wertschoepfungskette_downstream]

Format: Fließtext mit einer Meilenstein-Bullet-Liste.
Ton: Sachlich, faktenbasiert, aus Unternehmensperspektive (wir/das Unternehmen).
```

---

## KAPITEL 1.2: WARUM EIN NACHHALTIGKEITSBERICHT?

### Typ: Template — nur Firmenname anpassen

### Prompt
```
Passe folgenden Template-Text für [FIRMA] an.
Ersetze nur: Firmenname, GF-Name ([meta.gf_name]).
Füge ein wenn vorhanden: spezifische Branchenbezüge aus [unternehmen.branche].
Ändere sonst NICHTS am Text.

--- TEMPLATE-BEGINN ---
Die Erstellung des ersten Nachhaltigkeitsberichts der [FIRMA] basiert auf der
Überzeugung der Geschäftsführung, dass Nachhaltigkeit und gesellschaftliche
Verantwortung langfristig nicht nur ethische bzw. ökologische, sondern auch
wichtige wirtschaftliche Erfolgsfaktoren sind.

Als Unternehmen, das in einem sich rasch wandelnden Marktumfeld agiert,
erkennen wir die Notwendigkeit, unsere Nachhaltigkeitsleistungen transparent
zu kommunizieren. Dieser Bericht richtet sich an unsere Kunden, Mitarbeitenden,
Partner und alle Interessierten, die mehr über unser Engagement erfahren möchten.

Mit dem Anspruch, ein Best-Practice-Beispiel in unserer Branche zu werden,
möchten wir nicht nur den aktuellen Anforderungen gerecht werden, sondern auch
zukunftsweisende Lösungen für die Herausforderungen der nachhaltigen
Unternehmensführung und der CO₂-Reduktion entwickeln.

Unsere Nachhaltigkeitsstrategie ist daher weniger eine Reaktion auf externe
Anforderungen, sondern ein elementarer Bestandteil unserer langfristigen
Unternehmensstrategie.
--- TEMPLATE-ENDE ---
```

---

## KAPITEL 1.3: AUSGANGSPUNKT — STATUS-QUO-ERHEBUNG

### Daten aus JSON laden
```
wesentlichkeitsanalyse.vsme_erfuellungsquote_prozent
qualitative_texte.status_quo_beschreibung
datenstatus.verifizierte_felder
meta.firma
```

### Prompt
```
Schreibe den Abschnitt "Ausgangspunkt: Status-Quo-Erhebung" für [FIRMA].

Verwende diese Daten:
  VSME-Erfüllungsquote: [vsme_erfuellungsquote_prozent]%
  Status-Quo-Beschreibung (aus IRIS/DWA): [status_quo_beschreibung]

Falls vsme_erfuellungsquote_prozent = null:
  Schreibe: "Im Rahmen der Status-Quo-Analyse wurde die aktuelle
  Nachhaltigkeitsperformance von [FIRMA] systematisch erhoben."
  (Keine Prozentzahl nennen wenn nicht vorhanden)

Struktur:
1. Was wurde erhoben und wie (1 Abs.)
2. Ergebnisse der VSME-Analyse (mit Quote wenn vorhanden)
3. Identifizierte Stärken (aus status_quo_beschreibung)
4. Identifizierte Lücken / Entwicklungspotenziale (aus status_quo_beschreibung)
5. Überleitung zu den folgenden Kapiteln (1-2 Sätze)
```

---

## KAPITEL 1.4: ENTWICKLUNG DER ESG-STRATEGIE MIT GREENONION

### Typ: Template — nur Firmenname anpassen

### Prompt
```
Passe folgenden Template-Text für [FIRMA] an.
Ersetze nur den Firmennamen. Ändere sonst nichts.

Falls [qualitative_texte.entwicklung_mit_greenonion] vorhanden:
Verwende stattdessen diesen Text (redigieren erlaubt, Inhalt nicht verändern).

--- TEMPLATE-BEGINN ---
Um die ESG-Strategie der [FIRMA] strukturiert und zukunftsorientiert zu gestalten,
haben wir mit dem Beratungsunternehmen GreenOnion zusammengearbeitet. Gemeinsam
wurden bestehende Prozesse analysiert, Verbesserungspotenziale identifiziert und
konkrete Maßnahmen entwickelt.

GreenOnion unterstützte dabei mit einem strukturierten Prozess: von der ersten
Status-Quo-Erhebung über die Stakeholder- und Wesentlichkeitsanalyse bis zur
Definition konkreter ESG-Ziele und Maßnahmen. Das Ergebnis ist eine
praxisorientierte Nachhaltigkeitsstrategie, die auf den spezifischen
Gegebenheiten und Möglichkeiten der [FIRMA] aufbaut.
--- TEMPLATE-ENDE ---
```
