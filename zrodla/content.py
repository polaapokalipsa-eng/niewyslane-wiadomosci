# -*- coding: utf-8 -*-
# Paczka 14 dni dla @niewyslanewiadomosci. *tekst* = kursywa.

TAGS = "#niewysłanewiadomości #wiadomości #tęsknota #emocje #uczucia #cytaty #myśli #dorosłość #miłość #rozstanie"

CTA_SEND = "Wyślij to komuś, kto zrozumie. ✉️"

DAYS = [
 dict(day=1, kind="post", title="Otwarcie serii",
  slides=["Najgorsze nie jest to,\nże się skończyło.\n\nNajgorsze, że *nikt nie zapyta,*\njak sobie z tym radzisz."],
  caption="Są rozstania, po których nikt nie dzwoni z pytaniem „jak się trzymasz?”.\n\nZapisz, jeśli to znasz. Wyślij komuś, kto zrozumie. ✉️\n\nA Ty? Napisz w komentarzu jedno zdanie, którego nigdy nie wysłałeś/aś.",
  story="Ankieta: „Masz w telefonie wiadomość, której nigdy nie wysłałeś/aś?” TAK / MAM ICH WIĘCEJ"),
 dict(day=2, kind="carousel", title="5 zdań ze szkiców",
  slides=["5 zdań,\nktóre zostały\nw *szkicach*",
          "Nie gniewam się już.\n\nTylko nie umiem udawać,\n*że nic nie było.*",
          "Dziękuję za to, co dobre.\n\nTo, co złe,\n*zostawiam tutaj.*",
          "Nie wracaj.\n\nAle jeśli kiedyś zapytasz,\n*odpowiem szczerze.*",
          "Myślę o Tobie rzadziej.\n\nAle *dłużej.*",
          "Znasz to uczucie?\n\n" + CTA_SEND + "\n\n*Zapisz na później.*"],
  caption="Pięć zdań, które większość z nas pisze w głowie, a nie wysyła.\n\nKtóre z nich jest Twoje? Napisz numer w komentarzu.\n\n" + CTA_SEND,
  story="Naklejka-pytanie: „Napisz swoją niewysłaną wiadomość. Wybiorę kilka do publikacji (anonimowo).”"),
 dict(day=3, kind="reel", title="Reel: „Wiem, jak pijesz kawę”",
  slides=["Wiem, jak pijesz kawę.\nNie wiem, czy jesteś szczęśliwy."],
  reel=dict(length="9 s",
            hook="Pierwsze 2 s: samo zdanie „Wiem, jak pijesz kawę.” na czarnym tle, kursor pisze znak po znaku.",
            onscreen=["Wiem, jak pijesz kawę.", "(pauza 1 s)", "Nie wiem, czy jesteś szczęśliwy.", "NIEWYSŁANE WIADOMOŚCI — wyślij komuś, kto zrozumie"],
            voice="Spokojny, cichy głos, bez pośpiechu. Czytane dokładnie to, co na ekranie.",
            music="Pianino, wolne tempo, bardzo cicho, z pogłosem. Wstaw swój własny kawałek albo bibliotekę Instagrama (oznaczona jako dostępna dla kont firmowych/twórców)."),
  caption="Takie rzeczy zostają dłużej niż większe sprawy.\n\nZnasz kogoś, o kim wiesz wszystko, a nie wiesz nic? Wyślij mu ten Reel (bez podpisu). ✉️",
  story="Udostępnij Reel do Stories z naklejką „Dodaj do”."),
 dict(day=4, kind="post", title="Rozstanie po cichu",
  slides=["Są ludzie, którzy odeszli głośno.\n\nI tacy, którzy po prostu\n*przestali odpisywać.*\n\nTo drugie boli ciszej.\nI dłużej."],
  caption="Cisza jest najtrudniejszą odpowiedzią, bo nie daje niczego do przepracowania.\n\nJeśli to Ty zostałeś/aś w tej ciszy, nie jesteś sam/a.",
  story="Cytat z posta + pytanie: „Wolisz kłótnię czy ciszę?”"),
 dict(day=5, kind="post", title="Zaproszenie do udziału",
  slides=["Wyślij mi swoją\n*niewysłaną wiadomość.*\n\nOpublikuję ją anonimowo.\n\nLink w *Stories* ↑"],
  caption="Zbieram Wasze niewysłane wiadomości. Bez imion, bez nazwisk, bez oceniania.\n\nNapisz w DM albo w odpowiedzi na Stories. Wybrane trafią na profil.\n\nSzczere wygrywa z pięknym.",
  story="Naklejka-pytanie jak w dniu 2, ale z podglądem pierwszych odpowiedzi."),
 dict(day=6, kind="carousel", title="Czego nikt nie mówi o dorosłości",
  slides=["Rzeczy, o których\nnikt nie mówi\n*o dorosłości*",
          "Większość przyjaźni\nnie kończy się kłótnią.\n\n*Kończy się ciszą.*",
          "Można kogoś kochać\ni *nie móc z nim być.*\n\nTo nie jest porażka.",
          "Rodzice też się boją.\n\n*Po prostu nie mówią.*",
          "Odpoczynek\nto nie lenistwo.\n\n*To naprawa.*",
          "Nie musisz dziś\ndawać rady.\n\n*Wystarczy, że jesteś.*\n\n" + CTA_SEND],
  caption="Dorosłość nie przyszła z instrukcją. Każdy z nas uczy się jej po cichu.\n\nKtóra z tych rzeczy trafiła w Ciebie najmocniej?",
  story="Ankieta: „Która prawda boli najbardziej?” 1 / 2 / 3"),
 dict(day=7, kind="reel", title="Reel: „Nie każde tęsknię znaczy wróć”",
  slides=["Nie każde „tęsknię”\nznaczy „wróć”.\n\nCzasem znaczy tylko:\n*„to było ważne”.*"],
  reel=dict(length="10 s",
            hook="Pierwsze 2 s: „Nie każde ‘tęsknię’ znaczy ‘wróć’.” Wolne pojawianie się słów.",
            onscreen=["Nie każde „tęsknię”", "znaczy „wróć”.", "(pauza 1 s)", "Czasem znaczy tylko:", "„to było ważne”."],
            voice="Spokojny lektor, drugie zdanie ciszej.",
            music="Ambient / pianino z lekkim szumem winylu. Najlepiej Twój własny utwór: pierwszy test, jak reaguje publiczność."),
  caption="Tęsknota nie zawsze jest prośbą o powrót. Czasem to tylko hołd dla tego, co było.\n\nWyślij to komuś, komu chciałeś/aś to powiedzieć. ✉️",
  story="Odpowiedzi na komentarze + naklejka reakcji (emoji slider)."),
 dict(day=8, kind="post", title="Telefon i numer",
  slides=["Wciąż pamiętam numer,\nktóry kiedyś był\nnajważniejszy w telefonie.\n\n*Nie napiszę.*\nAle pamiętam."],
  caption="Pamięć jest sprytniejsza niż serce. Ona nie zapomina, nawet kiedy my chcemy.\n\nCzy masz taki numer, który nadal znasz na pamięć?",
  story="Naklejka-pytanie: „Który numer znasz na pamięć, choć nie powinieneś/aś?”"),
 dict(day=9, kind="carousel", title="Znaki, że nadal tęsknisz",
  slides=["Znaki, że nadal\nza kimś tęsknisz\n*(choć mówisz, że nie)*",
          "Mijasz w sklepie coś,\nco ta osoba lubiła.\n\n*I przystajesz.*",
          "Zdarza Ci się napisać\ndługą wiadomość\n*i skasować.*",
          "Wchodzisz na czyjś profil.\n\n*Tylko „zobaczyć, czy się trzyma”.*",
          "Coś się wydarza\ni pierwsza myśl brzmi:\n\n*muszę to opowiedzieć…\ntylko komu?*",
          "Jeśli to Ty,\nto nie jest słabość.\n\n*To pamięć serca.*\n\n" + CTA_SEND],
  caption="Tęsknić można po cichu i bez powrotu. To nie znaczy, że robisz coś źle.\n\nKtóry punkt jest Twój? Napisz numer.",
  story="Quiz: „Ile punktów masz z 5?” (naklejka quizu)."),
 dict(day=10, kind="reel", title="Reel: „Zdarza Ci się pisać wiadomości, których nie wyślesz?”",
  slides=["Zdarza Ci się pisać wiadomość,\nktórej nigdy nie wyślesz?"],
  reel=dict(length="12 s",
            hook="Pierwsze 2 s: pytanie wprost do widza: „Zdarza Ci się pisać wiadomość, której nigdy nie wyślesz?”",
            onscreen=["Zdarza Ci się pisać wiadomość,", "której nigdy nie wyślesz?", "(ekran telefonu: mrugający kursor w pustym polu)", "Tutaj możesz.", "Napisz ją w komentarzu."],
            voice="Szeptem, blisko mikrofonu.",
            music="Delikatne pianino z pogłosem, bez perkusji."),
  caption="Napisz ją w komentarzu. Bez imion, bez adresata. Przeczytam każdą.\n\nTo bezpieczne miejsce na niewysłane rzeczy. ✉️",
  story="Odpowiadaj na wybrane komentarze w Stories (zrzut ekranu + Twój komentarz)."),
 dict(day=11, kind="post", title="Prośba o przeprosiny",
  slides=["Nie potrzebuję już przeprosin.\n\nWystarczyłoby usłyszeć:\n*„wiem, że to bolało”.*"],
  caption="Czasem wystarczy jedno zdanie, żeby zamknąć rozdział. Czekamy na nie latami.\n\nCo chciałbyś/chciałabyś usłyszeć?",
  story="Naklejka-pytanie: „Jedno zdanie, które chciałbyś/chciałabyś usłyszeć.”"),
 dict(day=12, kind="carousel", title="Wiadomości od Was (1)",
  slides=["WASZE\nniewysłane\n*wiadomości*  #1",
          "„Nie gniewam się.\nPo prostu nie wiem,\njak to zacząć od nowa.”\n\n*— anonimowo*",
          "„Tata, nauczyłeś mnie wszystkiego\npoza tym, jak się żegnać.”\n\n*— anonimowo*",
          "„Przepraszam, że nie\nodebrałam wtedy telefonu.\nTeraz bym odebrała.”\n\n*— anonimowo*",
          "Masz swoją?\n\nNapisz w DM lub w Stories.\n\n*Opublikuję anonimowo.*\n\n" + CTA_SEND],
  note="UWAGA: slajdy 2–4 to teksty ILUSTRACYJNE napisane przeze mnie. Zamień je na prawdziwe wiadomości od Waszych obserwujących, gdy tylko wpadną (za zgodą autorów).",
  caption="Seria, którą buduje społeczność. Dziękuję Wam za każdą wiadomość.\n\nWysyłajcie kolejne, także te trudne.",
  story="Przypomnij o możliwości wysłania wiadomości (link do DM)."),
 dict(day=13, kind="reel", title="Reel: „Najdziwniejsze jest to”",
  slides=["Najdziwniejsze jest to,\nże kiedyś pisaliśmy o wszystkim.\n\nDziś nie wiadomo nawet,\nczy wypada powiedzieć *„cześć”.*"],
  reel=dict(length="11 s",
            hook="Pierwsze 2 s: „Najdziwniejsze jest to, że kiedyś pisaliśmy o wszystkim.”",
            onscreen=["Najdziwniejsze jest to,", "że kiedyś pisaliśmy o wszystkim.", "Dziś nie wiadomo nawet,", "czy wypada powiedzieć", "„cześć”."],
            voice="Spokojnie, ostatnie słowo prawie szeptem.",
            music="Pianino + cichy dźwięk deszczu."),
  caption="Z bliskości do „cześć” w jednym kroku. Ten, kto to przeżył, wie.\n\nWyślij ten Reel osobie, do której to pasuje. ✉️",
  story="Udostępnij Reel + naklejka „Dodaj do”."),
 dict(day=14, kind="post", title="Podsumowanie i zaproszenie",
  slides=["Dziękuję, że tu jesteś.\n\nNiewysłane wiadomości są po to,\nżeby nikt nie zostawał z nimi\n*w samotności.*\n\n*Do jutra.* ✉️"],
  caption="Dwa tygodnie, wiele wiadomości. Dziękuję, że je piszesz i czytasz.\n\nJeśli to konto jest dla Ciebie ważne, obserwuj i zapisz ten post. Wyślij komuś, kto zrozumie. ✉️",
  story="Podsumowanie tygodnia: najpopularniejsze wiadomości + podziękowanie."),
]


