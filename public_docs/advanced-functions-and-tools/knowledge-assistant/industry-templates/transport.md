# Company Brain dla transportu, cła i części lotniczych

Gdy wpływa roszczenie z tytułu szkody lub kontrola, szybko zbierasz dokumenty dotyczące przesyłki, nawet ze skanu, i widzisz różnice między dokumentami, zanim utracone zostaną dowody.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demonstracja z wymyślonymi danymi · Angielski · 1:32 min · Full HD_

[Film z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Pobierz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: 30 fikcyjnych dokumentów dla tej branży. Nazwy firm, numery dokumentów i wartości są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon dla tej branży w **Company Brain** → **Settings** → **Industry templates**. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Bazy wiedzy** (przesyłasz do nich swoje dokumenty):

* Frachtverträge und Schadensfälle
* Zoll und Gefahrgut
* Luftfahrt: Teile und Freigaben

**Asystenci** (jednego wybierasz w Chat):

* Frachtschaden-Assistent CMR
* Nachweis-Wächter
* Teile-Herkunftsprüfer

Nazwy i opisy pochodzą z szablonu i są obecnie po niemiecku. Te same nazwy pojawiają się w **Knowledge Base** i w wyborze agenta w Chat.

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
