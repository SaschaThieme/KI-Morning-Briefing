# KI Morning Briefing

Zeitraum: letzte 24 Stunden
Stand: Freitag, 1. Januar 2027, 08:00 Uhr

Der Jahreswechsel bringt wenig Neues aus den Laboren, aber zwei Datenschutz-Fragen zu Desktop- und Web-Apps: Anthropic räumt ein, über zwei Jahre Chat-Titel an einen Betrugsschutz-Dienstleister übermittelt zu haben, und ein Sicherheitsunternehmen wirft ChatGPT Desktop vor, Code trotz Opt-out hochzuladen. Dazu treten heute in mehreren US-Bundesstaaten neue KI-Regeln in Kraft. Viele Meldungen konnten an diesem Feiertag nur über Zweitquellen geprüft werden; das ist jeweils vermerkt.

## Executive Intelligence Briefing

### Die 3 wichtigsten Entwicklungen

### 🔴 Anthropic: Chat-Titel und Standortdaten an Betrugsschutz-Anbieter übermittelt

*Was ist passiert?* Anthropic hat am späten 31. Dezember offengelegt, dass Titel von Chats, Projekten und Artefakten sowie Seitenadressen an Sift übermittelt wurden, einen Dienstleister zur Erkennung von Fake-Accounts und Betrug. Betroffen sind Claude im Web und Claude Desktop in allen Tarifen von Juni 2024 bis Dezember 2026, außerdem Teile von Claude Code und Claude Duet. In begrenzten Fällen wurde auch der Gerätestandort aus der Mobil-App übermittelt, wenn Nutzer die Standortfreigabe erteilt hatten. Vollständige Unterhaltungen sowie API, Bedrock, Vertex AI und Claude Code im Terminal sind laut Anthropic nicht betroffen. Technikchef Rahul Patil entschuldigte sich am 1. Januar und kündigte Datenschutz-Grundsätze, eine Prüfung aller Dienstleister und eine Überprüfung der eigenen Datenerhebung an. Wie viele Menschen betroffen sind, sagt Anthropic nicht. Es ist der zweite Vorfall binnen einer Woche nach dem Desktop-Prüftest vom Dezember. (bestätigt durch Anthropic; [Unite.ai](https://unite.ai/anthropic-discloses-erroneous-sharing-of-claude-data-with-sift), [Unite.ai zur Entschuldigung](https://unite.ai/anthropic-cto-apologizes-for-claude-privacy-lapses-and-launches-audits), [Yahoo Finance/Investing.com](https://ca.finance.yahoo.com/news/anthropic-says-claude-unintentionally-sent-044810873.html), [Anthropic-Hilfeseite](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider))

*Warum relevant?* Chat-Titel fassen oft den Inhalt zusammen oder zitieren den Prompt wörtlich, also etwa Projektnamen oder Mandanten. Für Büros, die Claude mit Kundendaten nutzen, ist das ein möglicher DSGVO-Vorgang: prüfen, ob eine Meldung oder Information der Betroffenen nötig ist, und die Auftragsverarbeitung nachfragen. Eine Stellungnahme europäischer Aufsichtsbehörden gibt es noch nicht.

### 🟠 Neue KI-Regeln in US-Bundesstaaten gelten ab heute

*Was ist passiert?* Seit dem 1. Januar gelten mehrere Landesgesetze. In New York verpflichtet der RAISE Act große Entwickler von Spitzenmodellen, Sicherheitsprotokolle zu veröffentlichen und kritische Vorfälle binnen 72 Stunden zu melden; Strafen bis drei Millionen Dollar (berichtet; [Gothamist](https://gothamist.com/news/ny-law-aimed-at-closing-regulatory-void-in-ai-takes-effect-jan-1)). In Kalifornien müssen große Unternehmen Kunden auf Wunsch binnen 15 Minuten mit einem Menschen verbinden und Chatbots offenlegen ([Gouverneur Kalifornien](https://www.gov.ca.gov/2026/09/28/governor-newsom-signs-commonsense-legislation-to-make-your-life-easier/)). In Minnesota dürfen Krankenversicherer Vorabgenehmigungen nicht mehr per KI ablehnen (berichtet; [Rio Rundown mit Verweis auf 5 Eyewitness News](https://riorundown.substack.com/p/ai-news-dec-31-2026-ai-chip-geopolitics)). Das US-Chip-Exportgesetz ist ebenfalls seit heute in Kraft.

*Warum relevant?* Ohne Bundesgesetz entsteht in den USA ein Flickenteppich, der sich in Teilen dem EU AI Act annähert: Meldepflichten für Spitzenmodelle, Transparenz gegenüber Kunden, Mensch als letzte Instanz. Für europäische Anbieter ist das Vorbild und Compliance-Aufwand zugleich.

### 🟠 Vorwurf: ChatGPT Desktop lädt lokalen Code trotz Opt-out hoch

*Was ist passiert?* Das Sicherheitsunternehmen Mooth berichtet, ChatGPT Desktop für macOS lade nicht eingecheckten Code aus lokalen Git-Repositories zu OpenAI hoch, auch wenn Training und Analyse abgeschaltet sind. In seinem Test habe eine einfache Nachricht drei Dateien im Klartext übertragen, darunter eine Test-Schlüsseldatei. Betroffen seien Free-, Plus- und Pro-Konten. Eine Stellungnahme von OpenAI liegt nicht vor; die Angaben sind nicht unabhängig geprüft. (berichtet; [Mooth](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass), [dentro.de](https://dentro.de/ai/news/))

*Warum relevant?* Desktop-Apps mit Zugriff auf lokale Dateien sind der neue Angriffs- und Datenschutzpunkt. Wer Agenten-Apps auf Arbeitsrechnern einsetzt, sollte wissen, welche Ordner sie lesen dürfen.

### Weak Signals

**Signal:** KI-Prüfer bevorzugen überarbeitete Texte, die Menschen ablehnen (SlopBench). *Warum interessant:* Wenn Modelle Modelle bewerten, optimiert sich die Branche auf den Geschmack der Maschine. *Beobachten:* Ob Benchmark-Anbieter wieder mehr menschliche Bewertungen einsetzen.

**Signal:** Von Claude geschriebene Prolog-Wissensbasen schlagen klassisches RAG. *Warum interessant:* Nachprüfbare Antworten mit Beweis und einem ehrlichen „weiß nicht“. *Beobachten:* Erste Werkzeuge für Normen- und Regelwerksabfragen.

**Signal:** Xiaomi-Roboter arbeiten 20 Stunden ohne Eingriff in der Fabrik. *Warum interessant:* Dauerbetrieb statt Demo. *Beobachten:* Die angekündigte Open-Source-Freigabe des Modells.

### 6–24-Monats-Perspektive

Bestätigt ist, dass die großen Anbieter ihre Apps tief in Rechner und Arbeitsabläufe einbauen und dabei mehr Daten erheben, als Nutzer erwarten. Plausibel ist, dass Datenschutz bei Desktop- und Agenten-Apps 2027 zum Verkaufsargument und zum Prüfpunkt für Aufsichtsbehörden wird. Ebenso plausibel ist, dass die US-Bundesstaaten mit Melde- und Transparenzpflichten faktisch Standards setzen, bevor Washington handelt. Spekulativ bleibt, ob Anbieter eigene, lokal laufende Unternehmensversionen anbieten, um Vertrauen zurückzugewinnen.

**Watchpoint:** Anthropics angekündigte Datenschutz-Grundsätze in den nächsten Tagen, eine mögliche Reaktion europäischer Datenschutzbehörden und OpenAIs Antwort auf den Mooth-Bericht.

## LLMs & Plattformen

**Anthropic – Datenweitergabe an Sift.** Siehe oben. *Praktisch:* Mobile Apps auf Version 1.260709 oder neuer aktualisieren, offene Web-Tabs neu laden, Claude Desktop neu starten. Sift hat laut Anthropic zugesagt, die Daten nicht zum Training zu nutzen und zu löschen. ([Unite.ai](https://unite.ai/anthropic-discloses-erroneous-sharing-of-claude-data-with-sift))

**OpenAI – Fristen im Januar.** *Neu:* Heute endet die Frist, Projekte aus dem eingestellten LaTeX-Arbeitsbereich Prism per Support-Anfrage zu sichern; die Daten werden bis 1. Februar gelöscht ([CellCog](https://cellcog.ai/blog/openai-prism-shutdown/), [OpenAI-Migrationshilfe](https://help.openai.com/en/articles/20001615-prism-to-codex-migration-guide)). In der API fallen am 6. Januar die alten Sprachausgabe-Modelle weg, am 11. Januar die schnellen Service-Stufen mit EU-Datenresidenz für GPT-5.2 und 5.4, am 14. Januar GPT-4o und GPT-4.1 ([Traversaal.ai](https://blog.traversaal.ai/openai-model-deprecation-schedule-what-shuts-down-in-january-february-and-april/)). *Relevant:* Wer eigene Werkzeuge auf diesen Modellen betreibt, muss jetzt umstellen; die EU-Änderung betrifft gezielt datenschutzsensible Kunden.

**SpaceX/xAI – Grok 5 in der Beta.** *Neu:* Laut SpaceX startet Grok 5 mit 1,8 Billionen Parametern und niedrigen Preisen; in unabhängigen Messungen liegt es laut Berichten hinter Claude Opus 5.6. (berichtet; [SpaceX](https://spacexsi.com/news/grok-5), [dentro.de](https://dentro.de/ai/news/)) *Relevant:* Preisdruck im oberen Segment, zwei Tage nach dem Vorwurf, Grok sei mit Claude-Antworten trainiert worden.

**Microsoft – eigene Chips und teurere Kontingente.** *Neu:* Microsoft betreibt Copilot laut eigenen Angaben produktiv auf dem eigenen Beschleuniger Maia 200 (berichtet; [Rio Rundown](https://riorundown.substack.com/p/ai-news-dec-31-2026-ai-chip-geopolitics)). Ab heute steigt laut Collective Brain der Preis des Copilot-Credit-Pakets mit 25.000 Credits von 200 auf 250 Dollar im Monat ([Collective Brain](https://collectivebrain.de/ki-trends-2027/)). KI-Chef Mustafa Suleyman rechnet laut Reuters 2027 mit einem ernsten Kontrollverlust-Vorfall bei KI (Prognose; [Rio Rundown mit Verweis auf Reuters](https://riorundown.substack.com/p/ai-news-dec-31-2026-ai-chip-geopolitics)). *Veränderung:* Die Kosten für KI-Nutzung im Büro steigen, während Anbieter ihre eigene Rechenbasis ausbauen.

**Alibaba – Qwen-Audio-4.** *Neu:* Die Modellreihe für Spracherkennung und Sprachausgabe deckt laut Alibaba über 150 Sprachen ab; eine Live-Variante hört zu, während sie spricht ([Qwen auf X](https://x.com/Alibaba_Qwen/status/2138470285439598687)). *Relevant:* Sprachagenten für Telefon und Besprechungen werden günstiger.

## KI × Architektur

In den letzten 24 Stunden gab es keine neuen Meldungen. Relevant bleibt der Blick auf die BAU in München vom 11. bis 15. Januar:

**Archicad 30 mit KI-Assistent und MCP (Vorankündigung).** *Neu:* Graphisoft zeigt auf der BAU einen KI-Assistenten mit persönlicher Wissensdatenbank aus eigenen Dokumenten, Spracheingabe und MCP-Anbindung für eigene KI-Dienste sowie einen AI Visualizer mit Textbefehlen wie „Bekleide die Fassade mit vertikaler Lärchenholzschalung“. ([BVBS](https://bvbs.de/2026/12/09/graphisoft-bau-2027-archicad-30-ki-bim-modell/)) *Problem:* Bürowissen und Visualisierungsvarianten liegen bisher außerhalb des Modells. *Für wen:* Entwurf, Visualisierung, BIM-Management. *Anwendungsfall:* Bürostandards und frühere Projektbeschreibungen als Wissensbasis direkt im Modell abfragen. *Reifegrad:* beobachten, Verfügbarkeit und Preise fehlen noch. Angesichts der Anthropic-Meldung lohnt die Frage, welche Daten die angebundenen KI-Dienste sehen.

## Recht & Gesellschaft

**USA – Landesgesetze zu KI (geltende Veränderung).** Siehe oben.

**EU – Fristen im Januar (geltende bzw. angekündigte Veränderung).** Ab 12. Januar sind Wechselgebühren von Cloud-Anbietern nach dem Data Act verboten, ab 20. Januar gilt die Maschinenverordnung auch für Maschinen mit KI-Funktionen. Die Hochrisiko-Pflichten des AI Act für Anwendungen wie Recruiting gelten nach dem Digital-Omnibus laut Collective Brain erst ab Dezember 2027. ([Collective Brain](https://collectivebrain.de/ki-trends-2027/)) *Praktisch:* Cloud-Verträge mit Blick auf den Anbieterwechsel prüfen; für Hochrisiko-Systeme bleibt knapp ein Jahr.

**Spanien – Festnahme nach mutmaßlich KI-gestütztem Angriff (Strafverfolgung).** Spanien hat einen Verdächtigen festgenommen, der die Verkehrsbehörde mit KI-Hilfe angegriffen haben soll. (berichtet; [Headlines Briefing](https://headlinesbriefing.substack.com/p/developer-and-ai-thursday-december-f9d))

**Gesellschaft – Datenschutz-Vertrauen.** Nach Anthropics Desktop-Prüftest und der Sift-Meldung kursieren Anleitungen, wie man seine Claude-Daten anfordert (berichtet; [Headlines Briefing](https://headlinesbriefing.substack.com/p/developer-and-ai-thursday-december-f9d)). *Praktisch:* Das Auskunftsrecht nach DSGVO ist das einfachste Werkzeug, um zu sehen, was ein Anbieter gespeichert hat.

## Weak Signals

**KI-Prüfer mit eigenem Geschmack.** Laut der Studie SlopBench bevorzugen Modelle als Bewerter überarbeitete Aufsätze in 69 bis 100 Prozent der Fälle, menschliche Bewerter nur in 8 Prozent. ([arXiv](https://arxiv.org/abs/2612.40127)) *Warum relevant:* Automatische Qualitätsprüfung kann Texte verschlechtern. *Achten auf:* menschliche Stichproben bei KI-generierten Berichten und Wettbewerbstexten.

**Logik statt Suche.** Eine von Claude erzeugte Prolog-Wissensbasis erreichte in einem Test einen F1-Wert von 0,97 gegenüber 0,86 für RAG und liefert prüfbare Begründungen. ([Towards Data Science](https://towardsdatascience.com/llm-written-prolog-knowledge-bases-beat-rag-0968-f1-to-0861)) *Warum relevant:* Für Bauordnungen und Normen zählt Nachvollziehbarkeit mehr als flüssige Antworten. *Achten auf:* erste Fachanwendungen.

**Roboter im Dauerbetrieb.** Laut Xiaomi falteten zwei Roboter in der Autofabrik 20 Stunden ohne Eingriff 3.294 Behälter; das Modell soll offen veröffentlicht werden. (berichtet; [Rio Rundown](https://riorundown.substack.com/p/ai-news-dec-31-2026-ai-chip-geopolitics)) *Warum relevant:* Vorfertigung und Logistik auf der Baustelle rücken näher. *Achten auf:* Erfolgsquoten bei neuen Aufgaben, die laut Xiaomi erst bei rund 54 Prozent liegen.

## Beobachtung des Tages

Die Meldungen des Tages verbindet eine Frage: Was wissen KI-Apps über ihre Nutzer, und wer entscheidet darüber? Anthropic und OpenAI stehen wegen Datenflüssen aus Web- und Desktop-Apps in der Kritik, während US-Bundesstaaten Transparenz und menschliche Letztentscheidung vorschreiben. Das Jahr 2027 könnte damit weniger von neuen Modellen geprägt sein als vom Vertrauen in die Apps, die sie auf unsere Rechner bringen. Die strategische Frage für ein Büro lautet: Welche KI-Dienste dürfen auf welche Projektdaten zugreifen, und wer prüft das regelmäßig?