# ---------- Rozszerzenie do 30 dni + poprawki ----------
import datetime
_by = {d["day"]: d for d in DAYS}

# Dzień 8 = Wigilia
_by[8] = dict(day=8, kind="post", title="Wigilia — puste miejsce",
  slides=["Dziś przy wielu stołach\nbędzie puste miejsce.\n\nNie tylko po tych,\nktórzy odeszli *na zawsze.*"],
  caption="Są święta, w których najgłośniej brakuje kogoś, o kim nikt nie mówi.\n\nJeśli ten dzień jest dla Ciebie trudny, nie musisz nic udawać. Jesteś tu mile widziany/a.",
  story="Cisza: jedna grafika z napisem „Jeśli dziś jest ciężko, jesteś tu mile widziany/a.” Bez ankiet.")

# Dzień 12: uczciwe oznaczenie (teksty pisze konto, nie obserwujący)
_by[12] = dict(day=12, kind="carousel", title="Listy bez adresu #1",
  slides=["LISTY\nbez adresu\n*#1*",
          "„Nie gniewam się.\nPo prostu nie wiem,\njak to zacząć od nowa.”\n\n*— do dawnego przyjaciela*",
          "„Nauczyłeś mnie wszystkiego,\npoza tym, jak się żegnać.”\n\n*— do taty*",
          "„Przepraszam, że nie\nodebrałam wtedy telefonu.\nTeraz bym odebrała.”\n\n*— do kogoś, kogo już nie ma*",
          "Masz swój list bez adresu?\n\nNapisz w DM lub w Stories.\n\n*Za Twoją zgodą opublikuję\nanonimowo.*\n\n" + CTA_SEND],
  caption="Listy bez adresu. Pierwsza część serii.\n\nJeśli chcesz, żeby Twój trafił do kolejnej części, napisz do mnie. Opublikuję tylko za Twoją zgodą i bez podpisu.",
  story="Przypomnij o możliwości wysłania listu w DM.")

