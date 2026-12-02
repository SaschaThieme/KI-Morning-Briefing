#!/bin/bash
# Erzeugt die MP3 zum Manuskript, nimmt sie in den Feed auf und veröffentlicht ihn (Branch gh-pages).
# Nutzung: ./publish.sh hoerfassung.txt lesefassung.md ["Zusammenfassung für die Folgenbeschreibung"]
# Der Branch gh-pages wird jedes Mal als ein einziger Commit neu geschrieben,
# damit das Repository nicht mit jeder MP3 weiter wächst.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
WORK="$(dirname "$REPO")"
SITE="$WORK/site"
MAN="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
LESE="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
SUM="${3:-}"
ORIGIN="$(git -C "$REPO" remote get-url origin)"

python3 -m pip install -q --break-system-packages edge-tts mutagen >/dev/null 2>&1 \
  || python3 -m pip install -q --user edge-tts mutagen >/dev/null 2>&1 || true

rm -rf "$SITE"
if git -C "$REPO" ls-remote --exit-code --heads origin gh-pages >/dev/null 2>&1; then
  git clone -q --depth 1 --branch gh-pages "$ORIGIN" "$SITE"
else
  mkdir -p "$SITE" && cp -r "$REPO/site-vorlage/." "$SITE/"
  git -C "$SITE" init -q -b gh-pages && git -C "$SITE" remote add origin "$ORIGIN"
fi
cp "$REPO/site-vorlage/podcast.json" "$REPO/site-vorlage/cover.jpg" "$SITE/"   # Einstellungen immer aktuell

python3 "$REPO/morning_briefing.py" "$MAN" --lesefassung "$LESE" --site "$SITE" --out "$WORK/ausgabe" \
  ${SUM:+--zusammenfassung "$SUM"} ${TEST_MP3:+--mp3 "$TEST_MP3"}

cd "$SITE"
git add -A
G=(git -c user.name="Morning-Briefing" -c user.email="morning-briefing@users.noreply.github.com")
if git rev-parse -q --verify HEAD >/dev/null; then
  "${G[@]}" commit -q --amend -m "Briefing $(date +%F)"
else
  "${G[@]}" commit -q -m "Briefing $(date +%F)"
fi
git push -q --force origin HEAD:gh-pages
echo "Veröffentlicht. Feed: $(python3 -c "import json;print(json.load(open('podcast.json'))['base_url'])")/feed.xml"
