# Täglicher Ablauf – KI Morning Briefing

Dieses Dokument beschreibt, was die geplante Aufgabe jeden Morgen tut. Einstellungen stehen oben, damit sie leicht zu ändern sind.

## Einstellungen

- **Mail-Empfänger:** saschathieme@gmx.net
- **Anrede:** Du
- **Mail-Versand:** nur als Gmail-**Entwurf** anlegen, nie selbst senden
- **Zeitzone:** Europe/Berlin
- **Feed:** https://saschathieme.github.io/KI-Morning-Briefing/feed.xml

## Schritte

1. **Repository holen:** `SaschaThieme/KI-Morning-Briefing` mit Schreibzugriff verbinden und klonen.
2. **Anweisungen lesen:** `anweisungen/01-briefing-recherche.md` (Inhalt und Lesefassung) und `anweisungen/02-hoerfassung.md` (Hörfassung).
3. **Recherche:** Web-Suche zu den letzten 24 Stunden, gründlich (etwa 10–20 Suchen): Plattformen (OpenAI, Anthropic, Google, Microsoft, Meta, Perplexity, weitere), KI × Architektur/BIM/Bau, Recht & Gesellschaft (EU AI Act, DSGVO, Urheberrecht, Deutschland), Weak Signals. Veröffentlichungsdatum prüfen. Primärquellen bevorzugen, bestätigt vs. berichtet klar trennen. Keine Wiederholung von Meldungen, die schon in früheren Folgen standen (`episodes.json` auf dem Branch `gh-pages` zeigt die letzten Titel; die Lesefassungen der Vortage stehen in den Shownotes von `feed.xml`).
4. **Lesefassung** als Markdown schreiben (`lesefassung.md`), exakt nach Anweisung 01: Kopf „KI Morning Briefing“, Zeitraum, Stand (Datum und Uhrzeit in deutscher Zeit), dann die sechs Abschnitte. Jede Meldung mit Quelle als Markdown-Link. Keine Tabellen, die Kernaussage reicht.
5. **Hörfassung** schreiben (`hoerfassung.txt`) nach Anweisung 02. 850–1.400 Wörter, keine URLs, keine Emojis, kein Markdown.
6. **Veröffentlichen:** `./publish.sh hoerfassung.txt lesefassung.md "<ein Satz Zusammenfassung der Folge>"`. Erwartete Ausgabe endet mit „Veröffentlicht. Feed: …“.
7. **Mail-Entwurf:** `python3 mail_html.py lesefassung.md > mail.html`, dann über den Gmail-Connector einen **Entwurf** anlegen:
   - an: Mail-Empfänger (oben)
   - Betreff: `KI Morning Briefing – <Wochentag>, <Tag>. <Monat> <Jahr>`
   - `htmlBody`: der komplette Inhalt von `mail.html`
   - `body` (Textalternative): Titel, ein Satz zum Audio mit dem MP3-Link, Hinweis auf HTML-Ansicht
8. **Prüfen:** Feed enthält die neue Folge (`site/feed.xml`), MP3 ist größer als 1 MB, Entwurf wurde angelegt.

## Wenn etwas schiefgeht

- **Stimme nicht erreichbar** (speech.platform.bing.com): einmal nach 2 Minuten wiederholen. Klappt es dann nicht, trotzdem den Mail-Entwurf mit der Lesefassung anlegen und oben in die Mail schreiben: „Die Audiofassung konnte heute nicht erzeugt werden.“
- **Push zu GitHub scheitert:** einmal wiederholen; sonst Mail-Entwurf trotzdem anlegen und den Fehler im Abschlussbericht nennen.
- **Gmail nicht erreichbar:** Folge trotzdem veröffentlichen und den Fehler melden.
- Nie eine Mail selbst versenden, nie andere Dateien im Repository löschen.