# Dzień 15 = Sylwester
_by[15] = dict(day=15, kind="post", title="Sylwester",
  slides=["Nowy rok.\n\nNie wszystko\nzabieram ze sobą.\n\nZostawiam kilka wiadomości\n*niewysłanych.*"],
  caption="Nie wszystko musi iść z nami w nowy rok. Niektóre rzeczy wystarczy napisać i zostawić.\n\nCo zostawiasz za sobą w tym roku? Napisz jedno słowo.",
  story="Naklejka-pytanie: „Jedno słowo, które zostawiasz w tym roku.”")

# Dzień 16 = 1 stycznia
_by[16] = dict(day=16, kind="carousel", title="Do mnie sprzed roku",
  slides=["Do mnie\nsprzed roku\n*(5 zdań)*",
          "Nie wszystko było\nTwoją winą.",
          "Ci, którzy odeszli,\nnie zabrali\n*Twojej wartości.*",
          "Odpoczynek\nteż jest postępem.",
          "Nie musisz być tym,\nkim byłeś/aś w październiku.\n\n*Wolno Ci się zmienić.*",
          "Dobrze,\nże jeszcze tu jesteś.\n\n" + CTA_SEND],
  caption="Pierwszy dzień roku. Napisałem do siebie sprzed roku kilka zdań, które chciałbym usłyszeć.\n\nZapisz je. Wyślij komuś, kto wchodzi w ten rok z ciężkim sercem. ✉️",
  story="Ankieta: „Wchodzisz w nowy rok lżejszy/a czy cięższy/a?”")

