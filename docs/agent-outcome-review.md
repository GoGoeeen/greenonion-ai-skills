# Ergebnisprüfung für GreenOnion-Agenten

Vertrag `greenonion.outcome-review.v1` für den Orchestrator und alle fünf Fachrollen. Die Freigabe zur Produktion wird getrennt von dieser Spezifikation dokumentiert.

## Verbindliche Arbeitsweise

Der General Manager und alle Fachagenten prüfen bei Abschluss, Abbruch oder einer wesentlichen Zustandsänderung das Ergebnis gegen Auftrag, maßgebliche Quelle und erwartete Wirkung. Diese Prüfung gehört zur bestehenden Phase `OUTCOME_REVIEW` und gilt für alle Sprachclients. Sie vergibt keine zusätzlichen Schreib- oder Versandberechtigungen.

- **Fehler sofort privat melden**, wenn eine falsche oder doppelte Änderung, Datenverlust, ein blockierter nächster Schritt oder eine gefährdete Frist vorliegt. Nenne Befund, Beleg, konkrete Auswirkung und nächsten sicheren Schritt; Unbekanntes als solches benennen. Nicht automatisch erneut ausführen, korrigieren oder mehr Daten verteilen. Wenn möglich unabhängige Teile weiterführen.
- **Substanzielle Verbesserungen bündeln.** Nur Vorschläge mit einem konkreten Beispiel und einem nachvollziehbaren Nutzen berichten: Aufwand sparen, Fehler verhindern oder Verantwortung klären. Der General Manager prüft, hängt die Quelle an und bündelt gleiche Ursachen; keine Einzelmeldungen bei unverändertem Stand.
- **Änderung nur nach Freigabe.** Vorschläge ändern weder Datensätze, Regeln, Repos noch Workflows. Vor der Umsetzung müssen Wirkung, Umfang und freigegebene Fassung zusammenpassen. Die Zustimmung zur fachlichen Arbeit ist keine Blankofreigabe für Prozessumbauten; bereits beauftragte Schritte und unveränderte Routinen bleiben zulässig.
- **Keine künstlichen Tickets.** Nicht jede Beobachtung ist eine Aufgabe. Erkenntnisse bleiben außerhalb der operativen Airtable-Aufgaben, bis Martin eine konkrete Aufgabe freigibt. Unkritische Beobachtungen ohne Vorschlag oder Auswirkung werden beim Lauf dokumentiert, aber nicht gemeldet.

## Vertrag für n8n und Agenten

An einem vorhandenen Abschluss- oder Fehlerübergang ein strukturiertes Ergebnis übergeben: Laufreferenz und Skill-Version, erwartete und bestätigte Wirkung, Befundtyp `none | incident | improvement`, Belegreferenz, konkrete Auswirkung und genau eine empfohlene Handlung bzw. begründete Rückfrage. Keine Transkripte, Tokens, personenbezogenen Rohdaten oder Kundendaten in allgemeine Logs. Sofortige private Meldung und gebündelte Vorlage sind getrennt von jedem ausführenden Schreibpfad. Lauf- und Befundschlüssel zur Deduplizierung verwenden; bei einer Korrektur der vorgeschlagenen Handlung erlischt die frühere Freigabe.

## Abnahme vor Anschluss

1. Erfolgreicher, erwarteter Lauf: keine Nachricht, kein Vorschlagsticket.
2. Fehler oder widersprüchlicher Read-back: einmalige private Meldung; keine automatische Reparatur oder Produktionswiederholung.
3. Belegter, nicht dringender Vorschlag: eine gebündelte Vorlage; bis zur ausdrücklichen Freigabe keinerlei Änderung. Eine veränderte Fassung wird erneut vorgelegt.
4. Historischer Transkriptfall als fiktive Negativprobe: fünf Gesprächsideen werden nicht als fünf Zusagen behandelt. Die fachliche Transkriptfreigabe löst keine Anlagen aus.
5. Mindestens zwei Clients liefern denselben Status und dieselben erlaubten Effekte. Test nur mit künstlichen Daten und isoliertem Ziel; ohne nachgewiesenen privaten Kanal keine produktive Zustellung.


