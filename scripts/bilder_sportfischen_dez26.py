#!/usr/bin/env python3
"""Baut die neuen Kundenfotos (Dez. 2026) in Sportfischen-Seite (4 Sprachen) und Startseiten-Diashow ein.
Mehrfach ausführbar: Marker <!-- NEU-DEZ26 --> verhindert doppeltes Einfügen."""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
NB = " "
EM = '<em class="font-normal italic">'
T = {
 "de": dict(
  flotte=["Bootswand mit Schriftzug Björkfors Predator Fishing", "Zwei Angelboote auf dem Trailer am Seeufer", "Garmin-Echolot und Rutenhalter am Bug"],
  alt_lief='<strong class="font-semibold">Lieferung an andere Seen möglich</strong> — wir bringen die Angelboote dorthin, wo ihr angeln wollt.',
  neu_lief=f'<strong class="font-semibold">Mehrere Seen in einer Woche</strong> — wir bringen euer Boot per Trailer zum nächsten See, inklusive Spot- und Angelkartenberatung (ab 110{NB}€).',
  a_eye="Ausrüstung", a_h2=f"Alles {EM}dabei</em>.",
  a_p="Ruten müsst ihr nicht mitschleppen: In unserem Ausrüstungsraum warten Raubfisch-Sets mit zwei bis drei Ruten, geflochtener Schnur, Kescher, Lösezange und einer Box voller Kunstköder.",
  a_link="Preise fürs Angelset",
  a_alt=["Ausrüstungsraum mit Ruten, Köderwand und Werkzeugwagen", "Wand voller Kunstköder: Wobbler, Gummifische und Spinner", "Raubfischruten mit Kescher im Rutenständer"],
  f_eye="Fänge unserer Gäste", f_h2=f"Hecht, Zander, {EM}Barsch</em>.",
  f_p="Ein paar Fänge aus den letzten Jahren — direkt aus den Booten und vom Ufer bei Björkfors.",
  f_alt=["Gast mit großem Hecht im Sonnenschein", "Gast mit Zander auf dem offenen See", "Angler mit Hecht im Boot", "Angler mit Barsch am felsigen Ufer",
         "Angler mit großem Hecht im Boot", "Gast mit großem Zander", "Angler mit Barsch im Boot", "Angler mit Hecht im Boot im Abendlicht"]),
 "sv": dict(
  flotte=["Båtsida med texten Björkfors Predator Fishing", "Två fiskebåtar på trailer vid sjökanten", "Garmin-ekolod och spöhållare i fören"],
  alt_lief='<strong class="font-semibold">Leverans till andra sjöar möjlig</strong> — vi tar med fiskebåtarna dit ni vill fiska.',
  neu_lief=f'<strong class="font-semibold">Flera sjöar på en vecka</strong> — vi kör er båt på trailer till nästa sjö, inklusive tips om platser och fiskekort (från 110{NB}€).',
  a_eye="Utrustning", a_h2=f"Allt {EM}på plats</em>.",
  a_p="Ni behöver inte släpa med er spön: i vårt utrustningsrum väntar rovfiskeset med två till tre spön, flätlina, håv, peang och en låda full med beten.",
  a_link="Priser för fiskeset",
  a_alt=["Utrustningsrum med spön, betesvägg och verktygsvagn", "Vägg full med beten: wobblers, jiggar och spinnare", "Rovfiskespön och håv i spöstället"],
  f_eye="Gästernas fångster", f_h2=f"Gädda, gös, {EM}abborre</em>.",
  f_p="Några fångster från de senaste åren — direkt från båtarna och stranden vid Björkfors.",
  f_alt=["Gäst med stor gädda i solskenet", "Gäst med gös på öppna sjön", "Fiskare med gädda i båten", "Fiskare med abborre på klippstranden",
         "Fiskare med stor gädda i båten", "Gäst med stor gös", "Fiskare med abborre i båten", "Fiskare med gädda i båten i kvällsljus"]),
 "en": dict(
  flotte=["Boat hull with the Björkfors Predator Fishing lettering", "Two fishing boats on trailers by the lake", "Garmin fish finder and rod holder at the bow"],
  alt_lief="<strong class=\"font-semibold\">Delivery to other lakes available</strong> — we'll bring the fishing boats wherever you want to fish.",
  neu_lief='<strong class="font-semibold">Several lakes in one week</strong> — we trailer your boat to the next lake, including advice on spots and fishing permits (from €110).',
  a_eye="Equipment", a_h2=f"Everything {EM}ready</em>.",
  a_p="No need to bring your own rods: our tackle room has predator sets with two to three rods, braided line, landing net, forceps and a box full of lures.",
  a_link="Prices for tackle sets",
  a_alt=["Tackle room with rods, lure wall and tool trolley", "Wall full of lures: crankbaits, soft baits and spinners", "Predator rods and landing net in the rod rack"],
  f_eye="Our guests' catches", f_h2=f"Pike, zander, {EM}perch</em>.",
  f_p="A few catches from recent years — straight from the boats and the shore at Björkfors.",
  f_alt=["Guest with a big pike in the sunshine", "Guest with a zander on the open lake", "Angler with a pike in the boat", "Angler with a perch on the rocky shore",
         "Angler with a big pike in the boat", "Guest with a large zander", "Angler with a perch in the boat", "Angler with a pike in the boat in evening light"]),
 "nl": dict(
  flotte=["Bootzijde met opschrift Björkfors Predator Fishing", "Twee visboten op de trailer aan de oever", "Garmin-fishfinder en hengelhouder op de boeg"],
  alt_lief='<strong class="font-semibold">Levering aan andere meren mogelijk</strong> — wij brengen de visboten waar jullie willen vissen.',
  neu_lief=f'<strong class="font-semibold">Meerdere meren in één week</strong> — wij brengen jullie boot op de trailer naar het volgende meer, inclusief advies over stekken en visvergunningen (vanaf €{NB}110).',
  a_eye="Uitrusting", a_h2=f"Alles {EM}aanwezig</em>.",
  a_p="Hengels meeslepen is niet nodig: in onze uitrustingsruimte liggen roofvissets klaar met twee tot drie hengels, gevlochten lijn, schepnet, onthaaktang en een box vol kunstaas.",
  a_link="Prijzen voor vissets",
  a_alt=["Uitrustingsruimte met hengels, kunstaaswand en gereedschapswagen", "Wand vol kunstaas: pluggen, shads en spinners", "Roofvishengels en schepnet in het hengelrek"],
  f_eye="Vangsten van onze gasten", f_h2=f"Snoek, snoekbaars, {EM}baars</em>.",
  f_p="Een paar vangsten uit de afgelopen jaren — rechtstreeks uit de boten en vanaf de oever bij Björkfors.",
  f_alt=["Gast met grote snoek in de zon", "Gast met snoekbaars op het open meer", "Visser met snoek in de boot", "Visser met baars op de rotsachtige oever",
         "Visser met grote snoek in de boot", "Gast met grote snoekbaars", "Visser met baars in de boot", "Visser met snoek in de boot bij avondlicht"]),
}
FAENGE = ["faenge-hecht-sonne", "faenge-zander-see", "faenge-hecht-boot", "faenge-barsch-ufer",
          "faenge-hecht-kapital", "faenge-zander", "faenge-barsch-muetze", "faenge-hecht-abend"]
