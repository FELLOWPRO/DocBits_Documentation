# Company Brain dla nauk przyrodniczych

Samodzielnie znajdź przeterminowane dokumenty dostawców, zastąpione wersje i sprzeczne liczby, zanim zrobi to audytor. Każda odpowiedź pokazuje dokument, jego wersję i status oraz fragment.

<!-- VIDEO: rag/life-sciences/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: 30 fikcyjnych dokumentów dla tej branży. Nazwy firm, numery dokumentów i wartości są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon dla tej branży w **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Bazy wiedzy** (przesyłasz do nich swoje dokumenty):

* Controlled documents (SOP library) (niem. Gelenkte Dokumente (SOP-Bibliothek))
* Regulations and guidelines (with status date) (niem. Regelwerke und Leitlinien (mit Stand))
* Suppliers, quality agreements and certificates (niem. Lieferanten, Qualitätsvereinbarungen und Zertifikate)

**Agenci** (jednego wybierasz w Czacie):

* SOP lookup (niem. SOP-Auskunft)
* Regulatory researcher (niem. Regulatorik-Rechercheur)
* Weekly certificate and deadline report (niem. Wöchentlicher Zertifikats- und Fristenbericht)

Nazwy i opisy pochodzą z szablonu. Są tworzone w języku osoby, która włącza szablon; niemiecka nazwa jest tu podana w nawiasie. Te same nazwy pojawiają się na karcie **Baza wiedzy** i w wyborze agenta w Czacie.

## Przykładowe pytania ze zbioru demonstracyjnego

| Pytanie | Odpowiedź |
| --- | --- |
| Czy raport z audytu AB-2606-5182 jest nadal ważny dzisiaj (23 listopada 2026 r.)? | Nie. Był ważny do 3 lipca 2025 r., choć sam dokument podaje „Status: valid”. |
| Jaki jest obecnie obowiązujący interwał audytów w umowie jakościowej QV-2606-2101? | 33 miesiące według wersji 2. Wersja 1 podawała 25 miesięcy i została zastąpiona. Oba pliki są wymienione jako źródła. |
| Czy są sprzeczne wartości limitu cząstek 0,5 µm we fragmencie wytycznych LL-2609-9744? | Tak: 342 228 na m³ w oryginale i 290 560 na m³ w kopii, z obydwoma źródłami. |

Możesz pytać po niemiecku, angielsku lub francusku. W naszych testach odpowiedź zgadzała się z językiem pytania, niezależnie od języka dokumentu.

## Co zostaje po Twojej stronie

* **Sprawdzenie:** każda odpowiedź wskazuje źródło. Otwórz je i przeczytaj fragment, zanim zaczniesz działać. Jeśli czegoś nie ma w Twoich dokumentach, asystent mówi „nie ma w dokumentach”.
* **Kontrola:** szablon jest wyłączony, dopóki administrator go nie włączy. Wyłączenie usuwa asystentów; Twoje dokumenty zostają.
* **Rozdzielenie:** dokumenty i odpowiedzi są rozdzielone dla każdej organizacji.
* **Decyzja:** asystent wyszukuje i porównuje. Zatwierdzanie, płacenie i ocena pozostają po stronie Twoich specjalistów. Nie udziela porad prawnych.

## Nie testowano ze zbiorem demonstracyjnym

Company Brain jest pomocą w wyszukiwaniu. **Nie jest zwalidowanym systemem GxP** i nie zastępuje ani Twojego systemu zarządzania jakością, ani rejestru terminów. Każda odpowiedź jest wskazówką, którą sprawdzasz z oryginałem. Dane pacjentów i surowe dane z badań nie należą do baz wiedzy. Zbiór demonstracyjny nie zawiera raportów CAPA ani odchyleń, dokumentacji serii ani zapisów szkoleń, dlatego nie wypowiadamy się na ich temat.

To, jak dobrze asystent działa z Twoimi dokumentami, na przykład długimi umowami, pismem odręcznym, pieczątkami lub kopiami słabej jakości, pokaże dopiero pilotaż z własnymi dokumentami. Zobacz [Co potrafi, a czego nie](../what-it-can-and-cannot-do.md).
