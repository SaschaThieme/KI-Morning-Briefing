#!/usr/bin/env python3
"""
Baut die HTML-Mail zum Briefing aus der Lesefassung.
Nutzung: python3 mail_html.py lesefassung.md [--mp3-name Newsletter-2026-12-02.mp3] > mail.html
Inline-Styles, weil Mailprogramme <style>-Blöcke oft ignorieren.
"""
import argparse, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from morning_briefing import md_to_html  # noqa: E402

STYLE = {
    "h1": "font-family:Georgia,serif;font-size:26px;margin:0 0 4px;color:#1f1d1a;",
    "h2": "font-family:Georgia,serif;font-size:20px;margin:28px 0 8px;padding-top:12px;"
          "border-top:1px solid #e4ded4;color:#1f1d1a;",
    "h3": "font-size:16px;margin:20px 0 6px;color:#1f1d1a;",
    "p": "margin:0 0 12px;",
    "ul": "margin:0 0 12px;padding-left:20px;",
    "li": "margin:0 0 8px;",
    "a": "color:#c2410c;",
}


def build(md, mp3_url):
    # Überschriften-Ebenen erhalten (md_to_html macht aus allen #-Zeilen <h3>)
    lines = []
    for line in md.split("\n"):
        m = re.match(r"(#{1,6})\s+(.*)", line.strip())
        if m:
            lines.append(f"@@H{min(len(m.group(1)), 3)}@@{m.group(2)}")
        else:
            lines.append(line)
    html = md_to_html("\n".join(lines))
    html = re.sub(r"<p>@@H(\d)@@(.*?)</p>", lambda m: f"<h{m.group(1)}>{m.group(2)}</h{m.group(1)}>", html)
    html = re.sub(r"\*(.+?)\*", r"<em>\1</em>", html)          # *kursiv*
    for tag, css in STYLE.items():
        html = re.sub(rf"<{tag}(\s|>)", lambda m, t=tag, c=css: f'<{t} style="{c}"{m.group(1)}', html)
    audio = (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
        'style="background:#fbeee6;border-radius:10px;margin:0 0 20px;"><tr><td style="padding:14px 18px;">'
        '<b>🎧 Heute auch zum Hören</b><br>'
        'Die Audiofassung liegt in deiner Podcast-App im Kanal „KI-Morning-Briefing“. '
        f'Unterwegs ohne App: <a href="{mp3_url}" style="color:#c2410c;">direkt abspielen</a>.'
        '</td></tr></table>'
    )
    # Audio-Hinweis direkt nach dem Kopf (Titel + Zeitraum/Stand) einfügen
    m = re.search(r"<h2", html)
    html = html[:m.start()] + audio + html[m.start():] if m else audio + html
    return ('<div style="font-family:-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif;'
            'font-size:15px;line-height:1.55;color:#1f1d1a;max-width:680px;">' + html + '</div>')


def main():
    p = argparse.ArgumentParser()
    p.add_argument("lesefassung")
    p.add_argument("--mp3-name", help="Dateiname der Folge (Standard: Newsletter-<heute>.mp3)")
    a = p.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    base = json.load(open(os.path.join(here, "site-vorlage", "podcast.json"), encoding="utf-8"))["base_url"]
    import datetime
    name = a.mp3_name or f"Newsletter-{datetime.date.today().isoformat()}.mp3"
    print(build(open(a.lesefassung, encoding="utf-8").read(), f"{base}/episodes/{name}"))


if __name__ == "__main__":
    main()