_new = [
 dict(day=17, kind="reel", title="Reel: „Co słychać?”",
  slides=["„Co słychać?”\n\n„Wszystko dobrze.”"],
  reel=dict(length="9 s", hook="Pierwsze 2 s: „Co słychać?” i odpowiedź „Wszystko dobrze.” na ekranie.",
   onscreen=["„Co słychać?”", "„Wszystko dobrze.”", "(pauza 1 s)", "A myślę o Tobie od rana."],
   voice="Dwa głosy: pytanie normalnie, odpowiedź ciszej. Ostatnie zdanie szeptem.",
   music="Pianino, ciche."),
  caption="Najczęściej kłamiemy w odpowiedzi na najprostsze pytanie.\n\nKomu ostatnio odpowiedziałeś/aś „wszystko dobrze”, choć nie było?",
  story="Naklejka reakcji (emoji slider) pod Reelem."),
 dict(day=18, kind="post", title="Numer telefonu",
  slides=["Wciąż pamiętam numer,\nktóry kiedyś był\nnajważniejszy w telefonie.\n\n*Nie napiszę.*\nAle pamiętam."],
  caption="Pamięć jest sprytniejsza niż serce. Ona nie zapomina, nawet kiedy my chcemy.\n\nMasz taki numer, który nadal znasz na pamięć?",
  story="Naklejka-pytanie: „Który numer znasz na pamięć, choć nie powinieneś/aś?”"),
 dict(day=19, kind="carousel", title="Zdania, które chcielibyśmy usłyszeć",
  slides=["Zdania, które\nchcielibyśmy\n*usłyszeć*",
          "„Widzę, ile Cię to kosztowało.”",
          "„Możesz mi powiedzieć wszystko.”",
          "„Nie musisz być silny/a\nprzy mnie.”",
          "„Cieszę się, że jesteś.”\n\n*Po prostu.*",
          "Powiedz komuś jedno z nich.\n\n" + CTA_SEND],
  caption="Takie zdania są rzadkie. A ich brak boli bardziej, niż się przyznajemy.\n\nKtórego potrzebujesz najbardziej?",
  story="Ankieta: „Które zdanie najbardziej Ci brakuje?” (2 opcje)."),
 dict(day=20, kind="reel", title="Reel: „Dziś nie napiszę”",
  slides=["Dziś nie napiszę.\n\n*Naprawdę.*"],
  reel=dict(length="10 s", hook="Pierwsze 2 s: „Dziś nie napiszę.” Pauza. „Naprawdę.”",
   onscreen=["Dziś nie napiszę.", "(kursor mruga w pustym polu)", "Naprawdę.", "(wpisuje: „cześć”, kasuje)"],
   voice="Spokojny szept, bez muzyki w pierwszej sekundzie.",
   music="Cicha pętla pianina."),
  caption="Wszyscy mamy taki dzień, w którym wygrywa rozsądek. Czasem na jeden wieczór.\n\nWyślij to komuś, kto też dziś nie napisze. ✉️",
  story="Odpowiedzi na komentarze + zdjęcie pustego pola wiadomości."),
 dict(day=21, kind="post", title="Niedziela",
  slides=["Niedziela jest dniem,\nw którym najbardziej brakuje.\n\nNie dlatego, że cisza.\n*Dlatego, że nikt nie dzwoni.*"],
  caption="Niedzielny wieczór ma w sobie coś, co przypomina o wszystkim naraz.\n\nJeśli to czytasz, nie jesteś sam/a. Napisz „jestem” w komentarzu.",
  story="Spokojny wieczorny cytat + naklejka „Dodaj do”."),
 dict(day=22, kind="carousel", title="Jak przestać czekać na odpowiedź",
  slides=["Jak przestać czekać\nna odpowiedź\n*(5 kroków)*",
          "1. Napisz wszystko.\n\n*Ale nie wysyłaj.*\nZapisz w notatkach.",
          "2. Wyłącz powiadomienia\nna 24 godziny.\n\n*Tylko od jednej osoby.*",
          "3. Zrób listę rzeczy,\nktóre zrobisz dla siebie\ndziś.\n\n*Trzy wystarczą.*",
          "4. Powiedz komuś bliskiemu,\nże jest Ci ciężko.\n\n*Nie musisz tłumaczyć.*",
          "5. Odpuść godzinę.\nPotem kolejną.\n\n*Tak to działa.*\n\n" + CTA_SEND],
  caption="Nie ma jednego sposobu. Są małe kroki.\n\nZapisz, żeby wrócić, gdy będzie trudno. Wyślij komuś, kto czeka na wiadomość. ✉️",
  story="Link do posta + naklejka „Zapisz”."),
 dict(day=23, kind="post", title="Dokończ zdanie",
  slides=["Dokończ zdanie:\n\n*Najbardziej brakuje mi…*\n\nNapisz w komentarzu."],
  caption="Dokończ zdanie. Bez adresata, bez oceniania. Przeczytam wszystkie.\n\nPierwsze trzy odpowiedzi przypnę.",
  story="Zrzut komentarzy + pytanie do widzów."),
 dict(day=24, kind="reel", title="Reel: „Pięć lat później”",
  slides=["Pięć lat później\nnadal wiem, jak pijesz kawę."],
  reel=dict(length="9 s", hook="Pierwsze 2 s: „Pięć lat później…”",
   onscreen=["Pięć lat później", "nie pamiętam kłótni.", "Pamiętam, jak pijesz kawę."],
   voice="Cicho, powoli.", music="Pianino, wolne."),
  caption="Z czasem znikają kłótnie, a zostają drobiazgi.\n\nCo Ty pamiętasz najdłużej?",
  story="Naklejka-pytanie: „Najmniejszy szczegół, który pamiętasz?”"),
 dict(day=25, kind="post", title="Rozmowy, które były",
  slides=["Nie wszystkie rozmowy\nmuszą mieć koniec.\n\nCzasem wystarczy,\nże *były.*"],
  caption="Niektóre relacje nie przetrwały, ale to, czego nas nauczyły, zostało.\n\nZa co jesteś wdzięczny/a komuś, kogo już nie ma w Twoim życiu?",
  story="Ankieta: „Wracasz czasem do starych rozmów?” TAK / NIE"),
 dict(day=26, kind="carousel", title="Wiadomości, które warto wysłać",
  slides=["Wiadomości,\nktóre warto wysłać\n*(zanim będzie za późno)*",
          "Do kogoś,\nkomu wiele zawdzięczasz.\n\n*I nigdy nie powiedziałeś/aś.*",
          "Do kogoś,\nz kim urwał się kontakt\nbez powodu.",
          "Do kogoś,\nkomu należą się przeprosiny.\n\n*Nawet po latach.*",
          "Do siebie,\nkiedy najbardziej tego potrzebujesz.",
          "Wyślij dziś jedną.\n\n*Tylko jedną.*\n\n" + CTA_SEND],
  caption="Niektóre wiadomości wysyła się tylko raz. Bo drugiej szansy nie ma.\n\nKtórą wyślesz dziś?",
  story="Naklejka-pytanie: „Do kogo napiszesz dziś?”"),
 dict(day=27, kind="reel", title="Reel: „Wszystko dobrze”",
  slides=["Najtrudniejsze zdanie:\n„wszystko dobrze”."],
  reel=dict(length="8 s", hook="Pierwsze 2 s: „Najtrudniejsze zdanie to: wszystko dobrze.”",
   onscreen=["Najtrudniejsze zdanie:", "„wszystko dobrze”.", "(pauza)", "Kiedy nie jest."],
   voice="Spokojny szept.", music="Pętla pianina."),
  caption="Czasem najodważniejsze, co możesz zrobić, to powiedzieć: „nie jest dobrze”.\n\nWyślij ten Reel komuś, kto mówi „wszystko dobrze”. ✉️",
  story="Udostępnij Reel + naklejka „Dodaj do”."),
 dict(day=28, kind="post", title="Prawdziwie, nie pięknie",
  slides=["Nie piszę po to,\nżeby było *pięknie.*\n\nPiszę po to,\nżeby było *prawdziwie.*"],
  note="Slot można zamienić na „Listy bez adresu #2”, jeśli do tego czasu przyjdą prawdziwe wiadomości od obserwujących (za zgodą autorów).",
  caption="To konto jest dla wiadomości, których nie ma gdzie wysłać. Dziękuję, że je tu zostawiacie.\n\nJeśli chcesz podzielić się swoją, napisz do mnie.",
  story="Podziękowanie + link do DM."),
 dict(day=29, kind="carousel", title="Rzeczy, które zostały",
  slides=["Rzeczy,\nktóre zostały\n*po kimś*",
          "Kubek,\nz którego nikt już nie pije.",
          "Playlista,\nktórej nie da się\nwłączyć bez myślenia o tej osobie.",
          "Zdjęcie\nw telefonie,\nktórego nie usunąłeś/aś.",
          "Bluza,\nktóra nadal\n*pachnie.*",
          "Co zostało po kimś u Ciebie?\n\nNapisz w komentarzu.\n\n" + CTA_SEND],
  caption="Przedmioty mają dłuższą pamięć niż ludzie.\n\nCo zostało po kimś u Ciebie?",
  story="Naklejka-pytanie z tym samym pytaniem."),
 dict(day=30, kind="post", title="30 dni i pytanie o muzykę",
  slides=["Dziękuję za ten miesiąc.\n\nGdyby te wiadomości\nmiały swoją muzykę,\n*chcielibyście ją usłyszeć?*"],
  caption="Mam w głowie dźwięk do tych wiadomości. Zastanawiam się, czy chcielibyście go usłyszeć.\n\nNapisz w komentarzu „tak”, jeśli tak.",
  story="Ankieta: „Muzyka do wiadomości?” TAK / MOŻE"),
]
for d in _new:
    _by[d["day"]] = d