MARK = "<!-- NEU-DEZ26 -->"
IMG = 'class="{asp} h-full w-full object-cover transition-transform duration-700 ease-out hover:scale-[1.03]" loading="lazy"'


def bild(p, name, alt, w, h, asp):
    return (f'<picture><source srcset="{p}assets/images/{name}.webp" type="image/webp">'
            f'<img src="{p}assets/images/{name}.jpg" data-gross="{p}assets/images/{name}-gross.webp" alt="{alt}" width="{w}" height="{h}" {IMG.format(asp=asp)}></picture>')


def kopf(eye, h2, p):
    return (f'        <div class="max-w-2xl" data-animate>\n'
            f'          <p class="font-body text-xs font-medium uppercase tracking-[0.3em] text-forest-950/50">{eye}</p>\n'
            f'          <h2 class="mt-6 font-display text-3xl font-light leading-[1.15] text-forest-950 sm:text-5xl">{h2}</h2>\n'
            f'          <p class="mt-6 font-body text-lg leading-relaxed text-forest-950/70">{p}</p>\n'
            f'        </div>\n')


def liste(eintraege, ul_klasse):
    return (f'        <ul class="{ul_klasse}" data-animate>\n' +
            "".join(f'          <li class="{k}overflow-hidden rounded-2xl bg-forest-800">{b}</li>\n' for k, b in eintraege) +
            '        </ul>\n')


