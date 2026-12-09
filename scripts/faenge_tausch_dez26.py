#!/usr/bin/env python3
"""09.12.2026: Zwei Fangfotos ohne Bildrechte raus (faenge-hecht-sonne, faenge-zander-see),
fünf neue Fotos (Rechte vom Kunden bestätigt) rein. Galerie „Fänge unserer Gäste“ danach 11 Bilder.
Bilder: zuschneiden 4:5, ohne EXIF/GPS, plus Großfassung für die Lightbox. HTML: in allen 4 Sprachen."""
import re
from pathlib import Path
from PIL import Image, ImageOps

R = Path(__file__).resolve().parent.parent
QUELLE = Path.home() / "Downloads/Neue Bider Schweden"
ZIEL = R / "assets/images"

NEU = {  # name: (datei, mx, my)  – Zuschnitt 4:5, 900 px breit
    "faenge-barsch-see":     ("IMG_0806.jpeg", .52, .5),
    "faenge-hecht-wobbler":  ("IMG_0887.jpeg", .5, .5),
    "faenge-hecht-koeder":   ("IMG_0784.jpeg", .5, .5),
    "faenge-hecht-schilf":   ("Unknown-1.jpeg", .5, .45),
    "faenge-barsch-spiegel": ("IMG_4016.jpeg", .5, .45),
}
ALT = {
    "de": ["Angler mit kräftigem Barsch auf dem See", "Angler mit Hecht und Wobbler im Boot",
           "Hechtkopf mit orangefarbenem Gummifisch", "Angler mit Hecht vor herbstlichem Schilfufer",
           "Angler mit Barsch auf spiegelglattem See"],
    "sv": ["Fiskare med en rejäl abborre på sjön", "Fiskare med gädda och wobbler i båten",
           "Gäddhuvud med orange gummifisk", "Fiskare med gädda framför höstlig vassstrand",
           "Fiskare med abborre på spegelblank sjö"],
    "en": ["Angler with a solid perch on the lake", "Angler with a pike and crankbait in the boat",
           "Pike head with an orange soft lure", "Angler with a pike in front of an autumn reed bank",
           "Angler with a perch on a mirror-calm lake"],
    "nl": ["Visser met een flinke baars op het meer", "Visser met snoek en plug in de boot",
           "Snoekkop met oranje shad", "Visser met snoek voor een herfstige rietkraag",
           "Visser met baars op een spiegelglad meer"],
}
RAUS = ["faenge-hecht-sonne", "faenge-zander-see", "faenge-release"]  # release: anderes Gewässer, auf Wunsch raus
# Reihenfolge der 12 Kacheln (gemischt, damit nicht vier Hechte nebeneinander stehen)
BREIT = "faenge-hecht-wobbler"  # Querformat, belegt 2 Kacheln (11 Bilder -> volle Reihen)
REIHE = ["faenge-hecht-wobbler", "faenge-barsch-see", "faenge-hecht-boot", "faenge-barsch-ufer",
         "faenge-hecht-koeder", "faenge-hecht-kapital", "faenge-zander",
         "faenge-hecht-schilf", "faenge-barsch-spiegel", "faenge-barsch-muetze", "faenge-hecht-abend"]
IMG = 'class="aspect-[4/5] h-full w-full object-cover transition-transform duration-700 ease-out hover:scale-[1.03]" loading="lazy"'


def schneide(im, r, mx, my):
    w, h = im.size
    if w / h > r: nw, nh = round(h * r), h
    else: nw, nh = w, round(w / r)
    x = min(max(round(mx * w - nw / 2), 0), w - nw); y = min(max(round(my * h - nh / 2), 0), h - nh)
    return im.crop((x, y, x + nw, y + nh))


def bilder():
    for name, (datei, mx, my) in NEU.items():
        im = ImageOps.exif_transpose(Image.open(QUELLE / datei)).convert("RGB")
        g = im.copy(); g.thumbnail((1800, 1800), Image.LANCZOS)
        g.save(ZIEL / f"{name}-gross.webp", quality=80, method=6)
        r, gr = ((8 / 5, (1800, 1125)) if name == BREIT else (4 / 5, (900, 1125)))
        im = schneide(im, r, mx, my).resize(gr, Image.LANCZOS)
        im.save(ZIEL / f"{name}.jpg", quality=82, optimize=True, progressive=True)  # ohne exif= -> keine Metadaten
        im.save(ZIEL / f"{name}.webp", quality=80, method=6)
        print(name, (ZIEL / f"{name}.webp").stat().st_size // 1024, "KB")


def li(p, name, alt):
    if name == BREIT:  # Handy: eigene Reihe 8:5; ab lg: Höhe kommt von den Nachbarkacheln
        return (f'          <li class="relative col-span-2 aspect-[8/5] overflow-hidden rounded-2xl bg-forest-800 lg:aspect-auto"><picture><source srcset="{p}assets/images/{name}.webp" type="image/webp">'
                f'<img src="{p}assets/images/{name}.jpg" data-gross="{p}assets/images/{name}-gross.webp" alt="{alt}" width="1800" height="1125" class="absolute inset-0 h-full w-full object-cover transition-transform duration-700 ease-out hover:scale-[1.03]" loading="lazy"></picture></li>\n')
    return (f'          <li class="overflow-hidden rounded-2xl bg-forest-800"><picture><source srcset="{p}assets/images/{name}.webp" type="image/webp">'
            f'<img src="{p}assets/images/{name}.jpg" data-gross="{p}assets/images/{name}-gross.webp" alt="{alt}" width="900" height="1125" {IMG}></picture></li>\n')


def html(lang, datei):
    p = "" if lang == "sv" else "../"
    s = datei.read_text()
    a = s.index("FÄNGE UNSERER GÄSTE")
    u0 = s.index("<ul ", a); u1 = s.index("</ul>", u0)
    kopf = s[u0:s.index("\n", u0) + 1]
    alt = {name: re.search(r'<li .*?' + name + r'\.webp.*?</li>\n', s[u0:u1]).group(0) for name in REIHE if name not in NEU}
    for name, text in zip(NEU, ALT[lang]):
        alt[name] = li(p, name, text)
    s = s[:u0] + kopf + "".join(alt[n] for n in REIHE) + "        " + s[u1:]
    for r in RAUS:
        assert r not in s, (datei, r)
    datei.write_text(s)
    print(datei.relative_to(R), "ok")


if __name__ == "__main__":
    bilder()
    for lang, ordner in (("sv", ""), ("de", "de/"), ("en", "en/"), ("nl", "nl/")):
        html(lang, R / f"{ordner}sportfischen.html")
