#!/usr/bin/env bash
# Takes the screenshots of the JamCapture guide (content/guide), from the code of
# a JamCapture folder: give the one of a release, as readers install releases.
# Usage: tools/guide_screenshots.sh <JamCapture folder>
#
# It borrows the simulated musician of JamCapture (tests/musician.sh): a private
# sound session, temporary folders, invented songs. The sound card, the settings
# and the recordings of this computer are not touched. Same needs, plus ffmpeg
# with WebP.
set -euo pipefail
[ -f "${1:-}/tests/musician.sh" ] || { echo "usage: $0 <JamCapture folder>"; exit 2; }
HERE=$(cd "$(dirname "$0")/.." && pwd)
JAM=$(cd "$1" && pwd)
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

cp -r "$JAM/tests" "$WORK/tests"
for scenes in record takes loop; do cp "$HERE/tools/guide_scenes.mjs" "$WORK/tests/musician/guide-$scenes.mjs"; done
# A picture of one part of the page needs the browser itself.
sed -i 's/^  pages\.push(page);$/  page.tell = tell;\n&/' "$WORK/tests/musician/lib.mjs"
grep -q 'page\.tell = tell' "$WORK/tests/musician/lib.mjs" || { echo "tests/musician/lib.mjs has changed: page.tell not added"; exit 1; }
mkdir "$WORK/shots"
(cd "$JAM" && go build -o "$WORK/jamcapture" .)
JAMCAPTURE="$WORK/jamcapture" SHOTS="$WORK/shots" "$WORK/tests/musician.sh" guide-takes guide-record guide-loop

for name in jamcapture-record guide-record guide-backing guide-loop guide-takes guide-mix; do
    ffmpeg -v error -y -i "$WORK/shots/$name.png" -quality 88 "$HERE/static/img/$name.webp"
done
echo "Look at each static/img/guide-*.webp and jamcapture-record.webp before you commit them."
