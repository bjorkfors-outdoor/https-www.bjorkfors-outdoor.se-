#!/usr/bin/env bash
# Erzeugt aus den Original-Kundenfotos die Web-Fassungen (JPG + WebP).
#
# Die Originale (7008x4672, ~17 MB je Bild) liegen bewusst NICHT im Repo.
# Pfad zum Ordner mit den Originalen als erstes Argument uebergeben, z. B.:
#   ./scripts/build-images.sh ~/Downloads/wetransfer_a7400416-jpg_2026-08-24_1541
#
# Die Zuordnung unten ist die Bildregie der Seite: Zielname, Quelldatei,
# Breite in Pixeln und optional ein Ausschnitt "x,y,breite,hoehe" im
# Originalbild. Wer ein Motiv tauschen will, aendert hier die Quelldatei
# und laesst das Skript neu laufen.
#
# Die Quelldatei ist normalerweise nur der Dateiname ohne Endung; gesucht
# wird sie dann im uebergebenen Ordner. Enthaelt der Eintrag einen Schraegstrich,
# gilt er als vollstaendiger Pfad — so lassen sich einzelne Bilder aus anderen
# Ordnern einbinden, ohne die ganze Sammlung zu verschieben.

set -euo pipefail

SRC="${1:?Bitte den Ordner mit den Original-Fotos angeben}"
OUT="$(cd "$(dirname "$0")/.." && pwd)/assets/images"

# Zielname|Quelle|Breite|Ausschnitt (optional)
MAPPING="
betreiber|A7401039|900|1630,909,3200,2400
haus-haupthaus|A7401006|1200
haus-allhus-sommer|A7400991|1200
haus-flagge|A7400988|1200
teaser-fishing|A7400687|1200
teaser-kayak|A7400814|1200
teaser-umgebung|~/Desktop/Schweden 22/DSC03090.jpg|1200|0,1150,4348,3261
hero-angeln-boot|A7400507|1920
hero-angeln-see|A7400416|1920
hero-angeln-wurf|A7400626|1920
hero-angeln-ufer|A7400712|1920
paket-angeln|A7400466|1200
kanu-see|A7400927|1200
kajak-abendlicht|A7400818|1200
sup-see|A7400973|1200
ausflug-bp-mack|A7401082|1200
ausflug-valoe|A7401095|1200
ausflug-wandern-baden|A7400789|1200
ausflug-gardsbutik|A7401077|1200
ausflug-sportfischen|A7400614|1200
ausflug-katthult|~/Desktop/Schweden 22/DSC03091.jpg|1200|0,2300,4473,3100
ausflug-wildsafari|~/Desktop/Schweden 22/DSC03081.jpg|1200|0,1200,4432,3100
ausflug-schaeren|~/Downloads/wetransfer_a7406729-jpg_2026-09-02_1937/A7406914.ARW|1200|0,1400,7008,3272
"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "$MAPPING" | grep -v '^$' | while IFS='|' read -r name quelle breite ausschnitt; do
  case "$quelle" in
    */*) original="${quelle/#\~/$HOME}" ;;
      *) original="$SRC/$quelle.jpg" ;;
  esac
  if [ ! -f "$original" ]; then
    echo "  FEHLT: $original — uebersprungen" >&2
    continue
  fi

  # Sony-RAW (.ARW) kann nur sips lesen: erst in ein volles JPEG wandeln
  case "$original" in
    *.ARW|*.arw)
      sips -s format jpeg -s formatOptions 95 "$original" --out "$TMP/$name-raw.jpg" >/dev/null
      original="$TMP/$name-raw.jpg" ;;
  esac

  # Optionaler Ausschnitt: erst zuschneiden, dann wie gehabt weiterverarbeiten
  if [ -n "${ausschnitt:-}" ]; then
    zuschnitt="$TMP/$name.jpg"
    python3 - "$original" "$zuschnitt" "$ausschnitt" <<'PYCROP'
import sys
from PIL import Image
quelle, ziel, box = sys.argv[1], sys.argv[2], sys.argv[3]
x, y, b, h = (int(v) for v in box.split(','))
Image.open(quelle).crop((x, y, x + b, y + h)).save(ziel, quality=95)
PYCROP
    original="$zuschnitt"
  fi

  # JPEG: verlustbehaftet verkleinert, Qualitaet 80
  sips -Z "$breite" -s format jpeg -s formatOptions 72 "$original" --out "$OUT/$name.jpg" >/dev/null

  # WebP: direkt aus dem Original, damit nicht zweimal komprimiert wird
  cwebp -quiet -q 76 -resize "$breite" 0 "$original" -o "$OUT/$name.webp"

  printf '  %-20s %5s px   jpg %6s KB   webp %6s KB\n' \
    "$name" "$breite" \
    "$(( $(wc -c < "$OUT/$name.jpg") / 1024 ))" \
    "$(( $(wc -c < "$OUT/$name.webp") / 1024 ))"
done

echo "Fertig."
