# Company Brain dla transportu, cła i części lotniczych

Przewoźnik pyta, kiedy ktoś zauważył szkodę. Zapytaj o adnotację do przesyłki CMR-2602-1062. Otwórz list przewozowy i znajdź „pallet tipped”. Wpis dokumentuje szkodę. Odpowiedzialność pozostaje otwarta.

[Od czatu do cotygodniowej listy kontrolnej z RAG, wiki, grafem i własnym agentem – film i trzy pliki do ćwiczeń](../README.md)

## Dwa słowa o liście przewozowym

**Co potwierdza adnotacja w liście przewozowym?**

W filmie pojawia się adnotacja „Przewrócona paleta”. Przed udzieleniem odpowiedzi przewoźnikowi sprawdź oryginalny zapis w liście przewozowym. Sam zapis nie wskazuje, kto odpowiada za szkodę.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/f29dc5281d27/pl.mp4" %}

[Obejrzyj z polskimi napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/0fd88f83aab0435f/index.html?v=company-brain-transport) · [Pobierz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/f29dc5281d27/pl.mp4)

[Utwórz bazę wiedzy](../set-up-a-knowledge-base.md) · [Skonfiguruj agenta](../agents.md) · [Wszystkie dziewięć filmów branżowych](README.md)

## Więcej przykładów z dokumentów demonstracyjnych

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demonstracja z wymyślonymi danymi · Angielski · 1:32 min · Full HD_

[Film z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Pobierz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: 30 fikcyjnych dokumentów dla tej branży. Nazwy firm, numery dokumentów i wartości są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon dla tej branży w **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Knowledge bases** (przesyłasz do nich swoje dokumenty):

* Freight contracts and damage claims (niem. Frachtverträge und Schadensfälle)
* Customs and dangerous goods (niem. Zoll und Gefahrgut)
* Aviation: parts and releases (niem. Luftfahrt: Teile und Freigaben)

**Agents** (jednego wybierasz w Chat):

* Freight damage assistant CMR (niem. Frachtschaden-Assistent CMR)
* Evidence watch (niem. Nachweis-Wächter)
* Parts provenance checker (niem. Teile-Herkunftsprüfer)

Nazwy i opisy pochodzą z szablonu. Są tworzone w języku osoby, która włącza szablon; niemiecka nazwa jest tu podana w nawiasie. Te same nazwy pojawiają się na karcie **Knowledge Base** i w wyborze agenta w Chat.

## Przykładowe pytania ze zbioru demonstracyjnego

| Pytanie | Odpowiedź |
| --- | --- |
| Jaki numer rejestracyjny pojazdu i adnotację o szkodzie zapisano dla przesyłki CMR-2602-1062? | Numer rejestracyjny XX-NR 4471, adnotacja o szkodzie „pallet tipped”, ze źródłem w postaci listu przewozowego. |
| Czy są sprzeczne stwierdzenia dotyczące masy brutto zgłoszenia celnego ZA-2609-9833? | Tak: 17 478 kg w oryginale i 8 194 kg w kopii. Asystent wskazuje oba pliki i mówi, że są ze sobą sprzeczne. |
| Czy świadectwo dopuszczenia PN-2607-5726 jest nadal ważne dzisiaj (23 listopada 2026 r.)? | Dokument podaje ważność do 8 czerwca 2025 r. Asystent podaje datę, wskazuje konflikt ze statusem i pozostawia decyzję Tobie. |

Możesz pytać po niemiecku, angielsku lub francusku. W naszych testach odpowiedź zgadzała się z językiem pytania, niezależnie od języka dokumentu.

## Co zostaje po Twojej stronie

* **Sprawdzenie:** każda odpowiedź wskazuje źródło. Otwórz je i przeczytaj fragment, zanim zaczniesz działać. Jeśli czegoś nie ma w Twoich dokumentach, asystent mówi „nie ma w dokumentach”.
* **Kontrola:** szablon jest wyłączony, dopóki administrator go nie włączy. Wyłączenie usuwa asystentów; Twoje dokumenty zostają.
* **Rozdzielenie:** dokumenty i odpowiedzi są rozdzielone dla każdej organizacji.
* **Decyzja:** asystent wyszukuje i porównuje. Zatwierdzanie, płacenie i ocena pozostają po stronie Twoich specjalistów. Nie udziela porad prawnych.

## Nie testowano ze zbiorem demonstracyjnym

Przygotowania pisma z roszczeniem o szkodę oraz porównania zamówienia, dokumentu dostawy i świadectwa dopuszczenia dla części nie testowano ze zbiorem demonstracyjnym. Asystent nie udziela porad prawnych, nie ponosi odpowiedzialności i nie dopuszcza żadnej części.

To, jak dobrze asystent działa z Twoimi dokumentami, na przykład długimi umowami, pismem odręcznym, pieczątkami lub kopiami słabej jakości, pokaże dopiero pilotaż z własnymi dokumentami. Zobacz [Co potrafi, a czego nie](../what-it-can-and-cannot-do.md).
