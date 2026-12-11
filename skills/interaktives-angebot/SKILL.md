---
name: interaktives-angebot
description: "Überführt ein GreenOnion-Angebots-PDF in eine interaktive Angebotsseite im Corporate Design und erstellt die Begleit-Mail als Entwurf."
---

# Interaktives Angebot (GreenOnion)

Überführe ein freigegebenes Angebot in eine interaktive deutschsprachige Webseite. Nutze das beauftragte Angebot als Inhaltsquelle. Veröffentlichung, Übermittlung und ein produktiver Upload erfolgen nach konkreter Freigabe.

## 1. Inhalt übernehmen
- Das PDF vollständig lesen. Texte, Leistungen, Preise, Förderungen, Termine und Konditionen **wörtlich** übernehmen. Nichts erfinden, nichts umrechnen außer in interaktiven Rechnern, die nur PDF-Zahlen verwenden.
- Eigene Formulierungen nur für Abschnittsüberschriften.
- Widersprüche im PDF (z. B. unterschiedliche Stundenangaben, abweichende Adressen) nicht still auflösen, sondern Martin am Ende auflisten.
- Keine Unterschrift von Martin auf der Seite.

## 2. Seitenaufbau (Martins Präferenzen)
- Kein Briefanschreiben („Sehr geehrter …“) auf der Seite. Die persönliche Ansprache gehört in die Begleit-Mail.
- Leistungsschritte als **horizontalen Prozess nur mit Überschriften** darstellen, nicht als lange nummerierte Liste.
- Preisübersicht **kompakt und intuitiv**: Eigenanteil auf einen Blick statt breiter Tabellen.
- Keine Abschnitte für Konditionen/AGB und kein Bestell- oder Beauftragungsformular. Erklärende Marketingtexte zu Zusatztools weglassen, wenn sie nicht aus dem Angebot stammen.
- Sinnvolle Interaktivität, z. B.: Preisrechner (Varianten, Förderung ja/nein → Eigenanteil), klickbare Visualisierungen (z. B. Scope-1-bis-3-Zwiebelringe), Zeitplan als Gantt mit „Ihr Beitrag“ je Phase, Countdown bis zum Gültigkeitsende.

## 3. Design
- Für das Corporate Design [GreenOnion Corporate Identity](../greenonion-corporate-identity/SKILL.md) lesen. Für die Visualisierung den freigegebenen Design-Skill verwenden, sofern er verfügbar ist.
- Gilroy aus der freigegebenen Corporate-Identity-Ablage beziehen. Schriftdateien nur mit entsprechender Lizenz in die HTML-Datei einbetten. Freigegebene Logos aus dem Angebot übernehmen.
- Desktop und Handy prüfen.
- Eine Vorschau für Martin bereitstellen. Personen- oder kundenspezifische Inhalte in der freigegebenen Arbeitsumgebung halten.

## 4. URL-Hierarchie
Alle Angebote liegen auf **einer** Subdomain, je Kunde ein Unterpfad:

```
angebot.greenonion.services/                     → neutrale Startseite (GreenOnion-Logo, Link zu greenonion.at), KEINE Kundenliste
angebot.greenonion.services/<kunde>/             → Angebotsseite des Kunden
angebot.greenonion.services/<kunde>/<projekt>/   → nur wenn ein Kunde mehrere Angebote bekommt
```

- `<kunde>` als Slug festlegen. Kleinbuchstaben, Bindestriche und keine Umlaute verwenden (ä→ae, ö→oe, ü→ue, ß→ss). Fiktives Beispiel: „Muster-KMU“ → `muster-kmu`.
- Jede Kundenseite liegt als `<kunde>/index.html` und hat ihr **eigenes Passwort**.
- Die Kundenpfade nirgends verlinken oder auflisten.

## 5. Gesamte Site als Master-Kopie pflegen
Netlify ersetzt bei jedem manuellen Upload die **komplette** Site. Deshalb:
- Die vollständige Site dauerhaft in der freigegebenen Projektablage `angebote-site/` halten. Sie enthält die Startseite `index.html`, `robots.txt` mit `Disallow: /` und die vorhandenen, geschützten Kundenordner.
- Den neuen Ordner `<kunde>/` ergänzen und bestehende Ordner erhalten. Die vollständige Site bei Bedarf als ZIP `angebote-site_<JJJJMMTT>.zip` außerhalb synchronisierter Arbeitsverzeichnisse bereitstellen.
- Vor dem Packen prüfen, dass alle bisherigen Kundenordner enthalten sind, sonst gehen frühere Angebote offline.
- Das Netlify-Projekt für angebot.greenonion.services ist das eine gemeinsame Projekt. Kein neues Netlify-Projekt pro Kunde anlegen.

## 6. Passwortschutz
- Den für das gemeinsame Projekt freigegebenen Zugangsschutz verwenden und das tatsächliche Verhalten des Hosting-Setups prüfen.
- Wenn im Projekt der bisherige clientseitige Schutz eingesetzt wird, den Seiteninhalt pro Angebot mit AES-GCM verschlüsseln, den Schlüssel per PBKDF2 aus dem Angebotskennwort ableiten und die Passwortmaske im GreenOnion-Design verwenden. `noindex, nofollow` zusätzlich setzen.
- Pro Angebot ein zufällig erzeugtes eigenes Kennwort aus dem freigegebenen Kennwortspeicher verwenden. Kennwörter und Kundendaten gehören außerhalb des Repositories.
- Testen: falsches Passwort wird abgelehnt, richtiges öffnet die Seite und alle Rechner funktionieren.

## 7. Deploy
- Bei erteilter Veröffentlichungsfreigabe den vollständigen geprüften Site-Ordner im bestehenden Netlify-Projekt bereitstellen. Steht nur der manuelle Upload zur Verfügung, Martin den freigegebenen Ordner und den Zielbereich **Deploys** nennen.
- `angebot.greenonion.services` ist das vorgesehene Ziel aus der Vorlage. Vor dem Upload das tatsächliche Ziel bestätigen. Für neue Angebote den jeweiligen Unterpfad des bestehenden Projekts verwenden.
- Nach einem beauftragten Deploy den Status sowie den Zugriff auf das neue und ein vorhandenes Angebot prüfen. Martin den Freigabestand und die geprüften Pfade mitteilen.
- Der Auftrag zur Angebotsseite gilt für das gemeinsame Angebotsprojekt.

## 8. Begleit-Mail an den Kontakt
- Nur entwerfen, nie selbst versenden.
- Inhalt: Angebot als PDF im Anhang und als Weblink `angebot.greenonion.services/<kunde>`. Ton professionell, aber nahbar. Professionell formuliertes Angebot, Feedback aufzunehmen, falls die Geschäftsführung auf bestimmte Punkte besonderen Wert legt.
- Anrede wie die tatsächliche Beziehung: Ist Martin mit dem Kontakt per Du, schreibt er die Mail per Du. Den formalen Charakter tragen PDF und Webseite in der Sie-Form.
- Für ein freigegebenes Angebot das Kennwort getrennt vom Link über den vereinbarten Kanal bereitstellen.
- Annahmen (z. B. ein vorangegangenes Gespräch) kurz benennen, damit Martin sie streichen kann.

## 9. Abschluss an Martin
Vorschau, vorgesehene Angebots-URL, bei Bedarf das vollständige Upload-ZIP, Freigabestatus und die Widersprüche aus dem PDF übergeben. Das Kennwort getrennt im vorgesehenen geschützten Kanal bereitstellen.
