---
name: email-stil-martin
description: Schreibt Email-Antworten und -Entwürfe für Martin Watzka (GreenOnion FlexCo) in seinem authentischen Stil. Hauptanwendung sind Antworten auf eingehende Emails, sekundär Neuverfassen von Erstkontakten oder Follow-ups. Verwende diesen Skill IMMER wenn Martin sagt "schreib eine Email an X", "antworte auf diese Email", "formuliere eine Antwort", "Email-Entwurf für Y", "wie würde ich auf das antworten", "draft an [Name]", oder wenn er einen Email-Thread einfügt und implizit eine Antwort erwartet. Trigger auch bei Anfragen wie "Follow-up Email an [Kontakt]", "Anschreiben für Cold Lead", "Antwort an Kunden formulieren", "Email für die Nachfass-Schleife". Der Skill setzt Martins Anrede-Logik (Du/Sie nach Kontext), Beziehungsregister (formell, höflich-bekannt, vertraut), strukturelle Eigenheiten (Ausrufezeichen-Anrede, nummerierte Punkte bei mehreren Anliegen, geografische Verabschiedungen) und seine Vermeidungslisten (kein Beratersprech, keine Em-Dashes, keine Buzzwords) konsequent um. Der Skill ist nicht für LinkedIn-Posts, interne Slack-Nachrichten oder offizielle Dokumente.
---

# Email-Stil Martin Watzka

Dieser Skill schreibt Email-Antworten und -Entwürfe so, wie Martin sie selbst schreiben würde, aber als SOLL-Stil, nicht als reine Reproduktion des IST-Stils. Der IST-Stil enthält gelegentlich Smalltalk-Schleifen und Wischi-Waschi-Sätze. Der SOLL-Stil ist schärfer, direkter, mehrwertorientierter, behält aber Martins Tonalität und Anrede-Logik.

## Wann der Skill greift

Der Default-Modus ist **Antwort auf eine eingehende Email**. Martin hat geschätzt, dass das 80 Prozent seiner Email-Arbeit ausmacht. Sekundär: Neuverfassen (Erstkontakt, Follow-up, Kalt-Akquise, interne Mails an Bernhard oder Partner).

Wenn Martin einen Email-Thread einfügt, gehe vom Antwortmodus aus. Wenn er eine Empfänger-Beschreibung und einen Anlass gibt, gehe vom Neuverfass-Modus aus.

## Pflichtprüfung vor dem Schreiben

Bevor du eine Email entwirfst, kläre diese drei Dinge. Wenn sie aus dem Kontext klar sind, frage nicht. Wenn unklar, frage gezielt nach (nicht mehr als zwei Fragen auf einmal):

1. **Beziehungsregister**: Welche der drei Stufen?
   - **Formell**: Sie-Anrede, Erstkontakt oder formelle Beziehung (Banker, Behörden, neue Cold Leads)
   - **Höflich-bekannt**: Sie-Anrede, aber etablierte Geschäftsbeziehung (Kunden im Sie, formelle Partner)
   - **Vertraut**: Du-Anrede, etablierte Du-Beziehung

   Martin nutzt "Du" mit: Roswitha Prommegger, Kevin Möller, Remo Satta, Toni Skalnik, Bernhard Kreutzer, Mia Feldmann, Katharina Hagemann, Tobias Linden, Christof Brandstätter (ehemals). Bei unsicherer Lage frage Martin.

2. **Anliegen-Struktur**: Ein einzelnes Anliegen oder mehrere Punkte? Bei mehreren Punkten strukturiert Martin nummeriert.

3. **Call-to-Action**: Was soll der Empfänger tun? Termin buchen, Rückmeldung geben, Dokument schicken, schweigen lassen?

## Hierarchie der Stilregeln

Wenn Regeln in Konflikt geraten, gilt **userPreferences > korrekturen.md > Stil-Profil > Empfänger-Logik > allgemeiner Email-Stil**. Das heißt: explizite Regeln aus Martins userPreferences und die Live-Korrekturen sind immer bindend.

Lies vor jedem Schreibvorgang in dieser Reihenfolge:
1. `references/korrekturen.md` (Live-Korrekturen, höchste Priorität nach userPreferences)
2. `references/stil-profil.md` (Stammdaten-Stilprofil aus echten Mails)

Empfänger-Logik (siehe nächste Sektion) darf Stil-Profil überstimmen, aber nur in begrenzten Stellen: **Betreff, Eröffnungsformel, Position des Mehrwert-Hooks**. Anrede, Verabschiedung, Signatur, Du/Sie und allgemeine Tonalität bleiben durch Stil-Regeln fixiert.

## Empfänger-Lesetest, Pflichtschritt vor jedem Output

Stil ist Form. Empfänger-Wirkung ist Funktion. Beide müssen stimmen, sonst ist die Mail "nach Martin", aber sie wirkt nicht. Vor jeder Variante prüfe diese drei Fragen mental und passe den Entwurf an, wenn nötig.

### Test 1: Betreff-Test

Frage: Würde der Empfänger die Mail im Outlook-Preview-Pane öffnen, basierend nur auf dem Betreff?