DAYS = [ _by[k] for k in sorted(_by) ]

START = datetime.date(2026, 12, 17)  # dzień 1 (opublikowany)
for d in DAYS:
    d["date"] = (START + datetime.timedelta(days=d["day"] - 1)).isoformat()
    d["time"] = "19:30"

# ---- Przesunięcie dat po publikacji dnia 3 (17.12, bonus) ----
_newdates = {2:"2026-12-18",4:"2026-12-19",5:"2026-12-20",6:"2026-12-21",7:"2026-12-22",9:"2026-12-23",8:"2026-12-24",
 10:"2026-12-25",11:"2026-12-26",12:"2026-12-27",13:"2026-12-28",14:"2026-12-29",17:"2026-12-30",15:"2026-12-31",16:"2027-01-01"}
for _d in DAYS:
    if _d["day"] in _newdates: _d["date"] = _newdates[_d["day"]]
    elif _d["day"] >= 18: _d["date"] = (datetime.date(2027,1,2) + datetime.timedelta(days=_d["day"]-18)).isoformat()
DAYS = sorted(DAYS, key=lambda d: d["date"])

# ---- v2: nowe Reelsy pod "wysyłania" (konkretne sceny + adresat) ----
_R = {
 3: dict(title="Reel: Dwie osoby, 438 dni ciszy", length="15 s",
   hook="Dwie osoby. Obie wiedzą, że druga czeka. Licznik dni ciszy rośnie.",
   onscreen=["Dwie osoby.","Obie wiedzą, że druga czeka.","Żadna nie napisze pierwsza.","438 dni ciszy","Duma jest tania. Do czasu.","Wyślij to tej osobie.","Ktoś musi być pierwszy."],
   caption="Dwie osoby. Obie czekają. Żadna nie pisze.\n\nWyślij to tej jednej osobie. Nie musisz nic dopisywać. ✉️\nJeśli to Ty czekasz, zapisz i napisz dziś."),
 7: dict(title="Reel: Zamiast „tęsknię” mówimy", length="14 s",
   hook="Zamiast „tęsknię” mówimy: — lista zdań, które każdy zna.",
   onscreen=["Zamiast „tęsknię” mówimy:","„Dawno nie gadaliśmy.”","„Ta piosenka leciała w sklepie.”","„Co u Ciebie? Tak z ciekawości.”","Obie strony wiedzą, co to znaczy.","Wyślij komuś „dawno nie gadaliśmy”."],
   caption="Nikt nie mówi „tęsknię”. Wszyscy mówią „ta piosenka leciała w sklepie”.\n\nKtóre z tych zdań ostatnio wysłałaś/eś Ty? Napisz w komentarzu. ✉️"),
 10: dict(title="Reel: Jak kończą się dorosłe przyjaźnie", length="16 s",
   hook="Nikt nie mówi, jak kończą się przyjaźnie dorosłych.",
   onscreen=["Jak kończą się dorosłe przyjaźnie:","Bez kłótni.","Bez pożegnania.","Któregoś dnia odpisujesz po tygodniu.","Potem po miesiącu.","Potem wcale.","Wyślij to komuś, z kim to się stało."],
   caption="Straciłaś/eś kogoś bez kłótni? To najtrudniejszy rodzaj straty, bo nie ma kogo obwiniać.\n\nWyślij to tej jednej osobie. Może też o tym myśli. ✉️"),
 13: dict(title="Reel: Najgorsze są zwykłe rzeczy", length="16 s",
   hook="Najgorsze po rozstaniu nie jest płacz. Najgorsze są zwykłe rzeczy.",
   onscreen=["Najgorsze po rozstaniu nie jest płacz.","Najgorsze są zwykłe rzeczy:","piosenka, której nie możesz puścić,","ulica, którą omijasz,","dobra wiadomość, którą nie masz komu wysłać.","Wyślij to komuś, kto to teraz przechodzi."],
   caption="Dobra wiadomość, którą nie masz komu wysłać. To zdanie zna każdy, kto kogoś stracił.\n\nWyślij to komuś, kto właśnie to przechodzi. Czasem wystarczy, że ktoś wie. ✉️"),
 17: dict(title="Reel: Dwa zdania, którymi kłamiemy", length="14 s",
   hook="Są dwa zdania, którymi okłamujemy najbliższych.",
   onscreen=["Dwa zdania, którymi okłamujemy najbliższych:","„Wszystko dobrze.”","„Nie ma o czym mówić.”","Prawda brzmi:","„Nie wiem, od czego zacząć.”","Zapytaj dziś kogoś drugi raz."],
   caption="Zapytaj dziś kogoś „jak się czujesz?” drugi raz. Pierwszy raz usłyszysz „dobrze”.\n\nWyślij to osobie, która ostatnio mówi tylko „dobrze”. ✉️"),
 20: dict(title="Reel: Pierwsza osoba, która przyszła Ci do głowy", length="14 s",
   hook="Test: pierwsza osoba, która przyszła Ci do głowy po tym zdaniu.",
   onscreen=["Pomyśl o kimś, kogo już nie ma w Twoim życiu.","Nie wybieraj. Ta osoba sama się pojawi.","(pauza 1 s)","Ta, której już nie napiszesz.","Albo napiszesz.","Wyślij jej ten Reel. Bez słowa."],
   caption="Kto się pojawił? Nie musisz odpisywać. Wystarczy, że wiesz.\n\nA jeśli chcesz: wyślij jej ten Reel. Bez podpisu. Ona zrozumie. ✉️"),
 24: dict(title="Reel: Za pięć lat", length="14 s",
   hook="Za pięć lat nie będziesz pamiętać, o co się pokłóciliście.",
   onscreen=["Za pięć lat nie będziesz pamiętać,","o co się pokłóciliście.","Będziesz pamiętać,","że żadne nie napisało pierwsze.","Pierwsza wiadomość nie jest przegraną."],
   caption="Duma jest tania, dopóki nie zacznie kosztować kogoś ważnego.\n\nWyślij to osobie, do której powinnaś/powinieneś napisać pierwsza/pierwszy. ✉️"),
 27: dict(title="Reel: Zdanie, na które ktoś czeka", length="13 s",
   hook="Jedno zdanie, na które ktoś czeka od roku.",
   onscreen=["Jedno zdanie, na które ktoś czeka od roku:","„Brakuje mi naszych rozmów.”","Nie „wróć”. Nie „przepraszam”.","Tylko prawda.","Wyślij je dziś, zanim zrobi się za późno."],
   caption="Brakuje mi naszych rozmów. Pięć słów, które mogą zmienić czyjś rok.\n\nWyślij je dziś. Albo wyślij ten Reel i niech zrobi to za Ciebie. ✉️"),
}
for _d in DAYS:
    if _d["day"] in _R:
        r=_R[_d["day"]]
        _d["title"]=r["title"]
        _d["reel"]=dict(length=r["length"],hook=r["hook"],onscreen=r["onscreen"],voice="brak",music="własny ambient")
        _d["caption"]=r["caption"]
        _d["slides"]=["\n".join(r["onscreen"][:3])]

