#!/usr/bin/env python3
"""
KI-Morning-Briefing -> MP3 -> privater Podcast-Feed (GitHub Pages, z. B. für Apple Podcasts)

Nutzung:
  python3 morning_briefing.py manuskript.txt                       # nur MP3 erzeugen
  python3 morning_briefing.py hoer.txt --lesefassung lese.md --site ../site   # MP3 + Feed (Shownotes = Lesefassung)

Optionale Umgebungsvariablen:
  NEWSLETTER_VOICE     Standard: de-DE-SeraphinaMultilingualNeural
  NEWSLETTER_RATE      z. B. "+5%", Standard: "+10%"

Sprachausgabe und Textaufbereitung sind aus "Newsletter-Studio" (Version 7) übernommen.
"""
import argparse, asyncio, datetime, json, os, re, time

# Hinter einem TLS-Proxy (z. B. Claude-Cloud-Umgebung) dessen Zertifikate verwenden,
# denn edge-tts vertraut sonst nur der eingebauten certifi-Liste.
_ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
if _ca and os.path.isfile(_ca):
    import certifi
    certifi.where = lambda: _ca

import edge_tts

VOICE = os.environ.get("NEWSLETTER_VOICE", "de-DE-SeraphinaMultilingualNeural")
RATE = os.environ.get("NEWSLETTER_RATE", "+10%")

WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]


# ---------- Text für Audio aufbereiten (wie Button "Für Audio aufbereiten") ----------
ABBR = [
    (r"\bz\.\s?B\.", "zum Beispiel"), (r"\bd\.\s?h\.", "das heißt"), (r"\bu\.\s?a\.", "unter anderem"),
    (r"\bbzw\.", "beziehungsweise"), (r"\busw\.", "und so weiter"), (r"\betc\.", "et cetera"),
    (r"\bca\.", "circa"), (r"\bCa\.", "Circa"), (r"\bggf\.", "gegebenenfalls"), (r"\bvgl\.", "vergleiche"),
    (r"\binkl\.", "inklusive"), (r"\bNr\.", "Nummer"), (r"\bMio\.", "Millionen"), (r"\bMrd\.", "Milliarden"),
    (r"\bz\.\s?T\.", "zum Teil"), (r"\bo\.\s?Ä\.", "oder Ähnliches"), (r"\bu\.\s?U\.", "unter Umständen"),
    (r"\s&\s", " und "),
]
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍]")


def clean_for_audio(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)          # [Text](Link) -> Text
    s = re.sub(r"(https?://|www\.)\S+", "", s)               # Links
    s = EMOJI.sub("", s)                                      # Emojis
    s = re.sub(r"(\*\*|__|\*|`)", "", s)                     # Markdown
    for pat, rep in ABBR:
        s = re.sub(pat, rep, s)
    lines = []
    for line in s.split("\n"):
        l = re.sub(r"^\s*(#{1,6}|[-–•·*>▪►→])\s*", "", line).strip()
        l = re.sub(r"\s{2,}", " ", l)
        l = re.sub(r"\s+([.,!?;:])", r"\1", l)
        if l and not re.search(r"[.!?:;…\"“”»«)]$", l):
            l += "."                                          # Pause nach Zeilen ohne Satzzeichen
        lines.append(l)
    s = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def tidy(text):
    text = re.sub(r"[\u0000-\u0008\u000b-\u001f\u007f​-‏ -‮⁠-⁯﻿️]", "", text)
    return text.strip()


def split_chunks(text, limit=1200):
    parts = []
    for para in re.split(r"\n\s*\n|\n", text):
        para = para.strip()
        if not para:
            continue
        while len(para) > limit:
            cut = max(para.rfind(". ", 0, limit), para.rfind("! ", 0, limit),
                      para.rfind("? ", 0, limit), para.rfind(", ", 0, limit))
            sp = para.rfind(" ", 0, limit)
            cut = cut + 1 if cut > limit // 3 else (sp if sp > 0 else limit)
            parts.append(para[:cut].strip())
            para = para[cut:].strip()
        if para:
            parts.append(para)
    chunks, cur = [], ""
    for part in parts:
        if cur and len(cur) + len(part) + 2 > limit:
            chunks.append(cur)
            cur = part
        else:
            cur = (cur + "\n\n" + part) if cur else part
    if cur:
        chunks.append(cur)
    return [c for c in chunks if re.search(r"\w", c)]


