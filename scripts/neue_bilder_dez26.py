#!/usr/bin/env python3
"""Neue Kundenfotos (Dez. 2026, Ordner „Neue Bider Schweden“) zuschneiden, verkleinern, EXIF/GPS entfernen.
Ausgabe: assets/images/<name>.jpg + .webp.  Zuschnitt: (Seitenverhältnis B/H, Mitte x, Mitte y als Anteil 0..1)."""
from pathlib import Path
from PIL import Image, ImageOps
QUELLE = Path.home() / "Downloads/Neue Bider Schweden"
ZIEL = Path(__file__).resolve().parent.parent / "assets/images"
BILDER = {  # name: (datei, breite, verhaeltnis, mx, my)
 "faenge-hecht-sonne":   ("IMG-20250508-WA0000.jpg", 900, 4/5, .66, .5),
 "faenge-zander-see":    ("IMG-20250506-WA0005.jpg", 900, 4/5, .50, .5),
 "faenge-hecht-boot":    ("IMG-20250924-WA0045.jpg", 900, 4/5, .55, .5),
 "faenge-barsch-ufer":   ("IMG-20250813-WA0000.jpg", 900, 4/5, .50, .45),
 "faenge-hecht-kapital":   ("201704704-IMG-20210217-WA0016.jpg", 900, 4/5, .45, .5),
 "faenge-zander":        ("1797624191-IMG-20210612-WA0003.jpg", 900, 4/5, .42, .5),
 "faenge-barsch-muetze": ("IMG-20250924-WA0010.jpg", 900, 4/5, .50, .45),
 "faenge-hecht-abend":   ("20260508_192153.jpg", 900, 4/5, .50, .5),
 "flotte-schriftzug":    ("DSC_3998.JPG", 1200, 4/3, .40, .55),
 "flotte-trailer":       ("DSC_4024 - kopie.JPG", 1200, 4/3, .45, .6),
 "flotte-echolot":       ("20250724_210410.jpg", 1200, 4/3, .45, .62),
 "ausruestung-raum":     ("20260525_120139.jpg", 900, 4/5, .50, .55),
 "ausruestung-koeder":   ("20260525_120036.jpg", 900, 4/5, .50, .45),
 "ausruestung-ruten":    ("20260524_112414.jpg", 900, 4/5, .45, .65),
 "hero-see-nebel":       ("DSC_1209.JPG", 1920, 3/2, .50, .5),
}
def schneide(im, r, mx, my):
    w, h = im.size
    if w / h > r: nw, nh = round(h * r), h
    else: nw, nh = w, round(w / r)
    x = min(max(round(mx * w - nw / 2), 0), w - nw); y = min(max(round(my * h - nh / 2), 0), h - nh)
    return im.crop((x, y, x + nw, y + nh))
for name, (datei, breite, r, mx, my) in BILDER.items():
    im = ImageOps.exif_transpose(Image.open(QUELLE / datei)).convert("RGB")
    if not name.startswith("hero-"):  # Großansicht für die Lightbox: ganzes Foto, ohne Zuschnitt
        g = im.copy(); g.thumbnail((1800, 1800), Image.LANCZOS)
        g.save(ZIEL / f"{name}-gross.webp", quality=80, method=6)
    im = schneide(im, r, mx, my); im = im.resize((breite, round(breite / r)), Image.LANCZOS)
    im.save(ZIEL / f"{name}.jpg", quality=82, optimize=True, progressive=True)   # ohne exif= -> keine Metadaten
    im.save(ZIEL / f"{name}.webp", quality=80, method=6)
    print(name, im.size, (ZIEL / f"{name}.webp").stat().st_size // 1024, "KB")