def sportfischen(lang, datei):
    t, p = T[lang], ("" if lang == "sv" else "../")
    s = datei.read_text()
    if MARK in s:
        print(datei, "schon eingebaut"); return
    # 1) Flotte: Fotoreihe vor dem Trailer-Hinweis einfügen, Hinweistext ersetzen
    assert s.count(t["alt_lief"]) == 1, (datei, "Lieferungstext")
    i = s.rindex("        <p ", 0, s.index(t["alt_lief"]))
    reihe = f"        {MARK}\n" + liste(
        [("", bild(p, n, a, 1200, 900, "aspect-[4/3]")) for n, a in zip(["flotte-schriftzug", "flotte-trailer", "flotte-echolot"], t["flotte"])],
        "mt-7 grid grid-cols-1 gap-3 sm:grid-cols-3 sm:gap-4") + "\n"
    s = s[:i] + reihe + s[i:]
    s = s.replace(t["alt_lief"], t["neu_lief"])
    # 2) Ausrüstung + Fänge vor dem nächsten Abschnitt (Paket)
    j = s.index("    <!-- ============", s.index(MARK))
    aus_bilder = [("col-span-2 lg:col-span-1 " if k == 0 else "",
                   bild(p, n, a, 900, 1125, "aspect-[3/2] lg:aspect-[4/5]" if k == 0 else "aspect-[4/5]"))
                  for k, (n, a) in enumerate(zip(["ausruestung-raum", "ausruestung-koeder", "ausruestung-ruten"], t["a_alt"]))]
    aus = (f'    <!-- ============ AUSRÜSTUNG (Kundenfotos Dez. 2026) ============ -->\n'
           f'    <section class="border-t border-forest-950/10 bg-white/50 py-24 sm:py-32" aria-label="{t["a_eye"]}">\n'
           f'      <div class="mx-auto max-w-7xl px-5 sm:px-8">\n' + kopf(t["a_eye"], t["a_h2"], t["a_p"]) +
           liste(aus_bilder, "mt-14 grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-3") +
           f'        <a href="preisliste.html" class="editorial-link mt-10 inline-block font-body text-xs font-semibold uppercase tracking-[0.1em] text-forest-950">{t["a_link"]}</a>\n'
           f'      </div>\n    </section>\n\n')
    fae = (f'    <!-- ============ FÄNGE UNSERER GÄSTE (Kundenfotos Dez. 2026) ============ -->\n'
           f'    <section class="border-t border-forest-950/10 bg-cream py-24 sm:py-32" aria-label="{t["f_eye"]}">\n'
           f'      <div class="mx-auto max-w-7xl px-5 sm:px-8">\n' + kopf(t["f_eye"], t["f_h2"], t["f_p"]) +
           liste([("", bild(p, n, a, 900, 1125, "aspect-[4/5]")) for n, a in zip(FAENGE, t["f_alt"])],
                 "mt-14 grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4") +
           f'      </div>\n    </section>\n\n')
    s = s[:j] + aus + fae + s[j:]
    datei.write_text(s)
    print(datei, "ok")


def startseite(lang, datei):
    p = "" if lang == "sv" else "../"
    s = datei.read_text()
    if "hero-see-nebel" in s:
        print(datei, "schon eingebaut"); return
    a = f'<picture><source srcset="{p}assets/images/hero-see-daemmerung2.webp"'
    assert s.count(a) == 1, datei
    e = s.index("</picture>", s.index(a)) + len("</picture>")
    neu = (f'\n        <picture><source srcset="{p}assets/images/hero-see-nebel.webp" type="image/webp">'
           f'<img src="{p}assets/images/hero-see-nebel.jpg" alt="" class="fade-slide" loading="lazy" onerror="this.remove()"></picture>')
    datei.write_text(s[:e] + neu + s[e:])
    print(datei, "ok")


if __name__ == "__main__":
    for lang, ordner in (("sv", ""), ("de", "de/"), ("en", "en/"), ("nl", "nl/")):
        sportfischen(lang, R / f"{ordner}sportfischen.html")
        startseite(lang, R / f"{ordner}index.html")