# ---------- Sprachausgabe ----------
def synth_piece(text, voice, rate):
    async def run():
        audio = bytearray()
        async for chunk in edge_tts.Communicate(text, voice, rate=rate).stream():
            if chunk["type"] == "audio":
                audio.extend(chunk["data"])
        return bytes(audio)

    last = None
    for attempt in range(4):
        try:
            audio = asyncio.run(run())
            if audio:
                return audio
        except Exception as e:
            last = e
        time.sleep(1.5 * (attempt + 1))
    return None if (last is None or isinstance(last, edge_tts.exceptions.NoAudioReceived)) else last


def synth(text, voice, rate, path):
    chunks = split_chunks(tidy(text))
    if not chunks:
        raise ValueError("Der Text enthält nichts Vorlesbares.")
    audio, failed = bytearray(), []
    for i, piece in enumerate(chunks, 1):
        print(f"  Abschnitt {i}/{len(chunks)}", flush=True)
        result = synth_piece(piece, voice, rate)
        if isinstance(result, Exception):
            raise result
        if result is None:  # Absatz Satz für Satz erneut versuchen
            for sentence in re.split(r"(?<=[.!?])\s+", piece):
                if not re.search(r"\w", sentence):
                    continue
                r = synth_piece(sentence, voice, rate)
                if isinstance(r, bytes):
                    audio.extend(r)
                else:
                    failed.append(sentence[:80])
        else:
            audio.extend(result)
    if not audio:
        raise RuntimeError("Microsoft hat keine Sprachausgabe geliefert.")
    with open(path, "wb") as f:
        f.write(audio)
    return failed


# ---------- Privater Podcast-Feed (GitHub Pages) ----------
def mp3_seconds(path):
    try:
        from mutagen.mp3 import MP3
        return int(MP3(path).info.length)
    except Exception:
        return int(os.path.getsize(path) / 6000)  # edge-tts liefert ca. 48 kbit/s


