# Audit, Optimierung und Nachmessung

Für konkrete Modellrechnungen die jeweils gültigen Notion-Regeln „Modell Schlagzahl“ und den MAMA-Rechenstand abgleichen. Diese Arbeitshilfe ordnet die Prüfung. Sie ersetzt keine freigegebene Formel. Bei offenen Voraussetzungen zuerst [Übergabe](uebergabe.md) lesen.

## 1. Audit auswerten

**Ertrags-Check.** Prüfe, welche Fragen die Felder tatsächlich tragen. Je nach Lieferung offene Angebote nach Alter und Status, Abschlussquote entschiedener Fälle, Preisalter, Rabatte, Gutschriften, Kleinaufträge, Zahlungstage, Kundenkonzentration und ruhende Kunden auswerten. Zu jeder Kennzahl Zeitraum, Grundgesamtheit, Fallzahl, Ausschlüsse und Herkunft nennen. Offene Angebote sind weder Absagen noch gesicherte Aufträge. Bei kleinen Gruppen keine Scheingenauigkeit. Ein fehlender Gesamtwert bleibt offen, auch wenn Teilwerte berechenbar sind.

**Prozessaufnahme.** Den Betrieb die fünf bis sechs wichtigsten Schritte selbst schildern lassen. Von der Anfrage über Angebot, Entscheidung, Lieferung und Rechnung bis zum Zahlungseingang verfolgen. Bei Bedarf weitere Schritte ergänzen. Pro Schritt erfassen:

- intern oder extern, zuständiges Team, Bezugsgröße Anfrage oder Auftrag, Häufigkeit, Reihenfolge und parallele Arbeit,
- reine Bearbeitung eines einfachen und aufwendigen Falls, Rückfragequote, Zusatzarbeit je Rückfrage, Wartezeit und Ursache,
- Personen, Vollzeitäquivalente und Anteil der Teamzeit für den Schritt, Herkunft und Unsicherheit jeder Angabe.

Kalendertage aus Datumsfeldern zählen. Übergaben aus Mails nur mit validierter Messung für den sichtbaren Kanal darstellen. Aktive Arbeitszeit auch in 1b im Interview als Spanne erheben. Mit einer Handstichprobe von 30 Vorgängen die Angaben und Kanäle prüfen, bei entscheidender Unsicherheit eine Zeitstichprobe erwägen. Häufigkeitsgewichtete Aktivitätszeiten nicht ein zweites Mal gewichten. Aktivitäten und Prozesssummen nicht addieren. Summierte Abschnittsmediane als solche ausweisen.

**Kapazität.** Prüfe Zeitanteile je Team auf höchstens 100 Prozent. Überlastung mit dem Betrieb klären. Auslastung erst ab drei Personen, sonst belastbare Gruppe oder keine Ausweisung. Keine Einzelpersonen bewerten. Freie Kapazität hängt von Fallmix, tatsächlichem Teamanteil und aktiven Stunden ab. Wartezeit ist keine Arbeitszeit. Bei auftragsbezogenen Schritten auf vergleichbare Bezugsgrößen umrechnen.

Je internem Schritt verfügbare Jahresstunden durch Arbeit je Fall und Fallanteil teilen. Das Minimum begrenzt den Ablauf. Heutigen Spielraum, zusätzliche Kapazität durch eine Änderung und tatsächlich lieferbare Aufträge auseinanderhalten. Prüfe, ob die gezählten Angebote die eingegangenen Anfragen repräsentieren. Fehlende Anfragen nicht aus der Angebotsliste erfinden. Prüfe auch Fachstellen, Nachfrage und Produktion. Ein enger Schritt im Vertrieb begründet allein keine Investition.

## 2. Zwei Handlungsoptionen vergleichbar machen

Für jede relevante Alternative einschließlich „nichts ändern“ Ziel, Ausgangswert, Annahme, Wirkweg, Aufwand, begrenzende Bedingung, Gegenbeleg und Messgröße zeigen. Zuerst Vereinfachen, Weglassen, Parallelisieren oder Übergaben klären. Danach vorhandene Funktionen, Fremdwerkzeug und gegebenenfalls Digitalen Mitarbeiter beurteilen. Eigeninteresse offenlegen. Erst aufgrund der Prüfung priorisieren.

Beispiel für die Entscheidung: Wenn die Rückfragen vor allem bei unvollständigen Anfragen entstehen, Eingangsdaten und Übergabe prüfen. Wenn sie fast nur bei Sonderkonstruktionen auftreten, Standard- und Sonderfälle getrennt bewerten. Ein beschleunigter Vertrieb schafft ohne freie Lieferkapazität keinen belegten Mehrertrag. Welche Beobachtung würde die Priorität umkehren?

**Wirtschaftliche Prüfung**

