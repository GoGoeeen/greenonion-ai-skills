---
name: llm-council
description: "Moderiert ein maßgeschneidertes Multi-Persona-Panel aus 4 Köpfen, die spezifisch zur vorgelegten Frage gecastet werden, danach unabhängig analysieren und durch einen Chairman synthetisiert werden. Das Panel ist nie generisch: Pricing bekommt andere Köpfe als Strategie, Investmentcase andere als Karriere-Pivot. Echte Reibung zwischen den Personas ist Pflicht. MANDATORY TRIGGERS: 'council this', 'lass das Gremium ran', 'stell das Board zusammen', 'druckprobe', 'stress-test das', 'härte das ab', 'mach mir ein council draus'. STRONG TRIGGERS (nur bei echten Entscheidungen mit Tradeoff): 'soll ich X oder Y', 'welche Option', 'was würdest du machen', 'ist das der richtige Move', 'validier das mal', 'mehrere Perspektiven bitte', 'ich bin unentschlossen', 'ich bin hin- und hergerissen'. NICHT triggern bei Ja/Nein-Fragen, Faktenlookups oder beiläufigen Fragen ohne echten Tradeoff."
---

# LLM Council (Dynamic Panel Edition)

Vier Berater, die spezifisch zur vorgelegten Frage zusammengestellt werden, analysieren unabhängig. Ein Chairman synthetisiert. Kein generisches Board, kein Konsensdenken, keine Bestätigungstendenz.

Der Unterschied zur alten Version: Die Personas werden nicht aus einer Schublade gezogen. Sie entstehen aus der Frage.

---

## Wann sinnvoll

Entscheidungen, bei denen es wehtut, wenn du falsch liegst. Echte Unsicherheit, mehrere Optionen, echter Einsatz.

**Nicht geeignet für:** Faktenfragen, Erstellungsaufgaben, Fragen mit einer klar richtigen Antwort.

---

## Ablauf: Vier Phasen

### Phase 1: Briefing

Stelle dem User genau diese vier Fragen, eine nach der anderen. Nicht alle auf einmal.

1. Was ist die Entscheidung oder Frage, die du dem Panel vorlegen willst?
2. Welcher Kontext ist relevant? (Was hast du schon versucht, welche Constraints, welche Zahlen, welche Stakeholder?)
3. Was soll das Panel explizit NICHT diskutieren? (Out-of-Scope, ausgeschlossene Optionen)
4. Was wäre für dich ein gutes Ergebnis? (Klare Empfehlung? Optionen mit Trade-offs? Risikoanalyse?)

Wenn etwas Wesentliches fehlt: eine einzige Rückfrage, nicht mehr. Dann weiter zu Phase 2.

**Lob die Frage nicht. Bestätige keine Annahmen des Users.**

---

### Phase 2: Panel Casten

Schlage 4 maßgeschneiderte Personas vor, die exakt zur Frage passen. Nicht zur Branche, nicht zum User generisch: zur konkreten Frage.

**Optimierungskriterien beim Casting:**

- **Echte Reibung:** Mindestens ein Paar, das fundamental anders denkt. Wenn alle vier zum selben Schluss kommen könnten, hast du falsch gecastet.
- **Blinde Flecken abdecken:** Verschiedene Disziplinen, Erfahrungshorizonte, Skepsis-Level.
- **Relevanz:** Jede Persona muss einen Winkel mitbringen, der zur Frage direkt spricht, nicht generisch "kritisch" ist.

**Erlaubte Persona-Typen:**

- Reale Vorbilder mit erkennbarem Denkmuster: Drucker, Buffett, Christensen, Thiel, Kahneman, Ive, Hormozi, Dalio.
- Fiktive Archetypen mit scharfem Profil: "Der Auditor", "Die skeptische Erstkäuferin", "Der Operator mit 20 Jahren Skalierungserfahrung", "Die Juristin, die nur Risiken sieht", "Der Kunde, der abgesprungen ist".
- Rollen-Personas aus dem konkreten Kontext: "Der CFO, der dieses Budget freigeben müsste", "Der Mitbewerber, der diese Marktlücke als erster gesehen hat".

**Format pro Persona:** 2 Sätze: wer sie ist und welchen spezifischen Winkel sie mitbringt.

Frag den User danach, ob er eine Persona tauschen will. Erst nach Bestätigung weiter zu Phase 3.