def build_feed(site, cfg, episodes):
    from email.utils import format_datetime
    from xml.sax.saxutils import escape as x
    base = cfg["base_url"].rstrip("/")
    items = []
    for e in episodes:
        h, rem = divmod(e["seconds"], 3600)
        dur = "%d:%02d:%02d" % (h, rem // 60, rem % 60)
        items.append(f"""    <item>
      <title>{x(e['title'])}</title>
      <description>{x(e['summary'])}</description>
      <content:encoded><![CDATA[{e['html']}]]></content:encoded>
      <enclosure url="{base}/episodes/{e['file']}" length="{e['bytes']}" type="audio/mpeg"/>
      <guid isPermaLink="false">{x(e['guid'])}</guid>
      <pubDate>{e['pubdate']}</pubDate>
      <itunes:duration>{dur}</itunes:duration>
      <itunes:explicit>false</itunes:explicit>
      <itunes:episodeType>full</itunes:episodeType>
    </item>""")
    now = format_datetime(datetime.datetime.now(datetime.timezone.utc))
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{x(cfg['title'])}</title>
    <link>{base}/</link>
    <atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>
    <language>de-de</language>
    <description>{x(cfg['description'])}</description>
    <itunes:author>{x(cfg['author'])}</itunes:author>
    <itunes:image href="{base}/cover.jpg"/>
    <itunes:category text="Technology"/>
    <itunes:explicit>false</itunes:explicit>
    <itunes:type>episodic</itunes:type>
    <itunes:block>Yes</itunes:block>
    <lastBuildDate>{now}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
    with open(os.path.join(site, "feed.xml"), "w", encoding="utf-8") as f:
        f.write(feed)


def md_to_html(text):
    """Einfaches Markdown -> HTML für die Shownotes (Überschriften, Listen, Fett, Links)."""
    import html
    def inline(t):
        t = html.escape(t)
        t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
        t = re.sub(r"\*\*(.+?)\*\*|__(.+?)__", lambda m: "<strong>%s</strong>" % (m.group(1) or m.group(2)), t)
        return t
    out, in_list = [], False
    for line in text.split("\n"):
        l = line.strip()
        if l.startswith("|"):                       # Tabellenzeile -> "a · b · c"
            if re.fullmatch(r"\|?[\s:|-]+\|?", l):
                continue                              # Trennzeile |---|---|
            l = " · ".join(c.strip() for c in l.strip("|").split("|"))
        m_h = re.match(r"#{1,6}\s+(.*)", l)
        m_li = re.match(r"[-*•–]\s+(.*)", l)
        if m_li:
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append("<li>%s</li>" % inline(m_li.group(1)))
            continue
        if in_list:
            out.append("</ul>"); in_list = False
        if not l:
            continue
        out.append(("<h3>%s</h3>" if m_h else "<p>%s</p>") % inline(m_h.group(1) if m_h else l))
    if in_list:
        out.append("</ul>")
    return "".join(out)


def add_to_feed(site, mp3_path, title, summary, manuscript, keep=30):
    import shutil
    from email.utils import format_datetime
    cfg = json.load(open(os.path.join(site, "podcast.json"), encoding="utf-8"))
    ep_path = os.path.join(site, "episodes.json")
    episodes = json.load(open(ep_path, encoding="utf-8")) if os.path.exists(ep_path) else []
    os.makedirs(os.path.join(site, "episodes"), exist_ok=True)
    name = os.path.basename(mp3_path)
    shutil.copyfile(mp3_path, os.path.join(site, "episodes", name))
    entry = {
        "file": name,
        "guid": "morning-briefing-" + name[:-4],
        "title": title,
        "summary": summary,
        "html": md_to_html(manuscript),
        "bytes": os.path.getsize(mp3_path),
        "seconds": mp3_seconds(mp3_path),
        "pubdate": format_datetime(datetime.datetime.now(datetime.timezone.utc)),
    }
    episodes = [e for e in episodes if e["file"] != name]   # gleicher Tag -> ersetzen
    episodes.insert(0, entry)
    for old in episodes[keep:]:                            # alte MP3s entfernen
        try:
            os.remove(os.path.join(site, "episodes", old["file"]))
        except FileNotFoundError:
            pass
    episodes = episodes[:keep]
    json.dump(episodes, open(ep_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    build_feed(site, cfg, episodes)
    return len(episodes)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("manuskript", help="Hörfassung (wird vorgelesen)")
    p.add_argument("--lesefassung", help="Lesefassung mit Quellen (für die Shownotes)")
    p.add_argument("--site", help="Ordner des Feeds (gh-pages-Checkout). Ohne: nur MP3.")
    p.add_argument("--out", default="ausgabe")
    p.add_argument("--titel", help="Folgentitel (Standard: 'KI-Morning-Briefing – <Datum>')")
    p.add_argument("--zusammenfassung", default="", help="Ein, zwei Sätze für die Folgenbeschreibung")
    p.add_argument("--mp3", help="Vorhandene MP3 verwenden statt neu zu erzeugen (Test)")
    a = p.parse_args()

    heute = datetime.date.today()
    datum = f"{WOCHENTAGE[heute.weekday()]}, {heute.day}. {MONATE[heute.month - 1]} {heute.year}"
    title = a.titel or f"KI-Morning-Briefing – {datum}"
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, f"Newsletter-{heute.isoformat()}")

    original = open(a.manuskript, encoding="utf-8").read().strip()
    lesefassung = open(a.lesefassung, encoding="utf-8").read().strip() if a.lesefassung else original
    open(base + ".txt", "w", encoding="utf-8").write(original + "\n")
    open(base + "-lesefassung.md", "w", encoding="utf-8").write(lesefassung + "\n")

    if a.mp3:
        import shutil
        shutil.copyfile(a.mp3, base + ".mp3")
    else:
        print(f"Erzeuge MP3 mit {VOICE} ({RATE}) …", flush=True)
        failed = synth(clean_for_audio(original), VOICE, RATE, base + ".mp3")
        if failed:
            print("WARNUNG – nicht vorgelesen:\n  – " + "\n  – ".join(failed))
    print(f"MP3 fertig: {base}.mp3 ({os.path.getsize(base + '.mp3') / 1e6:.1f} MB, "
          f"{mp3_seconds(base + '.mp3') // 60} Min.)")

    if a.site:
        summary = a.zusammenfassung or f"Dein KI-Morning-Briefing vom {datum}."
        n = add_to_feed(a.site, base + ".mp3", title, summary, lesefassung)
        print(f"Feed aktualisiert: {n} Folge(n) – {title}")


if __name__ == "__main__":
    main()