- Frei werdende Stunden einmal im Stundenkonto führen. Belegten Ertrag je nutzbarer Stunde, verfügbare Kapazität und Realisierungsquote berücksichtigen. Konkrete Verwendung oder nachweislich entfallende geplante Einstellung bzw. Leiharbeit belegen. Andernfalls bleiben Stunden eine Kapazitätsangabe.
- Vorgezogener Umsatz zählt nur mit dem Zeitwert der internen Verkürzung. Externe Wartezeit und freigesetzte Liquidität gesondert darstellen. Nicht den gesamten Umsatz, Liquiditätsbetrag oder theoretischen Lohn als Gewinn ansetzen.
- Ertragssicherung und zusätzliches Geschäft trennen. Preispflege nach eigener Anpassungsrate als Vergleich vor Mengenreaktion und Kundenentscheidung kennzeichnen. Keine zweite Multiplikation oder Doppelzählung mit bestehenden Hebeln. Offene Bestände einmalig, wiederkehrende Zuflüsse nur bei belegter Periodik. Fehlende Liefergrenze bedeutet unbekannt.
- Einrichtung, Beratung, internen Aufwand, Investition und Betrieb berücksichtigen. Im Modell über drei Jahre Kern-Barwert, Gewinnschwelle je genutzter Stunde und tragbare Anfragen separat ausweisen. Bei Simulation P50, P10 und Wahrscheinlichkeit eines negativen Barwerts zeigen, P90 in den Anhang. Streuung der Annahmen mit Eingaben und Abhängigkeiten erklären. Keine Prognosesicherheit behaupten.
- Zeit und Trefferquote können beide vom Auftragsmix abhängen. Vorher und nachher allein belegt keinen Markteffekt. Risiko, Akquiseoptionen und Investitionsvariante vom Kern abgrenzen.

**Im Repo nachsehen.** `src/pruefe_standard.py` prüft und zählt, `src/go_ist_bericht.py` und `src/ist_bericht_vorlage.html` liefern das Ist-Bild. `src/profiles.py` prüft eine vorgegebene Reihenfolge, `src/model4.py` rechnet das Modell, `src/sim4.py` die Szenarien. Keine automatische wirtschaftliche Priorisierung aus der Auslastung behaupten. Für eine gesondert beauftragte Befundübernahme den README-Ablauf zu 4.6, `src/go_ertrag_modell.py` und `standard/ertrag-vertraege/` prüfen. Mandant, Eingabe, Modellbetrieb und Messung müssen zusammenpassen. Ein Anfrage-Szenario ändert nicht automatisch den Kernwert. Keine Eingabedatei überschreiben.

## 3. Ergebnis, Umsetzung und Nachmessung

Eine Fachperson des Kunden prüft Zahlen und Ablauf vor dem Ergebnisgespräch. Korrekturen mit Herkunft vermerken. Geschäftsführung und Finanzverantwortlichen eine klare Entscheidung vorlegen. Was zuerst tun, weshalb vor der Alternative, welche Unsicherheit bleibt, was kostet die Umsetzung und woran erkennt man den Erfolg? Eine offene Annahme durch den kleinsten sinnvollen Prüfauftrag ersetzen.

Für Stufe 2 je gewählter Maßnahme Ausgangswert, Prozessänderung, Sollzeit, Verantwortlichen, Aufwand, Verwendung gewonnener Kapazität, Stichtag und Messweg festlegen. Bei Digitalen Mitarbeitern zusätzlich Rolle, Freigaben, Eskalation, Pflege und Rückfall auf manuelle Bearbeitung klären. Umsetzung und Aktivierung gesondert beauftragen.

Für Stufe 3 die gleiche Definition, Fallauswahl und Messmethode verwenden. Nach Angebotsstand monatliche Frühindikatoren, Nachmessung frühestens ab Woche 9. Durchlaufzeit und Zählgrößen im Kern ab sechs Monaten gegen die eigene Historie und ihre Schwankung prüfen. Fallmix und andere Veränderungen offenlegen. Für Markteffekte Zufallszuteilung oder einzeln gebuchte Fälle nach Modellregel 4 prüfen. Sonst als Bandbreite offenlassen. Tatsächliche Nutzung freier Stunden berichten. Die geprüfte Nachmessung bildet den Ausgangspunkt des nächsten Audits.

**Nur bei konkreter nachhaltiger Investition.** ROSI als zusätzliche Variante prüfen. Nachfragebezug über `nachhaltigkeit_bezug`, Zugang, Nachweis oder Präferenz belegen. Wirkweg und verfügbare Kapazität prüfen. Zusätzlichen Barwert als Differenz zum Kern und Quote bezogen auf die Investition gesondert ausweisen. Keine vierte Produktstufe und keine automatische Zurechnung von Umsatz.
