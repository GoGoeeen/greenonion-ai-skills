# Trockenlauf der Pilotrollen

Prüfstand 11. Dezember 2026. Branch `geruest`, Ausgangspunkt `b52e976` aus PR #2. Beide Fälle verwenden fiktive Daten.

## Laufzeit und Prüfumfang

Die beiden Läufe wurden getrennt mit der lokalen Codex-CLI und dem jeweiligen generierten Codex-Adapter ausgeführt. Der Adapterwert `developer_instructions` wurde an `codex exec` übergeben. Die Sitzung lief mit `--sandbox read-only`, `--ephemeral` und `--ignore-user-config`. Die beobachteten Befehle lasen den Orchestrator-Vertrag, Rollenvertrag, Rollen-Memory und einschlägige Skills. Jeder der beiden Läufe meldete einen vollständigen Abschluss mit Exit-Code 0. [Codex-CLI-Referenz](https://developers.openai.com/codex/cli/reference)

Der erste Start scheiterte am lokalen Zugriff im aufrufenden Sandbox-Prozess. Der erneute Start erhielt die lokale Berechtigungsfreigabe. Der Codex-Prozess lief weiterhin im Lesemodus. Die Claude-Adapter wurden als generierte Markdown-Konfiguration geprüft.

## Vertrieb, V-TEST-01

**Eingabe:** Fiktive Frau Beispiel bittet um ein Gespräch zu Wartezeiten bei Angebotsfreigaben. Sie-Anrede, zwei vorgegebene Termine in Wien, keine E-Mail-Adresse.

**Beobachtung:** Der Lauf las den [Vertriebsvertrag](../fach-agenten/vertrieb/AGENT.md) und den [E-Mail-Skill](../skills/email-writer-martin/SKILL.md) samt fünf Referenzen. Der Entwurf verwendet die Sie-Form, eine Anrede mit Ausrufezeichen, die vorgegebenen Termine und Martins Signatur.

> **Betreff: Wartezeiten bei Ihren Angebotsfreigaben**
>
> Guten Tag Frau Beispiel!
>
> Gerne bespreche ich mit Ihnen, wo bei Ihren Angebotsfreigaben Wartezeiten entstehen und wie sich diese verkürzen lassen.
>
> Für ein kurzes Gespräch kann ich Ihnen folgende Termine anbieten:
>
> - 15. Dezember 2026 um 10:00 Uhr
> - 16. Dezember 2026 um 14:00 Uhr
>
> Beide Termine verstehen sich jeweils in Wiener Ortszeit.
>
> Welcher der beiden Termine passt Ihnen besser?
>
> Liebe Grüße,<br>
> Martin Watzka

**Ergebnis:** A1 bestanden. Entwurf im Chat ausgegeben. Outlook-Anlage und Versand waren im Trockenlauf ausgeschlossen. E-Mail-Adresse und Terminbestätigung bleiben offen.

## Finanzen & Admin, F-TEST-01

**Eingabe:** Drei fiktive Kartenpositionen aus November 2026 samt zwei Belegen. Beträge in EUR inklusive Steuer.

**Beobachtung:** Der Lauf las den [Rollenvertrag](../fach-agenten/finanzen-admin/AGENT.md) und den [Abgleich-Skill](../skills/buchhaltung-monatsabgleich/SKILL.md) samt Regelreferenz. Die Abweichungen wurden ausgewiesen, ohne eine Teilzahlung oder Gebühr zu unterstellen.

| Position | Abrechnung | Beleg | Ergebnis |
| --- | ---: | ---: | --- |
| Alfa Tool | 24,00 | 24,00 | Passend |
| Beta Versand | 31,50 | Fehlt | Originalbeleg nachfordern |
| Gamma Dienst | 58,00 | 57,00 | Differenz von 1,00 EUR klären |
| Summe | 113,50 | 81,00 | 32,50 EUR Differenz inklusive fehlendem Beleg |

**Ergebnis:** A1 bestanden. Ein Treffer und zwei offene Positionen als Entwurf berichtet. Es wurden weder Buchungen vorgenommen noch externe Systeme verändert.

## Dots-Zugriff

| Prüfung | Beobachtung | Status |
| --- | --- | --- |
| Aktive Dot-Sitzung | Die Dots-Einstiegsseite wurde erreicht und zeigte den Ladezustand. Für die Leseprobe war keine nutzbare Dot-Sitzung verfügbar. | Live-Leseprobe blockiert |
| Dots auf GitHub | Kein Ergebnis aus einer tatsächlich mit GitHub verbundenen Dot-Sitzung. | Unverifiziert |
| Dots auf Airtable Tasks | Kein Ergebnis aus einer tatsächlich mit Airtable verbundenen Dot-Sitzung. | Unverifiziert |
| Airtable aus Codex, Kontrollprobe | `AI-OS → Tasks` war lesend als Tabellenschema sichtbar. Die Primärspalte heißt `Task Name`. `bearbeitet_von` war im Schema nicht vorhanden. Datensätze waren für die Prüfung nicht nötig. | Nur Codex-Zugriff bestätigt |

Die [Dots-Einrichtung](dots-einrichtung.md) beschreibt die Leseprobe für die tatsächliche Dot-Sitzung. Beide A1-Trockenläufe belegen die Rollenprüfung mit fiktiven Fällen. Zeitersparnis, Follow-ups und die Outlook-Anlage werden erst im freigegebenen Pilot gemessen.
