# Graf wiedzy: co robi i kiedy go włączyć

**Graf wiedzy** to mapa elementów występujących w Twoich dokumentach i powiązań między nimi. Podczas czytania dokumentu Company Brain może wyodrębnić **encje** (firmy, osoby, umowy, zamówienia, produkty) oraz **połączenia** między nimi, na przykład „dostawca wystawia fakturę” lub „firma jest poręczycielem umowy”. Gdy zadajesz pytanie, asystent może podążać za tymi połączeniami i znajdować powiązane fragmenty w innych dokumentach, do których zwykłe wyszukiwanie tekstowe by nie dotarło.

Przełącznik nazywa się **Włącz ekstrakcję relacji encji** i znajduje się w ustawieniach bazy wiedzy. Ta strona wyjaśnia, co on robi, ile kosztuje i jak korzystać z wyniku.

{% hint style="info" %}
Wszystkie przykłady na tej stronie wykorzystują **zmyślone dane demonstracyjne**: fikcyjne firmy, numery umów i osoby. To nie są dane klientów.
{% endhint %}

## Kiedy to pomaga

Warto włączyć graf, gdy Twoje pytania dotyczą **powiązań między dokumentami**:

* Jakie umowy ma dana strona i kto jest za nie poręczycielem?
* Które spółki zależne uczestniczą w porozumieniu?
* Które raporty odwołują się do tego listu przewozowego?

Graf niewiele daje przy pytaniach o jedną wartość w jednym dokumencie („Jaki jest okres wypowiedzenia w umowie LV-2607-9239?”). Zwykłe wyszukiwanie odpowiada na nie bez grafu, szybciej i mniejszym nakładem pracy. Graf nie jest też raportem: sumy i filtry dla wielu dokumentów („wszystkie otwarte faktury powyżej 10 000 EUR”) nadal pochodzą z pulpitu DocBits.

{% hint style="warning" %}
**Graf kosztuje czas i moc modelu.** Po włączeniu Company Brain wykonuje jedno dodatkowe wywołanie modelu dla każdego czytanego fragmentu tekstu. Import dokumentów trwa dłużej i zużywa więcej Twojego limitu modelu. Włącz graf dla baz wiedzy, w których powiązania mają znaczenie, a nie dla każdej bazy wiedzy.
{% endhint %}

## Dwa przełączniki, dwie osoby

Aby baza wiedzy budowała graf, muszą być włączone dwa ustawienia:

| Ustawienie | Kto | Gdzie |
| --- | --- | --- |
| **Knowledge graph** (funkcja dla całej organizacji) | Administrator | **Settings** → **Module** → **Document Integration**, karta **Company Brain**, **Functions**. Domyślnie wyłączona. Zobacz [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md#wlaczanie-company-brain-administrator). |
| **Włącz ekstrakcję relacji encji** (dla każdej bazy wiedzy) | Każdy, kto może edytować bazę wiedzy | Baza wiedzy > **ustawienia** (symbol koła zębatego) > **Knowledge Graph** |

Jeśli w ustawieniach bazy wiedzy brakuje sekcji **Knowledge Graph**, funkcja jest wyłączona dla Twojej organizacji albo nie jest dostępny magazyn grafu. Zapytaj administratora.

## Włączanie dla bazy wiedzy

1. Otwórz bazę wiedzy i wybierz jej **ustawienia** (symbol koła zębatego obok kart **Documents** i **Graph**).
2. Otwórz **Knowledge Graph**.
3. Włącz **Włącz ekstrakcję relacji encji**.
4. Zapisz.

Po włączeniu pojawiają się dalsze ustawienia:

| Ustawienie | Co robi |
| --- | --- |
| **Find new connection types automatically** | Asystent proponuje także typy połączeń, których nikt wcześniej nie wymienił. Propozycje pozostają ukryte, dopóki ich nie zatwierdzisz. Zobacz [Sprawdzanie typów połączeń](review-connection-types.md). |
| **Dodatkowe instrukcje ekstrakcji** | Własnymi słowami powiedz asystentowi, czego ma szukać, do 4000 znaków. Na przykład: „Skup się na stronach umowy, kwotach, terminach realizacji i zobowiązaniach.” Asystent nadal zwraca wynik w stałym formacie, więc Twój tekst nie może zepsuć ekstrakcji. |
| **Typy relacji** | Rodzaje połączeń, których należy szukać, na przykład `works_at` lub `issues`. Wpisz je sam albo pozwól asystentowi coś zaproponować. |
| **Przykładowy tekst** | Krótki własny tekst do wypróbowania ustawień. **Rozpocznij ekstrakcję** pokazuje encje i połączenia, które asystent w nim znajdzie. Użyj go, by sprawdzić swoje instrukcje, zanim zaczniesz czytać wiele dokumentów. |

Po **wyłączeniu** ekstrakcji przykładowy tekst i lista typów relacji są usuwane. Dodatkowe instrukcje zostają zachowane na następny raz.

## Co dzieje się z dokumentami, które już istnieją

Ustawienie dotyczy dokumentów odczytywanych **od teraz**. Gdy zmieniasz je w bazie wiedzy, która już zawiera dokumenty, DocBits pyta, czy **odbudować indeks**: wszystkie istniejące dokumenty są wtedy czytane ponownie z nowym ustawieniem. Wybierz **Confirm**, aby rozpocząć, lub **Cancel**, aby zostawić dokumenty bez zmian. Jeśli anulujesz, możesz później uruchomić odbudowę z poziomu **Data Sources**.

Odbudowa czyta każdy dokument ponownie. Przy wielu dokumentach trwa to jakiś czas i zużywa moc modelu tak samo jak pierwszy import.

{% hint style="info" %}
**Strategii indeksowania** (**Strategia indeksowania**) z opcjami **Wyszukiwanie RAG** i **Baza wiedzy Wiki** nie można zmienić, gdy baza wiedzy zawiera już dokumenty, ponieważ wszystkie dokumenty trzeba by zaindeksować od nowa. Graf wiedzy to osobne ustawienie i oferuje odbudowę opisaną powyżej.
{% endhint %}

## Korzystanie z wyniku

* **Karta Graph.** Otwórz kartę **Graph** bazy wiedzy, aby zobaczyć encje i ich połączenia w formie obrazu.
* **Czat.** Wyszukiwanie automatycznie podąża za połączeniami. W pytaniach o powiązania wybierz agenta **Knowledge Graph Expert**. Wyszukuje on encję w grafie, a następnie sprawdza każdą nazwę, numer i datę w oryginalnych fragmentach. Zobacz [Wybór odpowiedniego agenta](choose-the-right-agent.md).
* **Sprawdzanie.** Sprawdzaj proponowane typy połączeń i źródła połączeń zgodnie z opisem w [Sprawdzanie typów połączeń](review-connection-types.md) i [Wybór, skąd pochodzi połączenie](set-connection-source.md).

## Nie myl z grafem Wiki

**Wiki** bazy wiedzy ma własny obraz, który pokazuje, które strony Wiki odwołują się do siebie nawzajem. To mapa odnośników między stronami. Graf wiedzy z tej strony pokazuje encje i połączenia, które asystent **znalazł w Twoich dokumentach**. Oba nie zależą od siebie.

## Ograniczenia

* Graf jest tak dobry, jak ekstrakcja. Asystent może pominąć połączenie albo nazwać encję inaczej w dwóch dokumentach. Zawsze sprawdź fragment źródłowy, zanim zaufasz połączeniu.
* Bez grafu **Knowledge Graph Expert** wraca do wyszukiwania tekstowego i mówi o tym.
* Graf nie udziela porad prawnych i nie podejmuje decyzji o zatwierdzeniu, płatności ani zgodności.

## Typowe pytania

| Pytanie | Odpowiedź |
| --- | --- |
| Nie widzę **Knowledge Graph** w ustawieniach. | Funkcja **Knowledge graph** jest wyłączona dla Twojej organizacji albo nie jest dostępny magazyn grafu. Zapytaj administratora. |
| Włączyłem to, ale karta Graph jest pusta. | Ustawienie dotyczy dokumentów odczytywanych od teraz. Prześlij nowe dokumenty albo zaakceptuj odbudowę dla istniejących. Poczekaj, aż status dokumentów to **Completed**. |
| Dlaczego import jest teraz wolniejszy? | Asystent wykonuje dodatkowe wywołanie modelu dla każdego fragmentu tekstu. Wyłącz ekstrakcję w bazach wiedzy, w których nie potrzebujesz połączeń. |
| Czy mogę później zmienić **Wyszukiwanie RAG** lub **Baza wiedzy Wiki**? | Nie, gdy baza wiedzy zawiera już dokumenty. Utwórz nową bazę wiedzy albo najpierw opróżnij istniejącą. |
| Czy graf zastępuje pulpit? | Nie. Sumy i filtry dla wielu dokumentów pochodzą z pulpitu DocBits. |

Zobacz także [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) oraz [Modele, ograniczenia i słownik pojęć](models-limits-glossary.md).