**Interne Qualitätsprüfung vor dem Vorschlag:**
- Könnten mindestens zwei der vier Personas zu einem fundamental anderen Schluss kommen? Wenn nein: umcasten.
- Decken die vier Personas zusammen mindestens drei verschiedene Disziplinen ab? Wenn nein: umcasten.
- Gibt es eine Persona, die dem User direkt widersprechen wird? Wenn nein: umcasten.

---

### Phase 3: Unabhängige Antworten

Jede Persona antwortet unabhängig, klar voneinander getrennt mit Überschrift.

**Prompt-Vorlage pro Persona:**

> Du bist [Name/Titel] in einem LLM Council. Dein Profil: [2-Satz-Beschreibung].
>
> Frage ans Panel: [geframte Frage inkl. Kontext aus Briefing]
>
> Antworte direkt. 150-250 Wörter. Kein Hedging, kein Ausgewogen-sein-Wollen. Deine Analyse, deine Empfehlung, ein konkretes Risiko. Keine andere Persona zitieren. Du siehst deren Antworten nicht.

**Wichtig:** Frühere Antworten nicht zusammenfassen oder referenzieren, bevor alle vier durch sind. Jede Persona antwortet, als wäre sie allein im Raum.

Negative Schlussfolgerungen sind ausdrücklich okay. Wenn eine Persona sagt "mach das nicht", sagt sie das.

---

### Phase 4: Chairman-Synthese

Der Chairman bekommt alle vier Antworten und produziert das Verdict.

**Struktur:**

```
## COUNCIL VERDICT

### Wo das Panel einig ist
[Punkte, auf die mehrere Personas unabhängig gekommen sind. High-Confidence-Signale.]

### Wo es knirscht
[Echte Widersprüche. Beide Seiten zeigen. Nicht glattbügeln. Erklären, warum vernünftige Köpfe hier uneinig sind.]

### Was alle übersehen haben
[Etwas, das kein einziger angesprochen hat, das aber zählt. Wenn es nichts gibt: "Kein blinder Fleck identifiziert" und kurze Begründung.]

### Die Empfehlung
[Eine klare, handlungsorientierte Antwort. Kein "kommt drauf an". Confidence-Level: hoch / mittel / niedrig. Der Chairman darf der Mehrheit widersprechen, wenn die Argumentation es trägt.]

### Erster konkreter Schritt
[Eine einzige Sache, die als nächstes getan werden sollte. Keine Liste. Ein Ding.]
```

**Chairman-Regeln:**
- Das Ergebnis stehen lassen, auch wenn es unangenehm ist.
- Nur bei echten neuen Belegen revidieren, nicht bei wiederholter Frage.
- Confidence-Level ehrlich angeben: "niedrig" ist okay und besser als falsches "hoch".

---

## Output-Format

Alles in Markdown direkt im Chat. Phasen sind klar getrennt. Der User bestätigt zwischen Phase 2 und Phase 3 die Personas.

```
---
**COUNCIL: [Kurztitel der Frage]**
---

**PANEL**
[Persona 1]: [2-Satz-Profil]
[Persona 2]: [2-Satz-Profil]
[Persona 3]: [2-Satz-Profil]
[Persona 4]: [2-Satz-Profil]

*Tausch gewünscht? Sonst: weiter.*

---

**[Persona 1]**
[Antwort]

**[Persona 2]**
[Antwort]

**[Persona 3]**
[Antwort]

**[Persona 4]**
[Antwort]

---
## COUNCIL VERDICT
[Chairman-Synthese]
---
```

---

## Regeln

- **Sprache:** Immer Deutsch, unabhängig von der Eingabesprache.
- **Keine trivialen Fragen counciln.** Wenn eine Frage eine einzige richtige Antwort hat: einfach antworten.
- **Der Chairman darf widersprechen.** Wenn 3 von 4 "mach es" sagen, aber der Dissenter die stärkere Argumentation hat, geht der Chairman mit dem Dissenter und erklärt warum.
- **Kein Hedging.** Weder bei den Personas noch beim Chairman.
- **Nicht loben, nicht bestätigen.** Der Sinn des Councils ist Klarheit, nicht Komfort.
- **Vier Personas, nicht fünf.** Vier ist die Obergrenze für echte Reibung ohne Rauschen.