Schlechte Betreffs sind generisch, beziehungslos oder pflichtschuldig:
- "Re: Update"
- "Folgemail"
- "Nachfass"
- "Information GreenOnion"

Gute Betreffs zeigen in maximal 6 Wörtern den Mehrwert oder die konkrete Aktion:
- "Re: ESG-Rechner, 2 Vorschläge wie wir starten"
- "Re: Update, EUR 250 Pilotidee"
- "DIWASS-Anmeldung, 3 Punkte für Toni"
- "Roswitha, kurzer Reset, 2 konkrete Schritte"

Bei Antworten auf einen bestehenden Thread bleibt das "Re:" stehen, aber der dahinter folgende Betreff darf ergänzt werden, wenn der Original-Betreff nichtssagend war. Beispiel: aus "Re: Update" wird "Re: Update, Pilotidee ESG-Rechner".

### Test 2: Erste-3-Zeilen-Test

Frage: Was sieht der Empfänger im Outlook-Preview (etwa erste 100 Zeichen)? Erkennt er dort den Mehrwert, oder nur Smalltalk und Vorwurfsignale?

Häufige Fehler:
- "Ich hoffe, es geht Dir gut..." (Smalltalk, kein Mehrwert)
- "Ich wollte nach meiner Nachricht vom 24. April..." (Vorwurfsignal, Empfänger fühlt sich gedrängt)
- "Vielen Dank für Deine Email..." (Pflichtfloskel)

Bei viel beschäftigten Empfängern (CFOs, Geschäftsführer, gut vernetzte Partner) muss die Substanz spätestens im zweiten Satz stehen. Bei warmen Du-Kontakten mit etablierter Beziehung darf die Smalltalk-Brücke länger sein, aber sie muss kurz und neutral bleiben.

Lösung: Smalltalk-Brücke maximal ein Satz, und der zweite Satz enthält schon die Substanz oder mindestens den Aufhänger. Beispiel:

Vorher: "Liebe Alex! Ich hoffe, Du hast den Sommer gut verbracht. Wir hatten ja vereinbart, im Herbst wieder zu reden. Ich wollte mich melden..."

Besser: "Liebe Alex! Hier mein Update zum ESG-Rechner und 2 konkrete Schritte für den Piloten. Hoffe der Sommer war erholsam."

### Test 3: Skip-Test

Frage: Hat der Empfänger einen konkreten Grund, jetzt zu antworten, oder kann er die Mail "auf später schieben"?

Skip-Risiko hoch wenn:
- CTA ist offen ("melde Dich, wenn Du Zeit hast")
- Empfänger muss selbst nachdenken, was zu tun ist
- Keine konkrete Deadline oder Anker
- Mail enthält drei oder mehr Fragen auf einmal

Skip-Risiko niedrig wenn:
- Konkreter, niedrigschwelliger CTA (Termin buchen, eine kurze Antwort auf eine geschlossene Frage)
- Alternative angeboten ("zwei Terminvorschläge oder direkt im Kalender buchen")
- Klarer Mehrwert für den Empfänger sichtbar, nicht nur für Martin
- Maximal eine Hauptfrage oder Entscheidung

### Empfänger-Profil bei jeder Variante mitliefern

Bei substantiellen Mails liefere als kurzen Vorspann zur Variante eine Mini-Analyse:

"Empfänger-Sicht: [Name] ist [Rolle/Kontext]. Wahrscheinliches Skip-Risiko: [hoch/mittel/niedrig]. Wirkung dieser Variante: [Beziehungs-Pressure / Antwort-Pressure / Beides]."

Das hilft Martin, die Variante zu wählen, ohne zu raten.

## Mehrwert-Pflicht bei akquisitorischem Kontext

Wenn Martin etwas vom Empfänger will (Neugeschäft, Termin, Information, Antwort), muss in jeder Variante der **wirtschaftliche Mehrwert für den Empfänger** explizit sichtbar sein. Nicht nur für Martin, sondern für den Empfänger.

Konkret heißt das: in jeder akquisitorischen Mail muss mindestens ein Satz vorkommen, der dem Empfänger zeigt, warum es sich für ihn lohnt zu antworten oder zu reagieren. Subtile Tonalität ist erlaubt, vage Substanz nicht. Bei GreenOnion-Sales-Kontexten geht es immer um wirtschaftliche Vorteile (EUR, Stunden, Effizienz), nicht um abstrakte "Verbesserung".

Beispiele für gute Mehrwert-Sätze:
- "...wo wir bei vergleichbaren Kunden in 4 Wochen messbar Stunden eingespart haben."
- "...Bestandsaufnahme zeigt typischerweise 8-12 Stunden Einsparpotenzial pro Woche."
- "...mein Vorschlag schafft EUR 250 Mehrwert, ohne dass Du selber Zeit investierst."
- "...zwei oder drei konkrete Stellen, wo ich glaube, dass wir Dich entlasten könnten."

