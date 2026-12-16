# -*- coding: utf-8 -*-
"""Unorova vyprava 3. az 19. 2. 2027: jen to, cim se lisi od prosincove.

Stavi se pres `VYPRAVA=unor python3 build.py`. Klice odsud prepisou stejne
pojmenovane klice z content.py, vsechno ostatni zustava spolecne.

Zdroj: brozury Vivencia-unor-2027-CZ.pdf a Vivencia-February-2027-EN.pdf.
Ceny v anglictine jsou v dolarech, protoze tak je ma anglicka brozura.
"""

# Program ve vesnici brozura nerozepisuje po dnech, proto tu nejsou data
# u jednotlivych cinnosti, jen prijezd a odjezd.
PROGRAM = ["u1", "u2", "u3", "u4", "u5", "u6"]

CS = {
    "ceka.reka.p": "Do vesnice vede jen jediná cesta, a to po řece. Přidáme se i k tradičnímu rybolovu.",
    "had.2": "Ssss. Do vesnice vede jen jediná cesta, a to po řece.",
    "ceka.samauma.h": "Samaúma",
    "ceka.samauma.p": "Navštívíme Samaúmu, jeden z nejvyšších stromů u vesnice. Podle Huni Kuin je domovem mnoha duchů, a proto si jí velmi váží.",
    "denik.1.t": "16/4/2025, středa",
    "denik.1.p": "Od 7 do 11 hodin ráno my 3 lidi, my jsme zasadili 80 sazenic açaí na novém políčku, v nížině, spolu s banánovníky.",
    "denik.2.t": "17/04/2025",
    "denik.2.p": "Od 7 do 1 hodiny odpoledne. Šel jsem na ryby na potok Bom Jardim. Jel jsem nahoru lodí, chytil jsem ryby.",
    "denik.pozn": "Přeloženo z portugalštiny, co nejvěrněji.",
    "lide.shane.role": "nejstarší syn Tamani",
    "lide.shane.p": "Hudebník. Od útlého věku studuje posvátné písně Huni Meka.",
    "lide.bixku.jmeno": "Bixku Yura",
    "lide.bixku.role": "třetí nejstarší syn Tamani",
    "lide.bixku.p": "Soustředí se hlavně na práci s kambem, kterou se naučil od svého otce Banu. Vyrábí z kostí tradiční tepi.",
    "lide.yube.role": "čtvrtý nejstarší syn Tamani",
    "lide.yube.p": "Pracuje s léčivými rostlinami, vede rituály, dělá tradiční umění a zpívá.",
    "had.autor": "Autor: Yaka Huni Kuin",
    "stoji.otazka": "Co vaše cesta podpoří?",
    "stoji.dum.h": "Nový domeček",
    "stoji.dum.p": "V dřevěném domečku s doškovou střechou budeme bydlet i my, každý ve své hamace. Vesnice má nově také dvě jednoduché dřevěné toalety.",
    "stoji.studna.alt": "Modrá nádrž na vodu na dřevěném stojanu mezi banánovníky, vedle solární panel",
    "denik.kukurice": "Nebo spolu vaří tradiční jídla pro své rodiny. Tady loupou kukuřici na Mabush, tradiční nápoj.",
    "denik.uvod": "Vesnice si dodnes uchovává své tradice i poklidný způsob života. Jak takový den vypadá očima strýčka Iasi? Nahlédněte do jeho deníku.",
    "denik.pleteni": "Ženy se mezitím věnují ručním pracím, třeba pletení ošatek.",
    "denik.nadpis": "Ze zápisníku strýčka Iasi",
    "denik.alt": "Stránka z deníku strýčka Iasi s kresbou kupixawy, palem açaí a ručně psanými záznamy",
    "prokoho.pro": "Pojeďte, pokud",
    "prokoho.pro.1": "Těšíte se na jednoduchý život: spaní v hamace, koupání v řece, skoro žádný signál ani elektřina.",
    "prokoho.pro.2": "Zvládnete teplo, vlhko a chůzi v terénu.",
    "prokoho.pro.3": "Chcete poznat kulturu Huni Kuin a přistupovat k ní s respektem.",
    "prokoho.pro.4": "Nemáte žádné zkušenosti, ale chuť to zkusit. To stačí.",
    "prokoho.neni": "Spíš nejeďte, pokud",
    "prokoho.neni.1": "Potřebujete hotelové pohodlí.",
    "prokoho.neni.2": "Chcete mít každý den přesný program.",
    "provas.poctive": "Upřímně: první dny bývají trochu výzva.",
    "ceka.rano.h": "Ráno nad pralesem",
    "ceka.rano.p": "S prvním sluncem se z korun stromů zvedá mlha.",
    "prilet.alt": "Pohled z dronu na kupixawu a chalupy v pralese",
    "ceka.letadlo.h": "Malé letadlo",
    "ceka.letadlo.p": "Takhle malým letadlem poletíme z Tarauacá do Jordãa.",
    "prakt.hygiena.dt": "Kde se budeme mýt?",
    "had.1": "Ssss. Huni Kuin znamená opravdoví lidé.",
    "had.3": "Ssss. Signál tu skoro není. Mně nechybí.",
    "had.4": "Ssss. Pojede vás nejvýš osm.",
    "nav.cesta": "Jak se tam dostaneme",
    "usek.denik": "Ze zápisníku",
    "hero.sub": "Sedmnáctidenní cesta do brazilské Amazonie. Deset dní z ní budeme žít ve vesnici Chico Curumim u rodiny z domorodého národa Huni Kuin.",
    "nav.kam": "Co zažijete",
    "usek.uvod": "Co zažijete",
    "ceka.nadpis": "Co spolu zažijeme",
    "ceka.uvod": "Huni Kuin jsou domorodý národ z pomezí Brazílie a Peru. Jejich jméno znamená opravdoví lidé. Dodnes si uchovali svůj jazyk i kulturu. Vesnice Chico Curumim leží hluboko v džungli na řece Jordão.",
    "ceka.tance.p": "Poznáme tradiční tance i posvátné písně Huni Meka.",
    "ceka.koralky.p": "Vzorům Huni Kuin se říká kené. Nosí je na těle i na náramcích.",
    "cesta.vesnice.spoj": "loď",
    "cesta.zpatky.jmeno": "Domů",
    "cesta.zpatky.pod": "17. až 19. 2.",
    "cesta.zpatky.h": "17. až 19. 2. · Cesta domů",
    "vesnice.nadpis": "Jak to vypadá ve vesnici",
    "vesnice.vyzva.siroke": "Vyberte si číslo v obrázku nebo v seznamu.",
    "vesnice.vyzva.uzke": "Vyberte si číslo a podívejte se, co tam je.",
    "scena.kupixawa.chip": "Kupixawa, společný dům",
    "stoji.nadpis": "Co vaše cesta podpoří",
    "usek.stoji": "Co cesta podpoří",
    "hloubka.meka.cena": "+ 28 000 Kč",
    "kroky.4.h": "Zaplatíte zálohu 20 000 Kč",
    "prih.tel": "Telefon, ať máme kam zavolat (nepovinné)",
    "prakt.spani.dt": "Kde budeme spát?",
    "prakt.jidlo.dt": "Co budeme jíst?",
    "prakt.namaha.dt": "Jak je to fyzicky náročné?",
    "prakt.vizum.dt": "Potřebuju vízum a pojištění?",
    "prakt.ockovani.dt": "Potřebuju očkování?",
    "prakt.skupina.dt": "Kolik nás pojede?",
    "prakt.skupina.dd": "Nejvýš osm lidí. Skupinu držíme malou záměrně, z respektu ke komunitě.",
    "ceka.let.h": "Let nad pralesem",
    "ceka.let.p": "Pod křídlem je jen prales a řeka.",
    "ceka.koralky.h": "Šperky z korálků",
    "ceka.jidlo.h": "Společné jídlo",
    "ceka.jidlo.p": "Maniok, zelené banány a ryby.",
    "ceka.ohen.h": "Večery ve vesnici",
    "ceka.zpet": "Předchozí fotky",
    "ceka.dal": "Další fotky",
    "cena.platby": "Platby a storno",
    "hloubka.hapaya.pozn": "Cena cesty se zasvěcením: 78 000 Kč.",
    "provas.nadpis": "Pro koho cesta je",
    "usek.provas": "Pro koho cesta je",
    "bezpeci.p2": "Účast je dobrovolná. Cesta má hlubokou hodnotu i pro toho, "
                  "kdo se jich účastnit nechce.",
    "bezpeci.p3": "S každým účastníkem si před cestou zavoláme. Probereme vaše "
                  "otázky, zdravotní stav i léky, které berete, aby byla cesta bezpečná pro vás i pro skupinu.",
    "pruvodci.karolina.p": "Žila čtyři roky v Brazílii, sedm let dělá průvodkyni po světě "
                           "a mluví plynně portugalsky. Do Chico Curumim jezdí čtvrtým rokem. "
                           "Pomůže vám cítit se ve vesnici bezpečně.",
    "pruvodci.tereza.p": "Věnuje se holistickému přístupu ke zdraví a rovnováze mezi "
                         "moderním světem a tradičními kulturami. Pomůže vám prožitky "
                         "z džungle začlenit do každodenního života.",
    "vyzva.lide": "Před cestou si s každým zavoláme, ať se trochu poznáme.",
    "brozura.vyzva": "Všechno si můžete nejdřív přečíst v brožuře.",
    "ceka.ohen.p": "Zpívá se a hraje. Ceremonií se účastnit nemusíte.",
    "cesta.kam": "Kam jedeme",
    "mapa.zeme": "Brazílie",
    "mapa.misto": "Chico Curumim",
    "mapa.stat": "stát Acre, u hranic s Peru",
    "trasa.zpet": "Zpět",
    "trasa.dal": "Další zastávka",
    "cta.hovor": "Domluvit si hovor",
    "cta.brozura": "Chci brožuru",
    "sticky.cta": "Domluvit si hovor",
    "sticky.label": "3. až 19. 2. 2027 · 75 000 Kč",
    "nav.lide": "S kým jedete",
    "fakt.do": "Přihlášky",
    "fakt.do.v": "do 3. 1. 2027",
    "ceka.reka.h": "Řeka a rybolov",
    "ceka.lazen.h": "Bylinné lázně",
    "ceka.lazen.p": "Bylinky si nasbíráme v pralese sami. Čeká nás i očista hlínou Mapu.",
    "ceka.kene.h": "Malování kené",
    "ceka.kene.p": "Posvátné vzory Huni Kuin dostaneme na tělo i my.",
    "ceka.tance.h": "Písně a tance",
    "lide.spolecny": "S kým jedete",
    "rodina.nadpis": "Rodina, která vás ve vesnici přivítá",
    "stoji.uvod": "Část ceny každé cesty zůstává ve vesnici. I díky ní tu dnes "
                  "stojí studna, domeček a dvě toalety.",
    "cena.celkem": "S letenkou počítejte celkem 96 000 až 100 000 Kč.",
    "form.nadpis": "Nechte nám kontakt a zavoláme si",
    "prih.volame": "Ozve se vám Karolína nebo Tereza.",
    "prih.vic": "Přidat vzkaz (nepovinné)",
    "prih.odeslat": "Domluvit si hovor",
    "prih.klid": "Odesláním se k ničemu nezavazujete. Platí se až po hovoru.",
    "brozura.nadpis": "Pošleme vám brožuru",
    "brozura.text": "Program, cena a praktické informace v jednom PDF.",
    "brozura.odeslat": "Poslat na e-mail",
    "brozura.souhlas": "Budeme vám psát jen o projektu a cestách. Odesláním souhlasíte se "
                       "<a href=\"https://www.curadafloresta.org/zasady-ochrany-osobnich-udaju/\" "
                       "target=\"_blank\" rel=\"noopener\">zpracováním osobních údajů</a>.",
    "brozura.hotovo": "Brožura je na cestě na {X}. Když ji neuvidíte, podívejte se "
                      "do Promoakcí nebo do spamu.",
    "brozura.pdf": "E-mail se nepodařilo odeslat, ale brožuru máte tady: {X}",
    "brozura.otevrit": "otevřít PDF",
    "brozura.chyba.mail": "Zkontrolujte prosím e-mailovou adresu.",
    "brozura.chyba": "Něco se nepovedlo. Zkuste to znovu nebo napište na "
                     "hello@curadafloresta.org.",
    "meta.jmeno": "Únor v Amazonii",
    "meta.title": "Únor v Amazonii · vesnice Chico Curumim, 3. až 19. 2. 2027",
    "meta.desc": "Deset dní u kmene Huni Kuin na řece Jordão v brazilském Acre. "
                 "Společný život ve vesnici Chico Curumim, řeka, byliny a písně. "
                 "Nejvýš osm lidí.",
    "fakt.kdy.v": "3. až 19. 2. 2027",
    "pristav.nadpis": "Vydejte se s námi do hlubin džungle",
    "hero.h1.a": "Vydejte se s námi",
    "hero.h1.b": "do hlubin",
    "hero.h1.c": "džungle",
    "hero.cta3": "Zahrát si hru z džungle",
    "hero.pauza": "Zastavit video",
    "foot.znovu": "Připlout lodí",
    "fakt.mist": "Kolik nás bude",
    "fakt.mist.v": "nejvýš 8 lidí",
    "nav.cena": "Cena",
    "cenaprih.nadpis": "Cena",
    "stoji.studna.h": "Studna",
    "stoji.studna.p": "Dřív se tu pila voda z řeky. Dnes má vesnice studnu "
                      "s pitnou vodou. Chodí se k ní čtvrt hodiny pěšky "
                      "a doufáme, že se vodu brzy podaří přivést blíž.",
    "stoji.dum.alt": "Dřevěný patrový domeček s doškovou střechou",
    "platby.1.t": "Záloha 20 000 Kč",
    "platby.1.d": "do 7 dnů od rezervace",
    "platby.2.t": "Doplatek 55 000 Kč",
    "platby.2.d": "do 6. 1. 2027",
    "platby.3.t": "Letenka 21 000 až 25 000 Kč",
    "platby.3.d": "obvyklá cena z Prahy do São Paula a zpět, kupujete si ji sami",
    "platby.4.t": "Storno do 4. 1. 2027",
    "platby.4.d": "Vracíme vše kromě již vynaložených nákladů. Později platby "
                  "nevracíme, místo ale můžete převést na náhradníka.",
    "cena.nezahrnuje.nadpis": "V ceně není",
    "neni.1": "letenka z Česka do São Paula a zpět",
    "neni.2": "cestovní pojištění",
    "neni.3": "individuální studium Huni Meka a léčení s léčiteli",
    "neni.4": "benzín na případné návštěvy dalších vesnic, na ten se složíme",
    "prih.hotovo.h": "Odesláno, díky!",
    "kroky.2.p": "Poznáme se, odpovíme na vaše otázky a projdeme praktické "
                 "i zdravotní věci.",
    "kroky.4.p": "Číslo účtu vám pošleme po hovoru. Po zaplacení dostanete "
                 "podrobný seznam na sbalení a pomůžeme vám i s letenkou.",
    "intro.p1": "Čeká nás deset dní ve vesnici Chico Curumim. Zapojíme se do "
                "každodenního života Huni Kuin a <strong>budeme plynout podle "
                "harmonogramu přírody</strong>.",
    "cesta.praha.pod": "3. 2. · odlet",
    "cesta.praha.h": "3. 2. · Praha · odlet",
    "cesta.praha.p": "Letenku z Česka do São Paula a zpět si kupujete sami. "
                     "Pomůžeme vám najít vhodné spojení. <strong>Čím dřív "
                     "ji koupíte, tím lépe.</strong>",
    "cesta.saopaulo.p": "Barevné São Paulo. Odsud dál jsou všechny vnitrostátní "
                        "přelety po Brazílii v ceně.",
    "cesta.riobranco.pod": "4. 2.",
    "cesta.riobranco.h": "4. 2. · Rio Branco",
    "cesta.riobranco.p": "Přelet do hlavního města brazilského státu Acre na "
                         "hranicích s Peru. Přespíme v hotelu, pokoje po dvou.",
    "cesta.taruaca.pod": "5. 2.",
    "cesta.taruaca.h": "5. 2. · Tarauacá",
    "cesta.jordao.pod": "6. 2.",
    "cesta.jordao.h": "6. 2. · Jordão",
    "cesta.jordao.p": "Přesun malým letadlem do městečka Jordão, které se skrývá "
                      "hluboko v Amazonii. Zasloužený odpočinek po cestě a jedna noc. "
                      "<strong>Poslední možnost dokoupit vybavení nebo "
                      "potraviny</strong>, například gumáky nebo pokrývku hlavy. "
                      "Ráno pokračujeme lodí.",
    "cesta.vesnice.pod": "7. až 16. 2.",
    "cesta.vesnice.h": "7. až 16. 2. · Chico Curumim",
    "cesta.vesnice.p": "Deset dní ve vesnici. Ponoření do rituálů a ceremonií, "
                       "poznávání každodenního života a jeho přirozeného rytmu. "
                       "Nahlédneme do tradičního lovu ryb, sběru léčivých bylin "
                       "i tanců.",
    "cesta.zpatky.p": "<strong>17. 2.</strong> ráno lodí do Jordão, kde přespíme "
                      "jednu noc a pomalu se začneme adaptovat na „vnější svět“. "
                      "<strong>18. 2.</strong> do Tarauacá a dál do Rio Branco. "
                      "<strong>19. 2.</strong> ráno přelet do São Paula a večer "
                      "odlet domů. Kdo chce, může v Brazílii zůstat déle.",
    "scena.lazen.p": "Čeká nás několik hýčkajících očist pomocí bylinných lázní "
                     "a hlíny Mapu. <strong>Bylinky si nasbíráme v pralese "
                     "sami.</strong>",
    "program.u1": "Ráno lodí do vesnice Chico Curumim",
    "program.u1.t": "7. 2.",
    "program.u2": "Tradiční ceremonie ve vesnici",
    "program.u2.t": "7. až 16. 2.",
    "program.u3": "Tradiční lov ryb, sběr léčivých bylin a tance, například tanec "
                  "k přivolání duchů zeleniny",
    "program.u3.t": "během pobytu",
    "program.u4": "Práce s rostlinnými medicínami a jejich příprava",
    "program.u4.t": "během pobytu",
    "program.u5": "Destilace esenciálních olejů a výroba tradičních ošatek",
    "program.u5.t": "během pobytu",
    "program.u6": "Ráno lodí zpátky do Jordão",
    "program.u6.t": "17. 2.",
    "cena.hlavni.popis": "Základní cena, bez letenky z Česka a zpět",
    "cena.letenka.popis": "Letenka z Prahy do São Paula a zpět, kupujete si ji sami",
    "cena.letenka": "21 až 25 000 Kč",
    "cena.vcene.1": "všechny vnitrostátní přelety po Brazílii",
    "cena.nezahrnuje.1": "letenku z Česka do São Paula a zpět",
    "cena.platba.1": "Záloha 20 000 Kč do 7 dnů od rezervace. Tím máte místo jisté.",
    "cena.platba.2": "Doplatek 55 000 Kč do 6. 1. 2027.",
    "cena.storno.p": "Do 4. 1. 2027 vracíme vše kromě již vynaložených nákladů. "
                     "Později už platby nevracíme, místo lze však převést na "
                     "náhradníka.",
    "kroky.1.p": "Vyplňte formulář nebo napište na hello@curadafloresta.org. "
                 "<strong>Přihlásit se dá do neděle 3. 1. 2027.</strong>",
    "kroky.3.h": "Letenka do São Paula",
    "kroky.3.p": "Pomůžeme vám najít vhodnou letenku do São Paula, takže s tím "
                 "nebudete mít žádné starosti.",
    "faq.6.a": "Na vnitrostátní přelety po Brazílii, dopravu lodí, hotely po cestě, "
               "ceremonie a stravu ve vesnici a organizační náklady. Část jde jako "
               "příspěvek komunitě Huni Kuin na komunitní projekty, které podporují "
               "soběstačnost vesnice a udržování tradic.",
    "faq.7.a": "Z Prahy vyrážíme 3. 2. a ve vesnici jsme 7. 2. Letí se do São Paula "
               "a další den do Rio Branco. Pak autem do Tarauacá, malým letadlem "
               "do Jordão, kde přespíme, a nakonec lodí po řece Jordão do vesnice.",
    "pas1.alt": "Kánoe na řece Jordão pod korunami stromů",
    "pas1.pop": "Řeka Jordão, jediná cesta do vesnice",
    "pas2.alt": "Kupixawa, velký kruhový dům ve vesnici Chico Curumim",
    "pas2.pop": "Kupixawa uprostřed vesnice",
    "pas3.alt": "Dvě dívky z vesnice zpívají s kytarou a ukulele",
    "pas3.pop": "Zpěv a hudba ve vesnici",
    "prih.predmet": "Přihláška: Amazonie 3. až 19. 2. 2027",
    "prih.predmet.kratky": "Přihláška Amazonie únor 2027: ",
    # Lecitel: v unoru vede ceremonie a zasveceni Paje Sia (podle brozury).
}