# ---- v2: mocniejsze posty ----
_P = {
 5: "Jedno zdanie.\nJedna osoba.\n\nGdyby odpowiedź była pewna,\n*jakie to byłoby zdanie?*\n\nNapisz w komentarzu. Bez imienia.",
 14: "Jeśli czytasz to późnym wieczorem,\nto nie dlatego, że nie możesz spać.\n\n*Dlatego, że ktoś nadal\njest w Twojej głowie.*",
 15: "Nie postanowienia.\n\nJedno:\n*odpowiedzieć na tę wiadomość,*\nktórą od miesięcy masz w głowie.",
 25: "Najdłuższa rozmowa\nto ta,\n*której nigdy nie zaczęliśmy.*",
 28: "Czasem nie tęsknisz za człowiekiem.\n\nTęsknisz za sobą\n*z czasów, gdy był obok.*",
}
for _d in DAYS:
    if _d["day"] in _P: _d["slides"]=[_P[_d["day"]]]

# ---- v3: Reelsy pod polskie nastroje ----
_R3 = {
 7: dict(title="Reel: Przed świętami zrób jedno", length="12 s",
   hook="Przed świętami zrób jedno: napisz do osoby, z którą „jakoś się rozeszło”.",
   onscreen=["Przed świętami zrób jedno:","Napisz do osoby,","z którą „jakoś się rozeszło”.","Nie musisz tłumaczyć. Wystarczy:","„Wesołych świąt. Pamiętam o Tobie.”","Wyślij to komuś, kto na to czeka."],
   caption="W święta najgłośniej brzmi telefon, który nie dzwoni.\n\nWyślij to osobie, z którą „jakoś się rozeszło”. Jedno zdanie potrafi zmienić czyjeś święta. ✉️\nZapisz, żebyś nie zapomniała/zapomniał."),
 10: dict(title="Reel: Pełny stół, puste krzesło", length="12 s",
   hook="Pełny stół. Jedno puste krzesło. Wszyscy udają, że go nie widzą.",
   onscreen=["Pełny stół.","Jedno puste krzesło.","Wszyscy udają, że go nie widzą.","Nie udawaj.","Dziś zadzwoń do kogoś, kto jest sam.","Wyślij to osobie, której dziś brakuje."],
   caption="Nie każdy ma dziś pełny stół. Wystarczy jeden telefon, żeby ktoś nie siedział sam.\n\nWyślij to osobie, której dziś brakuje. Albo tej, która jest sama. ✉️"),
 13: dict(title="Reel: Zanim odpiszesz komuś, kto wraca po ciszy", length="13 s",
   hook="Zanim odpiszesz komuś, kto wraca po ciszy — zapytaj siebie, dlaczego wraca.",
   onscreen=["Zanim odpiszesz komuś,","kto wraca po ciszy,","zapytaj siebie:","czy wraca, bo tęskni,","czy dlatego, że ktoś inny nie odpisał?","Wyślij to komuś, kto właśnie dostał „hej”."],
   caption="Cisza trwała miesiącami. „Hej” zajęło 3 sekundy. Pomyśl, zanim odpiszesz.\n\nWyślij to komuś, kto właśnie dostał „hej” po długiej przerwie. ✉️"),
 17: dict(title="Reel: Sylwester i ta jedna osoba", length="12 s",
   hook="Sylwester to jedyna noc, kiedy wszyscy udają, że nie myślą o kimś.",
   onscreen=["Sylwester to jedyna noc,","kiedy wszyscy udają,","że nie myślą o kimś.","O północy wszyscy się całują.","A Ty patrzysz w telefon.","Wyślij to osobie, o której pomyślisz o północy."],
   caption="O północy wszyscy się przytulają. A Ty sprawdzasz telefon.\n\nWyślij to osobie, o której pomyślisz o północy. Zanim zrobi się za późno. ✉️"),
 20: dict(title="Reel: Nowy rok nie kasuje ludzi z głowy", length="12 s",
   hook="Styczeń. Wszyscy mówią „nowa ja”. A Ty czekasz na wiadomość z zeszłego roku.",
   onscreen=["Styczeń.","Wszyscy mówią: „nowy rok, nowy ja”.","A Ty nadal czekasz na wiadomość","z zeszłego roku.","Nowy rok nie kasuje ludzi z głowy.","Wyślij to komuś, kto wie, o kim mowa."],
   caption="Nowy rok nie kasuje ludzi z głowy. Kasuje tylko kalendarz.\n\nWyślij to komuś, kto wie, o kim mowa. ✉️"),
 24: dict(title="Reel: Znak, że to już nie przyjaźń", length="13 s",
   hook="Znak, że to już nie przyjaźń: Ty piszesz pierwszy, Ty pytasz, Ty pamiętasz.",
   onscreen=["Znak, że to już nie przyjaźń:","Ty piszesz pierwszy.","Ty pytasz, co słychać.","Ty pamiętasz o urodzinach.","A druga strona pamięta o Tobie,","gdy czegoś potrzebuje.","Wyślij to osobie, która daje więcej, niż dostaje."],
   caption="Przyjaźń to nie rachunek. Ale też nie wolontariat.\n\nZgadzasz się? Napisz w komentarzu. Albo wyślij to komuś, kto daje więcej, niż dostaje. ✉️"),
 27: dict(title="Reel: Kiedy ostatnio zadzwoniłaś/eś do rodziców?", length="11 s",
   hook="Rodzice się starzeją. Kiedy ostatnio zadzwoniłaś/eś do nich bez powodu?",
   onscreen=["Rodzice się starzeją.","Nikt nie uprzedza,","że to dzieje się nagle.","Kiedy ostatnio zadzwoniłaś/eś do nich","bez powodu?","Zadzwoń dziś. Bez powodu."],
   caption="Nie czekaj na święta. Nie czekaj na powód.\n\nWyślij to rodzicowi. Albo sobie, żebyś zadzwoniła/zadzwonił. ✉️"),
}
for _d in DAYS:
    if _d["day"] in _R3:
        r=_R3[_d["day"]]
        _d["title"]=r["title"]
        _d["reel"]=dict(length=r["length"],hook=r["hook"],onscreen=r["onscreen"],voice="brak",music="własny ambient")
        _d["caption"]=r["caption"]
        _d["slides"]=["\n".join(r["onscreen"][:3])]

