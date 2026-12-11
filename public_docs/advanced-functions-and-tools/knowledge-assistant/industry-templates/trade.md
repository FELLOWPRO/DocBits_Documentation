# Company Brain dla handlu i hurtu

Zanim zatwierdzisz fakturę, zgłosisz reklamację dostawy lub odnowisz umowę, uzgodniony warunek masz przed oczami razem z miejscem w dokumencie.

<!-- VIDEO: rag/trade/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: 30 fikcyjnych dokumentów dla tej branży. Nazwy firm, numery dokumentów i wartości są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon dla tej branży w **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Bazy wiedzy** (przesyłasz do nich swoje dokumenty):

* Supplier contracts and terms (niem. Lieferantenverträge und Konditionen)
* Article and product documentation (niem. Artikel- und Produktdokumentation)
* Supplier compliance and certificates (niem. Lieferanten-Compliance und Zertifikate)

**Agenci** (jednego wybierasz w Czacie):

* Terms checker (niem. Konditionen-Prüfer)
* Complaints assistant (niem. Reklamations-Assistent)
* Weekly deadline report (niem. Wöchentlicher Fristenbericht)

Nazwy i opisy pochodzą z szablonu. Są tworzone w języku osoby, która włącza szablon; niemiecka nazwa jest tu podana w nawiasie. Te same nazwy pojawiają się na karcie **Baza wiedzy** i w wyborze agenta w Czacie.

## Przykładowe pytania ze zbioru demonstracyjnego

| Pytanie | Odpowiedź |
| --- | --- |
| Podaj termin płatności i okres wypowiedzenia umowy dostaw LV-2607-9239. | 16 dni i 11 miesięcy. Źródło: zeskanowana umowa. |
| Czy są sprzeczne stwierdzenia dotyczące jednostki opakowania artykułu AR-2605-3582? | Tak: 123 sztuki w oryginale i 84 sztuki w kopii. Oba pliki są wskazane. |
| Czy zapis reklamacji RK-2604-5870 jest nadal ważny dzisiaj (23 listopada 2026 r.)? | Nie. Jest ważny do 9 maja 2025 r., z uwagą, że dokument nadal podaje „status: valid”. |

Możesz pytać po niemiecku, angielsku lub francusku. W naszych testach odpowiedź zgadzała się z językiem pytania, niezależnie od języka dokumentu.

## Co zostaje po Twojej stronie

* **Sprawdzenie:** każda odpowiedź wskazuje źródło. Otwórz je i przeczytaj fragment, zanim zaczniesz działać. Jeśli czegoś nie ma w Twoich dokumentach, asystent mówi „nie ma w dokumentach”.
* **Kontrola:** szablon jest wyłączony, dopóki administrator go nie włączy. Wyłączenie usuwa asystentów; Twoje dokumenty zostają.
* **Rozdzielenie:** dokumenty i odpowiedzi są rozdzielone dla każdej organizacji.
* **Decyzja:** asystent wyszukuje i porównuje. Zatwierdzanie, płacenie i ocena pozostają po stronie Twoich specjalistów. Nie udziela porad prawnych.

## Nie testowano ze zbiorem demonstracyjnym

Sprawdzenia faktury względem umowy ramowej i przygotowania reklamacji nie testowano ze zbiorem demonstracyjnym, który nie zawiera faktur. Asystent niczego nie płaci, nie wypowiada ani nie wysyła.

To, jak dobrze asystent działa z Twoimi dokumentami, na przykład długimi umowami, pismem odręcznym, pieczątkami lub kopiami słabej jakości, pokaże dopiero pilotaż z własnymi dokumentami. Zobacz [Co potrafi, a czego nie](../what-it-can-and-cannot-do.md).
