#!/usr/bin/env python3
"""Preisliste 2027 (in Euro) in alle 4 Sprachversionen schreiben.

Quelle: Preisliste 2027 von Reina & Ronald (06.12.2026) + ihre Antworten (08.12.2026):
Paket B = 852,50 € (nicht 890 €), nur Euro in allen Sprachen, Werbetext darf gekürzt werden,
weggefallen: Mittagessen ab 8 Personen, Lugnet andere Zeiträume, Kanu-Lieferung an andere Seen.
Borrelplank bleibt (Snackbrett zum Getränk, auf Bestellung).

Ersetzt in */preisliste.html den Bereich zwischen INTRO und CTA, „2026“ in Titel/Breadcrumb,
außerdem die Kronen-Angaben in sportfischen.html und den Währungssatz in agb.html.
Aufruf (im Repo-Wurzelordner): python3 scripts/preisliste_2027.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Beträge in Euro (Cent-genau), einmal für alle Sprachen
P = dict(boot_tag=185, boot_woche=1110, boot_kaution=250, boot_reinigung=100, guide=225, see1=110, see2=200,
         set_tag=25, set_woche=125, set_kaution=45,
         erw=65, kind=32.5, hund=10,
         lug_woche=595, lug_mitte=450, lug_rein=100, lug_waesche=15,
         allhus=250, bnb=1250,
         fruehst=15, fruehst_kind=7.5, lunch=10, abend=27.5, borrel=17,
         kanu=30, kajak1=40, kajak2=50, sup=30, transfer=100,
         paket_a=1115, paket_b=852.5)


def eur(betrag, lang):
    ganz = float(betrag).is_integer()
    zahl = f"{int(betrag):,}" if ganz else f"{betrag:,.2f}"
    if lang == "en":
        return "€" + zahl
    zahl = zahl.replace(",", "X").replace(".", ",")
    zahl = zahl.replace("X", "\u00a0" if lang == "sv" else ".")
    return ("€\u00a0" + zahl) if lang == "nl" else (zahl + "\u00a0€")


T = {
 "de": dict(
  jahr="Preisliste 2027", ganz="inklusive", anfrage="auf Anfrage", gratis="gratis",
  lead='Alle Preise in Euro inklusive Mehrwertsteuer, zuzüglich Kraftstoff und Angelschein (Fiskekort), sofern nicht anders angegeben. Reserviert wird per Buchungsanfrage, Details zur Anzahlung in den <a href="agb.html" class="editorial-link text-forest-950/85">AGB</a>.',
  lead2="Neben unseren festen Raubfisch-Arrangements stellen wir euch gern ein Angelpaket nach Wunsch zusammen: vom Transfer ab Linköping über die passenden Angelkarten bis zum Lunchpaket fürs Boot.",
  pak_h='7-Tage-Raubfisch-<em class="font-normal italic">Arrangement</em>',
  pak_p="Zwei Sportfischer pro Boot. Angelboot QWEST RF 500 mit Minn Kota Spot-Lock und Trailer: 7 Tage mieten, 6 bezahlen.",
  ab="ab", pro_person="pro Person",
  pak=[("Option A", "Im B&amp;B", "paket_a", ["7 Nächte im B&amp;B", "Frühstücksbuffet an jedem Morgen", "7 Tage Angelboot QWEST RF 500"], "zzgl. Kraftstoff und Angelschein"),
       ("Option B", "Im Ferienhaus „Lugnet“", "paket_b", ["7 Nächte im Ferienhaus „Lugnet“", "7 Tage Angelboot QWEST RF 500"], "zzgl. Endreinigung Ferienhaus ({lug_rein}), Kraftstoff und Angelschein")],
  tag="pro Tag", pnacht="pro Person / Nacht", ptag="pro Person / Tag", pp="pro Person", hnacht="pro Hund / Nacht", fahrt="pro Fahrt",
  boxen=[
   ('Angelboote &amp; <em class="font-normal italic">Guide</em>', [
     ("Angelboot QWEST RF 500", "Aluminium, 20 PS 4-Takt, Minn Kota 80 lbs Bugmotor mit Spot-Lock, Garmin Striker 9″ Echolot, Trailer, Rutenhalter", "boot_tag", "tag"),
     ("Angelboot pro Woche", "7 Tage mieten, 6 bezahlen", "boot_woche", ""),
     ("Kaution pro Boot", "vor Ort", "boot_kaution", ""),
     ("Erfahrener Angelguide", "Åsunden oder umliegende Seen", "guide", "tag"),
     ("Mehrere Seen: ein Seewechsel", "Trailer-Service inkl. Spot- und Angelkartenberatung", "see1", ""),
     ("Mehrere Seen: zwei Seen in einer Woche", "Trailer-Service inkl. Spot- und Angelkartenberatung", "see2", "")],
    'Bitte gebt das Boot sauber und leer zurück, sonst behalten wir {boot_reinigung} Reinigungskosten von der Kaution ein. Mehr zu Booten und Revier auf der Seite <a href="sportfischen.html" class="editorial-link text-forest-950/80">Sportfischen</a>.'),
   ('Angel<em class="font-normal italic">ausrüstung</em>', [
     ("Raubfisch-Angelset", "2 bis 3 Ruten mit Rolle, geflochtene Schnur, Kescher, Lösezange und Kunstköderbox", "set_tag", "ptag"),
     ("Raubfisch-Angelset pro Woche", "", "set_woche", "pp"),
     ("Kaution pro Set", "", "set_kaution", "")],
    "Verlorene Kunstköder werden nachträglich abgerechnet."),
   ('Kanu, Kajak &amp; <em class="font-normal italic">SUP</em>', [
     ("Kanu 3-Sitzer", "", "kanu", "tag"), ("Kajak 1-Sitzer", "", "kajak1", "tag"),
     ("Kajak 2-Sitzer", "", "kajak2", "tag"), ("SUP-Board", "", "sup", "tag")],
    "Komplette Ausrüstung inklusive. Auch ideal, um flache Schilfgürtel und Buchten zu befischen."),
   ('<em class="font-normal italic">Verpflegung</em>', [
     ("Schwedische Fika bei der Ankunft", "", "GRATIS", ""),
     ("Frühstücksbuffet", "", "fruehst", "ptag"),
     ("Frühstücksbuffet Kinder", "bis 12 Jahre", "fruehst_kind", "ptag"),
     ("Lunchpaket fürs Boot", "mit Thermoskanne Kaffee oder Tee", "lunch", "ptag"),
     ("Hausgemachtes Abendessen, 2 Gänge", "frisch zubereitet mit regionalen Produkten", "abend", "pp"),
     ("Borrelplank auf Bestellung", "Snackbrett mit Fleisch, Lachs, Käse und Obst zum Feierabendgetränk", "borrel", "pp"),
     ("BBQ mit Catering", "regionales Fleisch und Spezialitäten, ideal für Gruppen", "ANFRAGE", "")],
    "Kein Alkoholverkauf vor Ort, eigene Getränke sind willkommen."),
   ('Pension &amp; <em class="font-normal italic">Unterkünfte</em>', [
     ("Übernachtung Erwachsene", "", "erw", "pnacht"),
     ("Übernachtung Kinder", "bis 12 Jahre", "kind", "pnacht"),
     ("Bettwäsche, Handtücher und Endreinigung", "", "INKL", "")], ""),
   ('Ferienhaus <em class="font-normal italic">„Lugnet“</em> (Stuga)', [
     ("Pro Woche", "7 Tage", "lug_woche", ""),
     ("Wochenmitte", "Montag bis Freitag", "lug_mitte", ""),
     ("Endreinigung", "verpflichtend", "lug_rein", ""),
     ("Bettwäsche und Handtücher", "optional", "lug_waesche", "pp")], ""),
   ('Ganze Häuser <em class="font-normal italic">mieten</em>', [
     ("Allhuset", "", "allhus", "tag"),
     ("B&amp;B komplett mieten", "alle Zimmer", "bnb", "tag"),
     ("Bettwäsche und Reinigung", "", "INKL", "")],
    "Ideal für Angelvereine und größere Gruppen. Verpflegung siehe oben."),
   ('Anreise &amp; <em class="font-normal italic">Hunde</em>', [
     ("Transfer Björkfors–Flughafen Linköping", "maximal 4 Personen", "transfer", "fahrt"),
     ("Hunde sind herzlich willkommen", "", "hund", "hnacht")],
    "Der Transfer passt gut zu Flügen Amsterdam–Linköping."),
  ],
  sport_meta=("Fixpreisen ab 1.500 kr/Tag", "Fixpreisen ab {boot_tag}/Tag"),
  sport_li=("Transfer ab Linköping buchbar — 1.000 kr pro Fahrt", "Transfer ab Linköping buchbar — {transfer} pro Fahrt"),
  agb=("Alle Preise verstehen sich in Schwedischen Kronen (SEK)", "Alle Preise verstehen sich in Euro (EUR)"),
 ),
 "sv": dict(
  jahr="Prislista 2027", ganz="ingår", anfrage="på förfrågan", gratis="gratis",
  lead='Alla priser i euro inklusive moms, exklusive bränsle och fiskekort om inget annat anges. Ni reserverar via en bokningsförfrågan, detaljer om handpenning finns i <a href="agb.html" class="editorial-link text-forest-950/85">villkoren</a>.',
  lead2="Utöver våra fasta rovfiskepaket sätter vi gärna ihop ett fiskepaket efter era önskemål: från transfer från Linköping och rätt fiskekort till lunchpaket till båten.",
  pak_h='Rovfiskepaket <em class="font-normal italic">7 dagar</em>',
  pak_p="Två sportfiskare per båt. Fiskebåt QWEST RF 500 med Minn Kota Spot-Lock och trailer: hyr 7 dagar, betala för 6.",
  ab="från", pro_person="per person",
  pak=[("Alternativ A", "På B&amp;B", "paket_a", ["7 nätter på B&amp;B", "Frukostbuffé varje morgon", "7 dagar fiskebåt QWEST RF 500"], "exkl. bränsle och fiskekort"),
       ("Alternativ B", "I stugan ”Lugnet”", "paket_b", ["7 nätter i stugan ”Lugnet”", "7 dagar fiskebåt QWEST RF 500"], "exkl. slutstädning stugan ({lug_rein}), bränsle och fiskekort")],
  tag="per dag", pnacht="per person / natt", ptag="per person / dag", pp="per person", hnacht="per hund / natt", fahrt="per resa",
  boxen=[
   ('Fiskebåtar &amp; <em class="font-normal italic">guide</em>', [
     ("Fiskebåt QWEST RF 500", "aluminium, 20 hk 4-takt, Minn Kota 80 lbs bogmotor med Spot-Lock, Garmin Striker 9″ ekolod, trailer, spöhållare", "boot_tag", "tag"),
     ("Fiskebåt per vecka", "hyr 7 dagar, betala för 6", "boot_woche", ""),
     ("Deposition per båt", "på plats", "boot_kaution", ""),
     ("Erfaren fiskeguide", "Åsunden eller sjöar i närheten", "guide", "tag"),
     ("Flera sjöar: ett sjöbyte", "trailerservice inkl. råd om platser och fiskekort", "see1", ""),
     ("Flera sjöar: två sjöar på en vecka", "trailerservice inkl. råd om platser och fiskekort", "see2", "")],
    'Lämna tillbaka båten ren och tom, annars behåller vi {boot_reinigung} i städavgift från depositionen. Mer om båtar och vatten på sidan <a href="sportfischen.html" class="editorial-link text-forest-950/80">Sportfiske</a>.'),
   ('Fiske<em class="font-normal italic">utrustning</em>', [
     ("Rovfiskeset", "2 till 3 spön med rulle, flätlina, håv, peang och betesask", "set_tag", "ptag"),
     ("Rovfiskeset per vecka", "", "set_woche", "pp"),
     ("Deposition per set", "", "set_kaution", "")],
    "Förlorade beten debiteras i efterhand."),
   ('Kanot, kajak &amp; <em class="font-normal italic">SUP</em>', [
     ("Kanot 3-sitsig", "", "kanu", "tag"), ("Kajak 1-sitsig", "", "kajak1", "tag"),
     ("Kajak 2-sitsig", "", "kajak2", "tag"), ("SUP-bräda", "", "sup", "tag")],
    "Komplett utrustning ingår. Perfekt även för att fiska i grunda vassar och vikar."),
   ('<em class="font-normal italic">Mat</em>', [
     ("Svensk fika vid ankomst", "", "GRATIS", ""),
     ("Frukostbuffé", "", "fruehst", "ptag"),
     ("Frukostbuffé barn", "upp till 12 år", "fruehst_kind", "ptag"),
     ("Lunchpaket till båten", "med termos kaffe eller te", "lunch", "ptag"),
     ("Hemlagad middag, 2 rätter", "nylagad med lokala råvaror", "abend", "pp"),
     ("Plockbricka (borrelplank) på beställning", "kött, lax, ost och frukt till en drink efter fisket", "borrel", "pp"),
     ("BBQ med catering", "lokalt kött och specialiteter, perfekt för grupper", "ANFRAGE", "")],
    "Ingen alkoholförsäljning på plats, egna drycker är välkomna."),
   ('Pensionat &amp; <em class="font-normal italic">boende</em>', [
     ("Övernattning vuxen", "", "erw", "pnacht"),
     ("Övernattning barn", "upp till 12 år", "kind", "pnacht"),
     ("Sängkläder, handdukar och slutstädning", "", "INKL", "")], ""),
   ('Stugan <em class="font-normal italic">”Lugnet”</em>', [
     ("Per vecka", "7 dagar", "lug_woche", ""),
     ("Midvecka", "måndag till fredag", "lug_mitte", ""),
     ("Slutstädning", "obligatorisk", "lug_rein", ""),
     ("Sängkläder och handdukar", "valfritt", "lug_waesche", "pp")], ""),
   ('Hyr hela <em class="font-normal italic">huset</em>', [
     ("Allhuset", "", "allhus", "tag"),
     ("Hela B&amp;B:t", "alla rum", "bnb", "tag"),
     ("Sängkläder och städning", "", "INKL", "")],
    "Perfekt för fiskeklubbar och större grupper. Mat, se ovan."),
   ('Resa &amp; <em class="font-normal italic">hundar</em>', [
     ("Transfer Björkfors–Linköpings flygplats", "max 4 personer", "transfer", "fahrt"),
     ("Hundar är varmt välkomna", "", "hund", "hnacht")],
    "Transfern passar bra till flyg Amsterdam–Linköping."),
  ],
  sport_meta=("fasta priser från 1 500 kr/dag", "fasta priser från {boot_tag}/dag"),
  sport_li=("Transfer från Linköping bokningsbar — 1 000 kr per resa", "Transfer från Linköping bokningsbar — {transfer} per resa"),
  agb=("Alla priser anges i svenska kronor (SEK)", "Alla priser anges i euro (EUR)"),
 ),
 "en": dict(
  jahr="Price list 2027", ganz="included", anfrage="on request", gratis="free",
  lead='All prices in euros including VAT, plus fuel and fishing licence (fiskekort) unless stated otherwise. You reserve via booking request, deposit details are in the <a href="agb.html" class="editorial-link text-forest-950/85">terms &amp; conditions</a>.',
  lead2="Besides our fixed predator fishing packages, we're happy to put together a fishing trip to your wishes: from the transfer from Linköping and the right fishing licences to a packed lunch for the boat.",
  pak_h='7-day predator fishing <em class="font-normal italic">package</em>',
  pak_p="Two anglers per boat. Fishing boat QWEST RF 500 with Minn Kota Spot-Lock and trailer: rent 7 days, pay for 6.",
  ab="from", pro_person="per person",
  pak=[("Option A", "At the B&amp;B", "paket_a", ["7 nights at the B&amp;B", "Breakfast buffet every morning", "7 days fishing boat QWEST RF 500"], "plus fuel and fishing licence"),
       ("Option B", "In the “Lugnet” cottage", "paket_b", ["7 nights in the “Lugnet” cottage", "7 days fishing boat QWEST RF 500"], "plus final cleaning of the cottage ({lug_rein}), fuel and fishing licence")],
  tag="per day", pnacht="per person / night", ptag="per person / day", pp="per person", hnacht="per dog / night", fahrt="per trip",
  boxen=[
   ('Fishing boats &amp; <em class="font-normal italic">guide</em>', [
     ("Fishing boat QWEST RF 500", "aluminium, 20 hp 4-stroke, Minn Kota 80 lbs bow motor with Spot-Lock, Garmin Striker 9″ fish finder, trailer, rod holders", "boot_tag", "tag"),
     ("Fishing boat per week", "rent 7 days, pay for 6", "boot_woche", ""),
     ("Deposit per boat", "on site", "boot_kaution", ""),
     ("Experienced fishing guide", "Åsunden or nearby lakes", "guide", "tag"),
     ("Several lakes: one lake change", "trailer service incl. advice on spots and fishing licences", "see1", ""),
     ("Several lakes: two lakes in one week", "trailer service incl. advice on spots and fishing licences", "see2", "")],
    'Please return the boat clean and empty, otherwise we keep {boot_reinigung} cleaning costs from the deposit. More about the boats and the waters on the <a href="sportfischen.html" class="editorial-link text-forest-950/80">Sport fishing</a> page.'),
   ('Fishing <em class="font-normal italic">gear</em>', [
     ("Predator fishing set", "2 to 3 rods with reel, braided line, landing net, pliers and lure box", "set_tag", "ptag"),
     ("Predator fishing set per week", "", "set_woche", "pp"),
     ("Deposit per set", "", "set_kaution", "")],
    "Lost lures are charged afterwards."),
   ('Canoe, kayak &amp; <em class="font-normal italic">SUP</em>', [
     ("Canoe, 3 seats", "", "kanu", "tag"), ("Kayak, 1 seat", "", "kajak1", "tag"),
     ("Kayak, 2 seats", "", "kajak2", "tag"), ("SUP board", "", "sup", "tag")],
    "Complete equipment included. Also great for fishing shallow reed beds and bays."),
   ('<em class="font-normal italic">Food</em>', [
     ("Swedish fika on arrival", "", "GRATIS", ""),
     ("Breakfast buffet", "", "fruehst", "ptag"),
     ("Breakfast buffet children", "up to 12 years", "fruehst_kind", "ptag"),
     ("Packed lunch for the boat", "with a thermos of coffee or tea", "lunch", "ptag"),
     ("Homemade dinner, 2 courses", "freshly cooked with local produce", "abend", "pp"),
     ("Borrelplank snack board on order", "meat, salmon, cheese and fruit with a drink after fishing", "borrel", "pp"),
     ("BBQ with catering", "local meat and specialities, great for groups", "ANFRAGE", "")],
    "No alcohol sold on site, your own drinks are welcome."),
   ('Guesthouse &amp; <em class="font-normal italic">rooms</em>', [
     ("Overnight stay adults", "", "erw", "pnacht"),
     ("Overnight stay children", "up to 12 years", "kind", "pnacht"),
     ("Bed linen, towels and final cleaning", "", "INKL", "")], ""),
   ('The <em class="font-normal italic">“Lugnet”</em> cottage', [
     ("Per week", "7 days", "lug_woche", ""),
     ("Midweek", "Monday to Friday", "lug_mitte", ""),
     ("Final cleaning", "mandatory", "lug_rein", ""),
     ("Bed linen and towels", "optional", "lug_waesche", "pp")], ""),
   ('Rent whole <em class="font-normal italic">houses</em>', [
     ("Allhuset", "", "allhus", "tag"),
     ("The entire B&amp;B", "all rooms", "bnb", "tag"),
     ("Bed linen and cleaning", "", "INKL", "")],
    "Ideal for angling clubs and larger groups. For food, see above."),
   ('Getting here &amp; <em class="font-normal italic">dogs</em>', [
     ("Transfer Björkfors–Linköping Airport", "max. 4 people", "transfer", "fahrt"),
     ("Dogs are very welcome", "", "hund", "hnacht")],
    "The transfer fits well with flights Amsterdam–Linköping."),
  ],
  sport_meta=("fixed prices from 1,500 kr/day", "fixed prices from {boot_tag}/day"),
  sport_li=("Transfer available from Linköping — 1,000 kr per trip", "Transfer available from Linköping — {transfer} per trip"),
  agb=("All prices are in Swedish kronor (SEK)", "All prices are in euros (EUR)"),
 ),
 "nl": dict(
  jahr="Prijslijst 2027", ganz="inbegrepen", anfrage="op aanvraag", gratis="gratis",
  lead='Alle prijzen in euro inclusief btw, exclusief brandstof en visvergunning (fiskekort), tenzij anders vermeld. Reserveren doen jullie via een boekingsaanvraag, details over de aanbetaling staan in de <a href="agb.html" class="editorial-link text-forest-950/85">algemene voorwaarden</a>.',
  lead2="Naast onze vaste roofvisarrangementen stellen we graag een vispakket naar jullie wensen samen: van de transfer vanaf Linköping en de juiste visvergunningen tot een lunchpakket voor op de boot.",
  pak_h='7-daags roofvis<em class="font-normal italic">arrangement</em>',
  pak_p="Twee sportvissers per boot. Visboot QWEST RF 500 met Minn Kota Spot-Lock en trailer: 7 dagen huren, 6 betalen.",
  ab="vanaf", pro_person="per persoon",
  pak=[("Optie A", "In de B&amp;B", "paket_a", ["7 nachten in de B&amp;B", "Ontbijtbuffet elke ochtend", "7 dagen visboot QWEST RF 500"], "exclusief brandstof en visvergunning"),
       ("Optie B", "In vakantiehuis ‘Lugnet’", "paket_b", ["7 nachten in vakantiehuis ‘Lugnet’", "7 dagen visboot QWEST RF 500"], "exclusief eindschoonmaak vakantiehuis ({lug_rein}), brandstof en visvergunning")],
  tag="per dag", pnacht="per persoon / nacht", ptag="per persoon / dag", pp="per persoon", hnacht="per hond / nacht", fahrt="per rit",
  boxen=[
   ('Visboten &amp; <em class="font-normal italic">gids</em>', [
     ("Visboot QWEST RF 500", "aluminium, 20 pk 4-takt, Minn Kota 80 lbs boegmotor met Spot-Lock, Garmin Striker 9″ fishfinder, trailer, hengelhouders", "boot_tag", "tag"),
     ("Visboot per week", "7 dagen huren, 6 betalen", "boot_woche", ""),
     ("Borg per boot", "ter plaatse", "boot_kaution", ""),
     ("Ervaren visgids", "Åsunden of meren in de buurt", "guide", "tag"),
     ("Meerdere meren: één keer wisselen", "trailerservice incl. advies over stekken en visvergunningen", "see1", ""),
     ("Meerdere meren: twee meren in één week", "trailerservice incl. advies over stekken en visvergunningen", "see2", "")],
    'Lever de boot schoon en leeg in, anders houden we {boot_reinigung} schoonmaakkosten in op de borg. Meer over de boten en het viswater op de pagina <a href="sportfischen.html" class="editorial-link text-forest-950/80">Sportvissen</a>.'),
   ('Vis<em class="font-normal italic">uitrusting</em>', [
     ("Roofvisset", "2 tot 3 hengels met molen, gevlochten lijn, schepnet, onthaaktang en kunstaasdoos", "set_tag", "ptag"),
     ("Roofvisset per week", "", "set_woche", "pp"),
     ("Borg per set", "", "set_kaution", "")],
    "Verloren kunstaas wordt achteraf verrekend."),
   ('Kano, kajak &amp; <em class="font-normal italic">SUP</em>', [
     ("Kano 3-persoons", "", "kanu", "tag"), ("Kajak 1-persoons", "", "kajak1", "tag"),
     ("Kajak 2-persoons", "", "kajak2", "tag"), ("SUP-board", "", "sup", "tag")],
    "Complete uitrusting inbegrepen. Ook ideaal om ondiepe rietkragen en baaien te bevissen."),
   ('<em class="font-normal italic">Eten</em>', [
     ("Zweedse fika bij aankomst", "", "GRATIS", ""),
     ("Ontbijtbuffet", "", "fruehst", "ptag"),
     ("Ontbijtbuffet kinderen", "tot 12 jaar", "fruehst_kind", "ptag"),
     ("Lunchpakket voor op de boot", "met thermoskan koffie of thee", "lunch", "ptag"),
     ("Huisgemaakt diner, 2 gangen", "vers bereid met streekproducten", "abend", "pp"),
     ("Borrelplank op bestelling", "vlees, zalm, kaas en fruit bij een drankje na het vissen", "borrel", "pp"),
     ("BBQ met catering", "vlees en specialiteiten uit de streek, ideaal voor groepen", "ANFRAGE", "")],
    "Geen verkoop van alcohol ter plaatse, eigen drankjes zijn welkom."),
   ('Pension &amp; <em class="font-normal italic">accommodatie</em>', [
     ("Overnachting volwassenen", "", "erw", "pnacht"),
     ("Overnachting kinderen", "tot 12 jaar", "kind", "pnacht"),
     ("Beddengoed, handdoeken en eindschoonmaak", "", "INKL", "")], ""),
   ('Vakantiehuis <em class="font-normal italic">‘Lugnet’</em>', [
     ("Per week", "7 dagen", "lug_woche", ""),
     ("Midweek", "maandag tot vrijdag", "lug_mitte", ""),
     ("Eindschoonmaak", "verplicht", "lug_rein", ""),
     ("Beddengoed en handdoeken", "optioneel", "lug_waesche", "pp")], ""),
   ('Hele huizen <em class="font-normal italic">huren</em>', [
     ("Allhuset", "", "allhus", "tag"),
     ("Hele B&amp;B huren", "alle kamers", "bnb", "tag"),
     ("Beddengoed en schoonmaak", "", "INKL", "")],
    "Ideaal voor hengelclubs en grotere groepen. Eten, zie hierboven."),
   ('Reis &amp; <em class="font-normal italic">honden</em>', [
     ("Transfer Björkfors–luchthaven Linköping", "maximaal 4 personen", "transfer", "fahrt"),
     ("Honden zijn van harte welkom", "", "hund", "hnacht")],
    "De transfer past goed bij vluchten Amsterdam–Linköping."),
  ],
  sport_meta=("vaste prijzen vanaf 1.500 kr/dag", "vaste prijzen vanaf {boot_tag}/dag"),
  sport_li=("Transfer vanaf Linköping boekbaar — 1.000 kr per rit", "Transfer vanaf Linköping boekbaar — {transfer} per rit"),
  agb=("Alle prijzen zijn in Zweedse kronen (SEK)", "Alle prijzen zijn in euro (EUR)"),
 ),
}
ORDNER = {"sv": ROOT, "de": ROOT / "de", "en": ROOT / "en", "nl": ROOT / "nl"}


def fmt(text, lang):
    return text.format(**{k: eur(v, lang) for k, v in P.items()})


def zeile(t, label, sub, key, einheit, lang):
    wert = {"GRATIS": t["gratis"], "ANFRAGE": t["anfrage"], "INKL": t["ganz"]}.get(key)
    if wert is None:
        wert = eur(P[key], lang) + (f' <span class="font-normal text-sm text-forest-950/55">{t[einheit]}</span>' if einheit else "")
    sub_html = f' <span class="text-sm text-forest-950/55">({sub})</span>' if sub else ""
    return f"""            <div class="flex items-baseline justify-between gap-6 py-4">
              <dt class="text-forest-950/75">{label}{sub_html}</dt>
              <dd class="shrink-0 text-right font-medium text-forest-950">{wert}</dd>
            </div>"""


def bereich(t, lang, h1):
    karten = []
    for opt, name, key, punkte, fuss in t["pak"]:
        li = "\n".join(f'              <li class="flex items-start gap-3"><span class="mt-[0.55rem] h-1.5 w-1.5 shrink-0 rounded-full bg-accent"></span>{p}</li>' for p in punkte)
        karten.append(f"""          <div class="flex flex-col border border-forest-950/15 bg-white/60 p-8 sm:p-10" data-animate>
            <p class="font-body text-xs font-medium uppercase tracking-[0.3em] text-forest-950/50">{opt}</p>
            <h3 class="mt-3 font-display text-2xl font-light text-forest-950 sm:text-3xl">{name}</h3>
            <p class="mt-6 font-display text-5xl font-light text-forest-950"><span class="font-body text-base font-normal text-forest-950/55">{t["ab"]}</span> {eur(P[key], lang)}</p>
            <p class="mt-1 font-body text-sm text-forest-950/55">{t["pro_person"]}</p>
            <ul class="mt-8 space-y-3 border-t border-forest-950/10 pt-6 font-body text-forest-950/75">
{li}
            </ul>
            <p class="mt-auto pt-8 font-body text-sm leading-relaxed text-forest-950/55">{fmt(fuss, lang)}</p>
          </div>""")
    boxen = []
    for titel, zeilen, notiz in t["boxen"]:
        z = "\n".join(zeile(t, *r, lang) for r in zeilen)
        n = f"""
          <p class="mt-4 font-body text-sm leading-relaxed text-forest-950/55">
            {fmt(notiz, lang)}
          </p>""" if notiz else ""
        boxen.append(f"""        <div data-animate>
          <h2 class="font-display text-3xl font-light text-forest-950 sm:text-4xl">{titel}</h2>
          <dl class="mt-8 divide-y divide-forest-950/10 border-y border-forest-950/10 font-body">
{z}
          </dl>{n}
        </div>""")
    return f"""<!-- ============ INTRO ============ -->
    <!-- Preisliste 2027, erzeugt mit scripts/preisliste_2027.py (Änderungen dort machen) -->
    <section class="bg-cream pb-16 pt-24 sm:pb-20 sm:pt-32" aria-label="{t["jahr"]}">
      <div class="mx-auto max-w-7xl px-5 sm:px-8">
        <p class="animate-fade-in-up font-body text-xs font-medium uppercase tracking-[0.3em] text-forest-950/50 opacity-0 [animation-delay:0.05s] [animation-fill-mode:forwards]">
          {t["jahr"]}
        </p>
        {h1}
        <p class="mt-8 max-w-xl animate-fade-in-up font-body text-lg leading-relaxed text-forest-950/65 opacity-0 [animation-delay:0.3s] [animation-fill-mode:forwards]">
          {t["lead"]}
        </p>
        <p class="mt-4 max-w-xl animate-fade-in-up font-body text-base leading-relaxed text-forest-950/55 opacity-0 [animation-delay:0.4s] [animation-fill-mode:forwards]">
          {t["lead2"]}
        </p>
      </div>
    </section>

    <!-- ============ 7-TAGE-ARRANGEMENT ============ -->
    <section class="bg-cream pb-20 sm:pb-28" aria-label="{re.sub('<[^>]+>', '', t["pak_h"])}">
      <div class="mx-auto max-w-7xl px-5 sm:px-8">
        <div data-animate>
          <h2 class="font-display text-3xl font-light text-forest-950 sm:text-4xl">{t["pak_h"]}</h2>
          <p class="mt-4 max-w-2xl font-body leading-relaxed text-forest-950/65">{t["pak_p"]}</p>
        </div>
        <div class="mt-10 grid grid-cols-1 gap-6 md:grid-cols-2">
{chr(10).join(karten)}
        </div>
      </div>
    </section>

    <!-- ============ PREIS-SEKTIONEN ============ -->
    <section class="bg-cream pb-24 sm:pb-32" aria-label="{t["jahr"]}">
      <div class="mx-auto grid max-w-7xl grid-cols-1 gap-x-16 gap-y-20 px-5 sm:px-8 lg:grid-cols-2">

{chr(10).join(boxen)}

      </div>
    </section>

    """


def ersetze(pfad, alt, neu, muss=True):
    s = pfad.read_text()
    if alt not in s:
        if muss: raise SystemExit(f"nicht gefunden in {pfad}: {alt[:60]}")
        return
    pfad.write_text(s.replace(alt, neu))


for lang, t in T.items():
    d = ORDNER[lang]
    p = d / "preisliste.html"
    s = p.read_text()
    a, b = s.index("<!-- ============ INTRO ============ -->"), s.index("<!-- ============ CTA ============ -->")
    h1 = re.search(r"<h1 .*?</h1>", s[a:b], re.S).group(0)
    s = s[:a] + bereich(t, lang, h1) + s[b:]
    s = re.sub(r"(Preisliste|Prislista|Price list|Prijslijst) 2026", r"\g<1> 2027", s)
    p.write_text(s)
    for alt, neu in [t["sport_meta"], t["sport_li"]]:
        sp = d / "sportfischen.html"; sp.write_text(sp.read_text().replace(alt, fmt(neu, lang)))
    ersetze(d / "agb.html", *t["agb"], muss=False)
    print(lang, "ok")