# ---- v4: ostrzejsze teksty (psychologia udostępnień/zapisów) ----
_V4 = {
 6: dict(slides=[
   "O dorosłości nikt Ci nie powiedział *tych rzeczy*",
   "Przyjaźnie rzadko kończą się kłótnią.\n*Kończą się tym, że ktoś przestaje pisać pierwszy.*",
   "Najbardziej boli nie ten, kto Cię zranił.\n*Tylko ten, kto widział i nic nie zrobił.*",
   "Rodzice nie są już silni.\n*Po prostu udają przy Tobie.*",
   "Można kogoś kochać\n*i nigdy do niego nie wrócić.*\nOba są prawdą.",
   "Nikt Ci nie powie, że to już koniec.\n*Któregoś dnia po prostu nie masz do kogo napisać.*\n\nWyślij to komuś, kto zrozumie. ✉️"],
   caption="Przeczytaj powoli. Która z tych rzeczy uderzyła Cię najmocniej?\n\nNapisz numer slajdu w komentarzu. Zapisz, jeśli kiedyś będziesz tego potrzebować."),
 14: dict(caption="Jeśli ten post trafił w Ciebie, to znasz to uczucie lepiej, niż chciałbyś/chciałabyś.\n\nZapisz go na kolejną bezsenną noc. Napisz „wieczór” w komentarzu, jeśli to o Tobie. Wyślij komuś, kto też nie śpi. ✉️"),
 16: dict(slides=[
   "Zdania, które ktoś powinien Ci powiedzieć *rok temu*",
   "Nie wszystko było Twoją winą.",
   "Ci, którzy odeszli, nie zabrali *Twojej wartości.*",
   "Odpoczynek też jest postępem.",
   "Nie musisz być tym, kim byłeś/aś w zeszłym roku.\n*Wolno Ci się zmienić.*",
   "Dobrze, że jeszcze tu jesteś.\n\nWyślij to komuś, kto wchodzi w ten rok z ciężkim sercem. ✉️"],
   caption="Pierwszy dzień roku. Te zdania powinien Ci ktoś powiedzieć dawno temu. Więc mówię je teraz.\n\nZapisz je. Wyślij komuś, kto wchodzi w ten rok z ciężkim sercem. ✉️"),
 19: dict(slides=[
   "Zdania, które chcesz usłyszeć od *jednej konkretnej osoby*",
   "„Miałeś/aś rację. Przepraszam.”",
   "„Tęskniłem/am. Po prostu bałem/am się napisać.”",
   "„Nie byłeś/aś problemem.\n*Problemem był mój strach.*”",
   "„Jestem. *Jeśli jeszcze chcesz.*”",
   "Które chcesz usłyszeć? I od kogo?\n\nWyślij to osobie, od której czekasz na któreś z nich. ✉️"],
   caption="Wszyscy czekamy na jakieś zdanie. Od kogoś. Od lat.\n\nNapisz numer tego, które Ty chcesz usłyszeć. Wyślij to osobie, która mogłaby je powiedzieć. ✉️"),
 21: dict(slides=["Ekran telefonu się rozświetla.\nSerce robi skok.\n*To tylko reklama.*"],
   caption="Każdy zna ten ułamek sekundy.\n\nNapisz „ja” w komentarzu, jeśli kiedykolwiek Ci się to zdarzyło. Wyślij komuś, kto też czeka. ✉️"),
 22: dict(slides=[
   "Jak przestać czekać na wiadomość od kogoś, *kto nie napisze*",
   "1. Przestań sprawdzać, kiedy był aktywny.\n*To nie jest informacja. To nałóg.*",
   "2. Przestań układać za niego wytłumaczenia.\n*Nikt nie myśli o Tobie tyle, ile Ty o nim.*",
   "3. Cisza to też odpowiedź.\n*Najuczciwsza, jaką dostaniesz.*",
   "4. Nie czekasz na człowieka.\n*Czekasz na wersję, w której Cię wybrał.*",
   "5. Odpisz sobie. Dziś. Jednym zdaniem.\n\nZapisz to na dzień, kiedy znów będziesz sprawdzać telefon. ✉️"],
   caption="Czekanie to nie miłość. To nawyk, który wygląda jak nadzieja.\n\nZapisz, żeby wrócić, gdy będzie trudno. Wyślij komuś, kto właśnie sprawdza telefon. ✉️"),
 28: dict(caption="Czasem tęsknimy za tym, kim byliśmy przy kimś. Nie za nim.\n\nCzy to o Tobie? Napisz „tak”. Zapisz, jeśli ten post jest o Tobie. Wyślij komuś, kto zrozumie. ✉️"),
 29: dict(slides=[
   "Rzeczy, które zostały *po kimś*",
   "Kontakt w telefonie, którego nie usuniesz.\n*Bo usunięcie byłoby ostateczne.*",
   "Playlista, której nie da się włączyć w samochodzie.",
   "Zdjęcie, które przewijasz szybko,\n*żeby się nie zatrzymać.*",
   "Czyjaś bluza, która już nie pachnie.\n*A Ty i tak jej nie oddajesz.*",
   "Co zostało po kimś u Ciebie?\nNapisz w komentarzu.\n\nWyślij to komuś, kto zrozumie. ✉️"],
   caption="Przedmioty mają dłuższą pamięć niż ludzie.\n\nCo zostało po kimś u Ciebie? Napisz w komentarzu. Wyślij komuś, kto zna to uczucie. ✉️"),
 30: dict(caption="Dziękuję za ten miesiąc.\n\nNapisz w komentarzu jedno słowo, które opisuje wiadomość, której nigdy nie wysłałeś/aś. Przypnę te, które zostaną ze mną najdłużej.\n\nA jeśli chcesz usłyszeć, jak brzmiałaby do nich muzyka, napisz „tak”. 🎧"),
}
for _d in DAYS:
    if _d["day"] in _V4:
        for _k,_v in _V4[_d["day"]].items(): _d[_k]=_v

