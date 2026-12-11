# Company Brain dla elektrotechniki i towarów przemysłowych

Zanim świadectwo trafi do klienta lub zobowiążesz się do wypłaty z gwarancji, jedna odpowiedź pokazuje, która wersja obowiązuje, czy dokument stracił ważność i czy dwie kopie są ze sobą sprzeczne.

<!-- VIDEO: rag/electrical/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: 30 fikcyjnych dokumentów dla tej branży. Nazwy firm, numery dokumentów i wartości są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon dla tej branży w **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Bazy wiedzy** (przesyłasz do nich swoje dokumenty):

* Product documentation and conformity (niem. Produktdokumentation und Konformität)
* Suppliers and certificates (niem. Lieferanten und Zeugnisse)
* Service, spare parts and warranty (niem. Service, Ersatzteile und Gewährleistung)

**Agenci** (jednego wybierasz w Czacie):

* Conformity assistant (niem. Konformitäts-Assistent)
* Invoice checker for industrial goods (niem. Rechnungsprüfer Industriegüter)
* Weekly report: expiring certificates, declarations and contracts (niem. Wochenbericht: ablaufende Zeugnisse, Erklärungen und Verträge)

Nazwy i opisy pochodzą z szablonu. Są tworzone w języku osoby, która włącza szablon; niemiecka nazwa jest tu podana w nawiasie. Te same nazwy pojawiają się na karcie **Baza wiedzy** i w wyborze agenta w Czacie.

## Przykładowe pytania ze zbioru demonstracyjnego

| Pytanie | Odpowiedź |
| --- | --- |
| Czy są sprzeczne wartości wytrzymałości na rozciąganie dla wytopu SZ-2609-7050? | Tak: 399 N/mm² w oryginalnym świadectwie badania i 625 N/mm² w kopii. Oba pliki są wskazane. |
| Czy gwarancja GB-2610-4566 jest nadal ważna dzisiaj (23 listopada 2026 r.)? | Nie. Warunki podają „valid until 07.02.2025”, choć dokument ma adnotację „status: valid”. |
| Jaki czas robocizny obowiązuje obecnie według raportu serwisowego SB-2611-4115? | 2,6 godziny według wersji 2. Wartość 9,1 godziny z wersji 1 już nie obowiązuje. |

Możesz pytać po niemiecku, angielsku lub francusku. W naszych testach odpowiedź zgadzała się z językiem pytania, niezależnie od języka dokumentu.

## Co zostaje po Twojej stronie

* **Sprawdzenie:** każda odpowiedź wskazuje źródło. Otwórz je i przeczytaj fragment, zanim zaczniesz działać. Jeśli czegoś nie ma w Twoich dokumentach, asystent mówi „nie ma w dokumentach”.
* **Kontrola:** szablon jest wyłączony, dopóki administrator go nie włączy. Wyłączenie usuwa asystentów; Twoje dokumenty zostają.
* **Rozdzielenie:** dokumenty i odpowiedzi są rozdzielone dla każdej organizacji.
* **Decyzja:** asystent wyszukuje i porównuje. Zatwierdzanie, płacenie i ocena pozostają po stronie Twoich specjalistów. Nie udziela porad prawnych.

## Nie testowano ze zbiorem demonstracyjnym

Dopasowania faktury do zamówienia nie pokazano na zbiorze demonstracyjnym. Asystent nie zatwierdza zgodności i nie ocenia norm; zatwierdzenie i płatność pozostają po Twojej stronie.

To, jak dobrze asystent działa z Twoimi dokumentami, na przykład długimi umowami, pismem odręcznym, pieczątkami lub kopiami słabej jakości, pokaże dopiero pilotaż z własnymi dokumentami. Zobacz [Co potrafi, a czego nie](../what-it-can-and-cannot-do.md).