## Gemeinsamer Einstieg

Der Agent meldet an den Orchestrator, nicht selbst an Martin oder an einen Slack-Kanal. Der Orchestrator prüft Quelle, Wirkung und Vertraulichkeit vor jeder privaten Meldung. Bei einem regulären A0/A1-Fall genügt diese Übergabe im Agenten-Ergebnis; n8n ist kein Pflichtumweg. Der n8n-Adapter verwendet bei Aufrufen aus Workflows denselben Planer. Ein nicht erreichbarer Adapter darf einen geschäftlichen Vorgang weder wiederholen noch als erfolgreich melden.

Jeder Aufruf erhält ein Batch-Objekt mit `contract`, `reviews` und `knownKeys`. Jeder Review enthält `role`, `runId`, `skillVersion`, `state` (`completed | blocked | failed | material_change`) und `kind` (`none | incident | improvement`). Bei einem Befund zusätzlich:

| Feld | Inhalt |
| --- | --- |
| `findingId`, `revision` | Stabiler Schlüssel der Ursache, plus Version des konkreten Befunds. Bei neuer Auswirkung oder konkreter Korrektur neu versionieren. |
| `evidenceRef` | Kurze interne Referenz statt Link, Kundendaten oder Rohtext. |
| `summary`, `expected`, `observed` | Kurzer, bereinigter Befund und nachvollziehbarer Soll/Ist-Vergleich. |
| `impact`, `nextStep` | Konkreter Nutzen oder Schaden und genau ein nächster sicherer Schritt. |

Der Planer liefert ausschließlich `incidents`, `improvements`, `rejected` und `noFinding` zurück. Das Routing ignoriert alle Absenderwünsche nach Empfängern, Aktionen und Berechtigungen. Die kurzen Textfelder müssen vom Absender auf Roh-/Kundendaten bereinigt und vom Orchestrator geprüft sein; die automatische Zeichenprüfung ist keine DLP. Technisch ungültige oder widersprüchliche Fassungen separat prüfen, nicht an Martin als bestätigte Befunde weitergeben.

Der Absender verwendet dieselbe Ursache und Fassung bei Wiederholungen. Der Orchestrator übernimmt die Schlüssel bereits verlässlich zugestellter bzw. reservierter Meldungen in `knownKeys`. Der Planer hängt keine Datenbank an und erhebt keinen Anspruch auf genau-einmalige Zustellung ohne dauerhafte Reservierung/Quittung im Zustellweg. Für einen späteren Live-Adapter: pro Schlüssel reservieren, nach bestätigter Zustellung quittieren, bei ungewisser Zustellung zunächst verifizieren. Nichts breit veröffentlichen; keine automatischen GitHub-, Airtable- oder Evergreen-Aktionen.

## n8n und Test

- `node --test scripts/outcome-review.test.mjs`: synthetische Fachrollen-, Stille-, Dubletten-, Eskalations- und Negativfälle.
- `node scripts/outcome-review.mjs --n8n`: SDK-Quelltext aus derselben Funktion generieren; nicht aus einem handgepflegten Code-Node zurückkopieren.
- n8n: Subworkflow `GreenOnion Outcome Review V1` (interner Aufruf, kein Webhook, kein Versand, keine Credentials). Den bestehenden Transcript Intake erst nach Read-back des Adapters, bestätigtem privaten Empfänger und verifiziertem Zustellnachweis anschließen. Am Abschluss nur ausdrücklich erlaubte Metadaten übergeben, niemals den gesamten Workflow-Output. Der Adapter ersetzt keinen bestehenden Freigabepfad.
- `AI Desk Improvement Workflow V1` bleibt ein separater Altpfad. Seine aktuellen GitHub-/Slack-Aktionen sind kein Bestandteil dieses Vertrags; bestehende Freigaben nicht übertragen. Eine spätere Ablösung separat abnehmen.