EN = {
    "ceka.reka.p": "There is only one way to the village, and that is by river. We will also join the traditional fishing.",
    "had.2": "Ssss. There is only one way to the village, and that is by river.",
    "ceka.samauma.h": "Samaúma",
    "ceka.samauma.p": "We will visit the Samaúma, one of the tallest trees near the village. For the Huni Kuin it is home to many spirits and deeply revered.",
    "denik.1.t": "16/4/2025, Wednesday",
    "denik.1.p": "From 7 to 11 in the morning we 3 people, we planted 80 açaí seedlings on the new plot, in the low land, together with the banana trees.",
    "denik.2.t": "17/04/2025",
    "denik.2.p": "From 7 to 1 in the afternoon. I went fishing on the Bom Jardim stream. I went up by boat, I caught fish.",
    "denik.pozn": "Translated from Portuguese, as faithfully as we could.",
    "lide.shane.role": "Tamani's eldest son",
    "lide.shane.p": "A musician. He has studied the sacred Huni Meka songs from an early age.",
    "lide.bixku.jmeno": "Bixku Yura",
    "lide.bixku.role": "Tamani's third eldest son",
    "lide.bixku.p": "He focuses mainly on working with kambo, which he learned from his father Banu. He carves traditional tepi from bone.",
    "lide.yube.role": "Tamani's fourth eldest son",
    "lide.yube.p": "He works with medicinal plants, leads rituals, makes traditional art and sings.",
    "had.autor": "Artist: Yaka Huni Kuin",
    "stoji.otazka": "What does your journey support?",
    "stoji.dum.h": "The new house",
    "stoji.dum.p": "We will stay in this wooden house with a thatched roof too, each of us in our own hammock. The village now also has two simple wooden toilets.",
    "stoji.studna.alt": "A blue water tank on a wooden stand among banana plants, with a solar panel beside it",
    "denik.kukurice": "Or they cook traditional dishes together for their families. Here they are shelling corn for Mabush, a traditional drink.",
    "denik.uvod": "The village still keeps its traditions and its quiet way of life. What does a day like that look like through Uncle Iasi's eyes? Take a look at his diary.",
    "denik.pleteni": "Meanwhile the women do handcrafts, such as weaving baskets.",
    "denik.nadpis": "From Uncle Iasi's diary",
    "denik.alt": "A page from Uncle Iasi's diary with a drawing of the kupixawa, açaí palms and handwritten entries",
    "prokoho.pro": "Come along if you",
    "prokoho.pro.1": "Look forward to a simple life: sleeping in a hammock, bathing in the river, hardly any signal or electricity.",
    "prokoho.pro.2": "Can handle heat, humidity and walking on rough ground.",
    "prokoho.pro.3": "Want to get to know the Huni Kuin culture and approach it with respect.",
    "prokoho.pro.4": "Have no experience, just the will to try. That's enough.",
    "prokoho.neni": "Better not come if you",
    "prokoho.neni.1": "Need hotel comfort.",
    "prokoho.neni.2": "Want an exact programme every day.",
    "provas.poctive": "To be honest: the first days are usually a bit of a challenge.",
    "ceka.rano.h": "Morning over the forest",
    "ceka.rano.p": "Mist lifts from the treetops with the first sun.",
    "prilet.alt": "Drone view of the kupixawa and houses in the forest",
    "ceka.letadlo.h": "The small plane",
    "ceka.letadlo.p": "A plane this small takes us from Tarauacá to Jordão.",
    "prakt.hygiena.dt": "Where will we wash?",
    "had.1": "Ssss. Huni Kuin means the true people.",
    "had.3": "Ssss. There's hardly any signal. I don't miss it.",
    "had.4": "Ssss. Eight of you at most.",
    "nav.cesta": "How we get there",
    "usek.denik": "The notebook",
    "hero.sub": "A seventeen-day journey to the Brazilian Amazon. For ten of those days we live in the village of Chico Curumim with a family of the indigenous Huni Kuin people.",
    "nav.kam": "The experience",
    "usek.uvod": "The experience",
    "ceka.nadpis": "What we'll experience",
    "ceka.uvod": "The Huni Kuin are an indigenous people from the borderlands of Brazil and Peru. Their name means the true people, and they have kept their language and culture to this day. The village of Chico Curumim lies deep in the forest on the Jordão river.",
    "ceka.tance.p": "We get to know traditional dances and the sacred Huni Meka songs.",
    "ceka.koralky.p": "Huni Kuin patterns are called kené. People wear them on their skin and on bracelets.",
    "cesta.vesnice.spoj": "boat",
    "cesta.zpatky.jmeno": "Home",
    "cesta.zpatky.pod": "17 to 19 Feb",
    "cesta.zpatky.h": "17 to 19 Feb · The way home",
    "vesnice.nadpis": "What the village looks like",
    "vesnice.vyzva.siroke": "Pick a number in the picture or in the list.",
    "vesnice.vyzva.uzke": "Pick a number to see what is there.",
    "scena.kupixawa.chip": "Kupixawa, the shared house",
    "stoji.nadpis": "What your journey supports",
    "usek.stoji": "What the journey supports",
    "hloubka.meka.cena": "+ $1,250",
    "kroky.4.h": "You pay the $900 deposit",
    "prih.tel": "Phone, so we can call you (optional)",
    "prakt.spani.dt": "Where will we sleep?",
    "prakt.jidlo.dt": "What will we eat?",
    "prakt.namaha.dt": "How physically demanding is it?",
    "prakt.vizum.dt": "Do I need a visa and insurance?",
    "prakt.ockovani.dt": "Do I need vaccinations?",
    "prakt.skupina.dt": "How many of us will go?",
    "prakt.skupina.dd": "Eight people at most. We keep the group small on purpose, out of respect for the community.",
    "ceka.let.h": "Flight over the forest",
    "ceka.let.p": "Nothing but forest and river under the wing.",
    "ceka.koralky.h": "Beadwork",
    "ceka.jidlo.h": "Meals together",
    "ceka.jidlo.p": "Manioc, green bananas and fish.",
    "ceka.ohen.h": "Evenings in the village",
    "ceka.zpet": "Previous photos",
    "ceka.dal": "Next photos",
    "cena.platby": "Payments and cancellation",
    "hloubka.hapaya.pozn": "Price of the journey with the initiation: $3,500.",
    "provas.nadpis": "Who the journey is for",
    "usek.provas": "Who the journey is for",
    "bezpeci.p2": "Taking part is voluntary. The journey has profound value even for "
                  "those who would rather not.",
    "bezpeci.p3": "We call every participant before the trip. We go over your questions, "
                  "your health and any medication you take, so the journey is safe for you and for the group.",
    "pruvodci.karolina.p": "She lived in Brazil for four years, has guided around the world "
                           "for seven and speaks fluent Portuguese. She has been coming to "
                           "Chico Curumim for four years. She will help you feel safe in the village.",
    "pruvodci.tereza.p": "She works with a holistic approach to health and the balance between "
                         "the modern world and traditional cultures. She will help you bring "
                         "the jungle back into everyday life.",
    "vyzva.lide": "We call everyone before the journey, so we get to know each other a little.",
    "brozura.vyzva": "You can read everything in the brochure first.",
    "ceka.ohen.p": "There is singing and music. You don't have to take part in the ceremonies.",
    "cesta.kam": "Where we go",
    "mapa.zeme": "Brazil",
    "mapa.misto": "Chico Curumim",
    "mapa.stat": "state of Acre, near the border with Peru",
    "trasa.zpet": "Back",
    "trasa.dal": "Next stop",
    "cta.hovor": "Arrange a call",
    "cta.brozura": "Get the brochure",
    "sticky.cta": "Arrange a call",
    "sticky.label": "3 to 19 Feb 2027 · $3,350",
    "nav.lide": "Who you travel with",
    "fakt.do": "Sign-ups",
    "fakt.do.v": "until 3 Jan 2027",
    "ceka.reka.h": "River and fishing",
    "ceka.lazen.h": "Herbal baths",
    "ceka.lazen.p": "We gather the herbs in the forest ourselves. There is a Mapu clay "
                    "cleansing too.",
    "ceka.kene.h": "Kené painting",
    "ceka.kene.p": "We too receive the sacred Huni Kuin patterns on our skin.",
    "ceka.tance.h": "Songs and dances",
    "lide.spolecny": "Who you travel with",
    "rodina.nadpis": "The family who will welcome you in the village",
    "stoji.uvod": "Part of the price of every journey stays in the village. It has helped "
                  "to build a well, a house and two toilets.",
    "cena.celkem": "With the flight, count on $4,300 to 4,500 in total.",
    "form.nadpis": "Leave us your contact and we will call",
    "prih.volame": "Karolína or Tereza will get back to you.",
    "prih.vic": "Add a message (optional)",
    "prih.odeslat": "Arrange a call",
    "prih.klid": "Sending this commits you to nothing. You only pay after the call.",
    "brozura.nadpis": "We will send you the brochure",
    "brozura.text": "Programme, price and practical information in one PDF.",
    "brozura.odeslat": "Send to my e-mail",
    "brozura.souhlas": "We will only write to you about the project and the journeys. By sending "
                       "you agree to the "
                       "<a href=\"https://www.curadafloresta.org/zasady-ochrany-osobnich-udaju/\" "
                       "target=\"_blank\" rel=\"noopener\">processing of your personal data</a>.",
    "brozura.hotovo": "The brochure is on its way to {X}. If you can't see it, check "
                      "Promotions or spam.",
    "brozura.pdf": "We could not send the e-mail, but here is your brochure: {X}",
    "brozura.otevrit": "open the PDF",
    "brozura.chyba.mail": "Please check your e-mail address.",
    "brozura.chyba": "Something went wrong. Please try again or write to "
                     "hello@curadafloresta.org.",
    "meta.jmeno": "February in the Amazon",
    "meta.title": "February in the Amazon · Chico Curumim village, 3 to 19 Feb 2027",
    "meta.desc": "Ten days with the Huni Kuin on the Jordão river in Acre, Brazil. "
                 "Everyday life in the village of Chico Curumim, the river, herbs "
                 "and songs. Eight people at most.",
    "fakt.kdy.v": "3 to 19 Feb 2027",
    "fakt.cena.v": "$3,350 without the flight",
    "pristav.nadpis": "Come with us into the depths of the jungle",
    "hero.h1.a": "Come with us",
    "hero.h1.b": "into the depths",
    "hero.h1.c": "of the jungle",
    "hero.cta3": "Play a jungle game",
    "hero.pauza": "Pause the video",
    "foot.znovu": "Arrive by boat",
    "fakt.mist": "Group size",
    "fakt.mist.v": "8 people at most",
    "nav.cena": "Price",
    "cenaprih.nadpis": "Price",
    "stoji.studna.h": "A well",
    "stoji.studna.p": "People here used to drink from the river. Today the village "
                      "has a well with drinking water. It is a fifteen-minute walk "
                      "away and we hope to bring the water closer soon.",
    "stoji.dum.alt": "Two-storey wooden house with a thatched roof",
    "platby.1.t": "Deposit $900",
    "platby.1.d": "within 7 days of booking",
    "platby.2.t": "Balance $2,450",
    "platby.2.d": "by 6 January 2027",
    "platby.3.t": "Flight $950 to 1,150",
    "platby.3.d": "usual return price to São Paulo, you book it yourself",
    "platby.4.t": "Cancellation until 4 January 2027",
    "platby.4.d": "We refund everything except costs already incurred. After that "
                  "payments are non-refundable, but you can transfer your place "
                  "to someone else.",
    "cena.nezahrnuje.nadpis": "Not included",
    "neni.1": "your flight to São Paulo and back",
    "neni.2": "travel insurance",
    "neni.3": "individual Huni Meka study and healing with the village healers",
    "neni.4": "petrol for any visits to other villages, we share the cost",
    "prih.hotovo.h": "Sent, thank you!",
    "kroky.2.p": "We get to know each other, answer your questions and go through "
                 "practical and health matters.",
    "kroky.4.p": "We send the bank details after the call. Once the deposit is paid "
                 "you get a detailed packing list, and we help you with your flight.",
    "intro.p1": "Ten days await us in the village of Chico Curumim. We take part in "
                "the daily life of the Huni Kuin and <strong>flow according to "
                "nature's rhythm</strong>.",
    "cesta.praha.pod": "3 Feb · departure",
    "cesta.praha.h": "3 Feb · Your country · departure",
    "cesta.praha.p": "You book your own flight to São Paulo and back. We'll help "
                     "you find a good connection. <strong>The earlier you book, "
                     "the better.</strong>",
    "cesta.saopaulo.p": "Colourful São Paulo. From here on, all domestic flights "
                        "within Brazil are included in the price.",
    "cesta.riobranco.pod": "4 Feb",
    "cesta.riobranco.h": "4 Feb · Rio Branco",
    "cesta.riobranco.p": "Flight to the capital of the Brazilian state of Acre, on "
                         "the border with Peru. We spend the night in a hotel, "
                         "rooms for two.",
    "cesta.taruaca.pod": "5 Feb",
    "cesta.taruaca.h": "5 Feb · Tarauacá",
    "cesta.jordao.pod": "6 Feb",
    "cesta.jordao.h": "6 Feb · Jordão",
    "cesta.jordao.p": "Transfer by small plane to the little town of Jordão, hidden "
                      "deep in the Amazon. A well-earned rest and one night here. "
                      "<strong>Last chance to stock up on gear or food</strong>, "
                      "such as rubber boots or a hat. In the morning we continue "
                      "by boat.",
    "cesta.vesnice.pod": "7 to 16 Feb",
    "cesta.vesnice.h": "7 to 16 Feb · Chico Curumim",
    "cesta.vesnice.p": "Ten days in the village. Immersion in rituals and "
                       "ceremonies, getting to know everyday life and its natural "
                       "rhythm. We will get a glimpse into traditional fishing, "
                       "the gathering of medicinal herbs, and dances.",
    "cesta.zpatky.p": "<strong>17 Feb</strong> by boat to Jordão in the morning, "
                      "where we spend one night and slowly begin adapting to the "
                      "“outside world”. <strong>18 Feb</strong> to Tarauacá and on "
                      "to Rio Branco. <strong>19 Feb</strong> morning flight to "
                      "São Paulo and evening flight home. You are welcome to stay "
                      "in Brazil longer on your own.",
    "scena.lazen.p": "Several nurturing cleansings using herbal baths and Mapu clay "
                     "await us. <strong>We gather the herbs ourselves in the "
                     "forest.</strong>",
    "program.u1": "By boat to the village of Chico Curumim in the morning",
    "program.u1.t": "7 Feb",
    "program.u2": "Traditional ceremonies in the village",
    "program.u2.t": "7 to 16 Feb",
    "program.u3": "Traditional fishing, gathering medicinal herbs and dances, such "
                  "as the dance that calls the spirits of the vegetables",
    "program.u3.t": "during the stay",
    "program.u4": "Working with plant medicines and preparing them",
    "program.u4.t": "during the stay",
    "program.u5": "Distilling essential oils and weaving traditional baskets",
    "program.u5.t": "during the stay",
    "program.u6": "By boat back to Jordão in the morning",
    "program.u6.t": "17 Feb",
    "hloubka.hapaya.cena": "+ $150",
    "cena.hlavni.popis": "Basic price, without your flight to Brazil and back",
    "cena.hlavni": "$3,350",
    "cena.hapaya": "$3,500",
    "cena.letenka.popis": "Return flight to São Paulo, you book it yourself",
    "cena.letenka": "$950 to 1,150",
    "cena.vcene.1": "all domestic flights within Brazil",
    "cena.nezahrnuje.1": "your flight to São Paulo and back",
    "cena.platba.1": "A deposit of $900 within 7 days of booking. That secures "
                     "your place.",
    "cena.platba.2": "The balance of $2,450 by 6 January 2027.",
    "cena.storno.p": "Until 4 January 2027 we refund everything except costs "
                     "already incurred. After that payments are non-refundable, "
                     "but your place can be transferred to someone else.",
    "kroky.1.p": "Fill in the form or write to hello@curadafloresta.org. "
                 "<strong>Sign-ups close on Sunday 3 January 2027.</strong>",
    "kroky.3.h": "Your flight to São Paulo",
    "kroky.3.p": "We will help you find a suitable flight to São Paulo, so it is "
                 "nothing you need to worry about.",
    "faq.6.a": "To the domestic flights within Brazil, boat transport, hotels along "
               "the way, ceremonies and food in the village and organisational "
               "costs. A part goes as a contribution to the Huni Kuin community "
               "for community projects supporting the village's self-sufficiency "
               "and the preservation of traditions.",
    "faq.7.a": "We set off on 3 Feb and reach the village on 7 Feb. You fly to São "
               "Paulo and the next day to Rio Branco. Then by car to Tarauacá, by "
               "small plane to Jordão, where we spend a night, and finally by boat "
               "up the Jordão river to the village.",
    "pas1.alt": "A canoe on the Jordão river under the trees",
    "pas1.pop": "The Jordão river, the only way to the village",
    "pas2.alt": "Kupixawa, the large round house in the village of Chico Curumim",
    "pas2.pop": "The kupixawa at the heart of the village",
    "pas3.alt": "Two girls from the village singing with a guitar and a ukulele",
    "pas3.pop": "Song and music in the village",
    "prih.predmet": "Sign-up: Amazon, 3 to 19 February 2027",
    "prih.predmet.kratky": "Sign-up Amazon Feb 2027: ",
    # Healer: in February Paje Sia leads the ceremonies and the initiation.
}