# ---- v5 (24.12): po raporcie z 17.12 — Reel ze sceną + „wyślij tej osobie” jako jedyny miał udostępnienia.
# Posty/karuzele: druga osoba, konkretna scena, konkretna osoba z życia czytelnika, komentarz = 1 słowo/numer.
# Reelsy, dni opublikowane (1–3) i dni świąteczne (8, 15, 16) bez zmian. Daty bez zmian.
_V5 = {
 4: dict(title="Wiadomość, która wisi",
   slides=["Twoja ostatnia wiadomość\ndo tej osoby\nwisi od miesięcy.\n\n*Wyświetlona.*\n\nA Ty nadal czasem\ntam zaglądasz."],
   caption="Nie było kłótni. Była wiadomość, na którą nikt nie odpisał.\n\nJeśli wiesz, o czyją rozmowę chodzi, napisz w komentarzu „wiem”. Wyślij to komuś, kto też tam zagląda. ✉️"),
 5: dict(title="„Dojechałaś/eś?”",
   slides=["Jest ktoś, kto zawsze pyta:\n*„dojechałaś/eś?”*\n\nNawet gdy wracasz\nz drugiego końca miasta.\n\nTo jego sposób\nna *„kocham”.*"],
   caption="Niektórzy nie mówią „kocham”. Pytają, czy dojechałaś/eś.\n\nWyślij to tej osobie. Niech wie, że to zauważasz. ✉️\nW komentarzu napisz tylko jej pierwszą literę imienia."),
 9: dict(slides=[
   "Nadal za kimś tęsknisz,\njeśli robisz\n*choć jedno z tego*",
   "Mijasz w sklepie coś,\nco ta osoba lubiła.\n\n*I przystajesz.*",
   "Piszesz długą wiadomość.\n\n*I kasujesz ją po kawałku.*",
   "Wchodzisz na jej profil.\n\n*Tylko „zobaczyć, czy się trzyma”.*",
   "Dzieje się coś dobrego\ni pierwsza myśl brzmi:\n\n*muszę jej powiedzieć…*\n\nA potem sobie przypominasz.",
   "Ile punktów masz?\nNapisz liczbę w komentarzu.\n\nWyślij to osobie, która wie,\n*o kim teraz myślisz.* ✉️"],
   caption="Tęsknić można po cichu i bez powrotu. To nie jest słabość.\n\nIle punktów masz z 4? Napisz samą liczbę. Wyślij to przyjaciółce/przyjacielowi, która/który zna tę historię. ✉️"),
 11: dict(title="„Jadłaś/eś coś?”",
   slides=["Mama dzwoni i pyta:\n*„jadłaś/eś coś?”*\n\nOdpowiadasz „tak”\ni szybko kończysz.\n\nA to było jej\n*„tęsknię za Tobą”.*"],
   caption="Rodzice rzadko mówią „tęsknię”. Pytają, czy jadłaś/eś, czy masz ciepłą kurtkę, kiedy przyjedziesz.\n\nWyślij to mamie albo tacie. Bez słowa. ✉️\nA w komentarzu napisz, jak Twoja mama mówi „kocham” — wystarczą dwa słowa."),
 18: dict(title="Usunięty kontakt",
   slides=["Usunąłeś/aś ten kontakt.\n\nAle gdyby ten numer\nzadzwonił dziś w nocy,\n\n*wiesz, kto by to był.*"],
   caption="Kontakt można usunąć jednym ruchem. Pamięć nie ma takiego przycisku.\n\nJeśli masz taki numer, wstaw w komentarzu „📞”. Wyślij to komuś, kto zna Twoją historię. ✉️"),
 23: dict(title="Trzy słowa do jednej osoby",
   slides=["Pomyśl o jednej osobie.\n\nDokończ:\n*„Do dziś Ci nie powiedziałem/am, że…”*\n\nWystarczą trzy słowa."],
   caption="Bez imion. Trzy słowa w komentarzu wystarczą.\n\nA jeśli masz odwagę, wyślij to tej osobie. Może dokończy za Ciebie. ✉️"),
 25: dict(title="Radio w samochodzie",
   slides=["Siedzicie obok siebie\nw samochodzie\ni oboje udajecie,\nże słuchacie radia.\n\n*Najdłuższa rozmowa\nto ta, której nie zaczęliście.*"],
   caption="Czasem między dwiema osobami jest jedno zdanie i godzina ciszy.\n\nZnasz to? Napisz „radio” w komentarzu. Wyślij to osobie, z którą macie tę rozmowę do odbycia. ✉️"),
 26: dict(title="Gotowe wiadomości do wysłania",
   slides=["Wiadomości do wysłania,\n*zanim będzie za późno*\n(gotowe do skopiowania)",
   "1. Do kogoś, kto w Ciebie uwierzył,\nzanim Ty uwierzyłeś/aś:\n\n*„Pamiętam, co mi wtedy powiedziałeś/aś.”*",
   "2. Do przyjaciela,\nz którym urwało się bez powodu:\n\n*„Głupio wyszło. Kawa?”*",
   "3. Do babci albo dziadka:\n\n*„Podyktujesz mi ten przepis?\nChcę go mieć.”*",
   "4. Do kogoś, kogo dawno\npowinieneś/powinnaś przeprosić:\n\n*„Miałeś/aś rację. Przepraszam.”*",
   "Wyślij dziś jedną.\nNapisz w komentarzu jej numer.\n\n" + CTA_SEND],
   caption="Gotowe zdania. Wystarczy skopiować i wysłać.\n\nZapisz, żeby nie zapomnieć. Napisz w komentarzu numer tej, którą wyślesz dziś. ✉️"),
}
for _d in DAYS:
    if _d["day"] in _V5:
        for _k,_v in _V5[_d["day"]].items(): _d[_k]=_v