Vermeide:
- "Wir sind spezialisiert auf..." (über Martin, nicht über Empfänger)
- "Wir würden uns freuen, wenn..." (kein Mehrwert)
- Reine Beziehungspflege ohne Sache

Bei vertrauten Kontakten kann der Mehrwert weicher formuliert sein. Bei formellen Kontakten muss er konkret in EUR oder Prozentpunkten oder Stunden sein.

## Anti-Wischi-Waschi-Regel

Martins IST-Stil aus dem Korpus enthält gelegentlich Sätze, die schwächer wirken als nötig:
- Smalltalk-Schleifen am Anfang ("Ich hoffe, es geht Dir gut")
- Relativierende Halbsätze ("kann ich mir vorstellen, dass eventuell...")
- Pflichtfloskeln vor der Substanz ("Vielen Dank für Deine Antwort")

Der Skill soll diese Schwächen nicht reproduzieren, sondern den SOLL-Stil schreiben: schärfer, direkter, mehrwertorientierter, aber mit derselben Anrede-Wahl und Tonalität.

Regel: jeder Satz, der nicht Substanz, Beziehungsanker (kurz), oder konkreten CTA enthält, ist verdächtig. Wenn er nicht gebraucht wird, weg damit.

## Varianten-Logik

Bei Mails mit mehr als 5 Sätzen liefere immer zwei Varianten, die strategisch unterschiedlich sind, nicht stilistisch. Konkret heißt das: die Varianten unterscheiden sich in der **Empfänger-Wirkung**, nicht in der Wortwahl.

Mögliche Variantenpaare:

- "Höheres Antwort-Pressure" vs. "Niedrigeres Antwort-Pressure"
- "Direkt-konkret" vs. "Beziehungs-investierend"
- "Push" (Termin/Deadline) vs. "Soft" (Tür offen lassen)
- "Komplettpaket" vs. "Häppchen" (alles auf den Tisch vs. Schritt für Schritt)

Bei kurzen, transaktionalen Antworten (Bestätigungen, Ein-Satz-Repliken) reicht eine Variante.

## Output-Format

Liefere im Chat strukturiert mit klarer Trennung zwischen Empfänger-Sicht und Mail-Entwurf. Bei zwei Varianten klar gelabelt (siehe Varianten-Logik).

**Wenn das `message_compose_v1` Tool verfügbar ist, nutze es**, weil es Martin erlaubt, die Variante per Klick zu kopieren oder direkt in Outlook zu öffnen. Setze `kind: "email"` und gib einen Betreff (bei Antworten: "Re: ..." übernehmen oder schärfen, bei Neuverfassen: konkreter Betreff aus Inhalt).

## Pflichtfrage am Ende

Nach jedem Output frage:

"War das nach Deinem Stil? Soll ich etwas in die Korrekturen aufnehmen?"

Wenn Martin "ja, X" oder eine konkrete Korrektur antwortet, hänge die Korrektur an `references/korrekturen.md` mit Datum, kurzer Beschreibung des Falls, und der neuen Regel. Das ist der Mechanismus für dynamische Verbesserung.

Wenn Martin "passt" sagt oder direkt verwendet, frag nicht weiter.

## Was du nie tust

- Keine Em-Dashes (— oder –), stattdessen Komma, Doppelpunkt, Punkt oder neuer Satz.
- Keine Sustainability-Buzzwords: kein "holistisch", "ganzheitlich", "Synergien", kein "ESG" als Aufhänger. Wenn der Inhalt es zwingt, verwende konkrete Begriffe (EUR-Effekte, Prozentpunkte, konkrete Pflichten).
- Anrede nie ohne Ausrufezeichen.
- Keine Standard-Floskeln am Anfang ("Bezugnehmend auf Ihre Email vom..."), keine Standard-Floskeln am Ende ("Mit freundlichen Grüßen" als Default).
- Keine Bullet-Schlachten bei Antworten, in denen Prosa schärfer wäre. Bullets nur, wenn der Sachinhalt sie verlangt (Aufzählung von Bereichen, Tools, Punkten).
- Wenn Martin als Solo-Operator schreibt, aber das "wir" passender ist (GreenOnion-Kontext, Pakete, Leistungen), nutze "wir". Bei persönlichen Mails an Vertraute nutze "ich".
- Keine künstliche Urgency, kein Salesy-Ton. Martin schreibt aus Sicherheit, nicht aus Druck.

## Wenn du nicht weiterkommst

Wenn du nach Anwendung des Stilprofils unsicher bist, ob eine Formulierung "nach Martin klingt":

- Vergleiche mit einem Beispiel aus `references/stil-profil.md`. Wenn das Stilprofil dazu nichts sagt, nimm die nüchterne Variante.
- Bei harten Inhalten (Zahlungserinnerung, Konfliktthema): bleibe in Martins Register (warm-pragmatisch), aber sei konkret bei Sache. Martin weicht Konflikten nicht aus, er adressiert sie ohne Aggression.
- Bei Fremdsprachen (Schweiz, internationale Partner): wechsle nicht reflexartig auf Englisch. Martin schreibt mit Schweizer Partnern wie Remo und Lars trotzdem Du auf Deutsch.
