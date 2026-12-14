# Graf wiedzy: co robi i kiedy go włączyć

[Włącz graf wiedzy](choose-the-right-agent/knowledge-graph-expert.md)

**Graf wiedzy** to mapa rzeczy w Twoich dokumentach i tego, jak są ze sobą powiązane. Podczas czytania dokumentu Company Brain może wyodrębnić **encje** (firmy, osoby, umowy, zamówienia, produkty) oraz **powiązania** między nimi, na przykład „dostawca wystawia fakturę” albo „spółka jest poręczycielem umowy”. Gdy zadajesz pytanie, asystent może podążać za tymi powiązaniami i znajdować fragmenty w innych dokumentach, do których zwykłe wyszukiwanie tekstu nie dociera.

Przełącznik nazywa się **Enable Entity-Relationship Extraction** i znajduje się w ustawieniach bazy wiedzy. Ta strona wyjaśnia, co robi, ile kosztuje i jak korzystać z wyniku.

{% hint style="info" %}
Wszystkie przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: fikcyjne firmy, numery umów i osoby. Nie są to dane klientów.
{% endhint %}

## Kiedy pomaga

Warto włączyć graf, gdy Twoje pytania dotyczą **powiązań między dokumentami**:

* Jakie umowy ma dana strona i kto jest za nie poręczycielem?
* Które spółki zależne uczestniczą w porozumieniu?
* Które raporty odwołują się do tego listu przewozowego?

Niewiele daje przy pytaniach o jedną wartość w jednym dokumencie („Jaki jest okres wypowiedzenia w umowie LV-2607-9239?”). Zwykłe wyszukiwanie odpowiada na nie bez grafu, szybciej i mniejszym nakładem. Graf nie jest też raportem: sumy i filtry obejmujące wiele dokumentów („wszystkie otwarte faktury powyżej 10 000 EUR”) nadal pochodzą z pulpitu DocBits.

{% hint style="warning" %}
**Graf kosztuje czas i moc modelu.** Po włączeniu Company Brain wykonuje jedno dodatkowe wywołanie modelu dla każdego odczytywanego fragmentu tekstu. Import dokumentów trwa dłużej i zużywa więcej limitu modelu. Włącz go w bazach wiedzy, w których powiązania mają znaczenie, a nie w każdej.
{% endhint %}

## Dwa przełączniki, dwie osoby

Zanim baza wiedzy zacznie budować graf, muszą być włączone dwa ustawienia:

| Ustawienie | Kto | Gdzie |
| --- | --- | --- |
| **Knowledge graph** (funkcja dla całej organizacji) | Administrator | **Company Brain** → **Ustawienia** → **Organisation** → **Functions**. Domyślnie wyłączona. Zobacz [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md#wlaczanie-company-brain-administrator). |
| **Enable Entity-Relationship Extraction** (dla każdej bazy wiedzy) | Każdy, kto może edytować bazę wiedzy | Baza wiedzy > **ustawienia** (symbol koła zębatego) > **Knowledge Graph** |

Jeśli w ustawieniach bazy wiedzy brakuje sekcji **Knowledge Graph**, funkcja jest wyłączona dla Twojej organizacji albo nie jest dostępny magazyn grafu. Zapytaj administratora.

## Włączanie dla bazy wiedzy

1. Otwórz bazę wiedzy i wybierz jej **ustawienia** (symbol koła zębatego obok kart **Documents** i **Graph**).
2. Otwórz **Knowledge Graph**.
3. Włącz **Enable Entity-Relationship Extraction**.
4. Zapisz.

Po włączeniu pojawiają się dalsze ustawienia:

| Ustawienie | Co robi |
| --- | --- |
| **Find new connection types automatically** | Asystent proponuje także typy powiązań, których nikt wcześniej nie wypisał. Propozycje pozostają ukryte, dopóki ich nie zatwierdzisz. Zobacz [Sprawdzanie typów połączeń](review-connection-types.md). |
| **Additional Extraction Instructions** | Własnymi słowami mówisz asystentowi, czego szukać, do 4000 znaków. Na przykład: „Skup się na stronach umowy, kwotach, terminach wykonania i odpowiedzialności.” Asystent nadal zwraca wynik w stałym formacie, więc Twój tekst nie może zepsuć wyodrębniania. |
| **Relationship Types** | Rodzaje powiązań do wyszukania, na przykład `works_at` lub `issues`. Wpisz je samodzielnie albo poproś asystenta o propozycje. |
| **Sample Text** | Krótki własny tekst do wypróbowania ustawień. **Start Extraction** pokazuje encje i powiązania, które asystent w nim znajduje. Użyj go, aby sprawdzić swoje instrukcje, zanim zaczniesz czytać wiele dokumentów. |

**Wyłączenie** wyodrębniania czyści przykładowy tekst i listę typów relacji. Twoje dodatkowe instrukcje są zachowywane na następny raz.

## Co dzieje się z dokumentami, które już tam są

Ustawienie dotyczy dokumentów odczytywanych **od teraz**. Gdy zmieniasz je w bazie wiedzy, która już zawiera dokumenty, DocBits pyta, czy **przebudować indeks**: odczytuje wszystkie istniejące dokumenty ponownie z nowym ustawieniem. Wybierz **Confirm**, aby zacząć, albo **Cancel**, aby zostawić dokumenty bez zmian. Jeśli anulujesz, możesz rozpocząć przebudowę później z **Data Sources**.

Przebudowa odczytuje każdy dokument ponownie. Przy wielu dokumentach trwa to jakiś czas i zużywa moc modelu tak samo jak pierwszy import.

{% hint style="info" %}
**Strategii indeksowania** z opcjami **Wyszukiwanie RAG** i **Baza wiedzy Wiki** nie można zmienić, gdy baza wiedzy zawiera dokumenty, ponieważ wszystkie dokumenty trzeba by zaindeksować od nowa. Graf wiedzy jest osobnym ustawieniem i oferuje pokazaną wyżej przebudowę.
{% endhint %}

## Korzystanie z wyniku

* **Karta Graph.** Otwórz kartę **Graph** bazy wiedzy, aby zobaczyć encje i ich powiązania na obrazie.
* **Czat.** Wyszukiwanie podąża za powiązaniami automatycznie. Przy pytaniach o relacje wybierz agenta **Ekspert grafu wiedzy**. Wyszukuje encję w grafie, a następnie sprawdza każdą nazwę, numer i datę we fragmentach oryginału. Zobacz [Wybór odpowiedniego agenta](choose-the-right-agent.md).
* **Przegląd.** Sprawdzaj proponowane typy powiązań i źródła powiązań zgodnie z opisem w [Sprawdzanie typów połączeń](review-connection-types.md) i [Wybór, skąd pochodzi połączenie](set-connection-source.md).

## Nie myl z grafem Wiki

**Wiki** bazy wiedzy ma własny obraz pokazujący, które strony Wiki odwołują się do siebie. To mapa odnośników między stronami. Graf wiedzy opisany na tej stronie pokazuje encje i powiązania, które asystent **znalazł w Twoich dokumentach**. Jedno nie zależy od drugiego.

## Ograniczenia

* Graf jest tak dobry, jak wyodrębnianie. Asystent może pominąć powiązanie albo nazwać encję inaczej w dwóch dokumentach. Zawsze sprawdź fragment źródłowy, zanim zaufasz powiązaniu.
* Bez grafu **Ekspert grafu wiedzy** przechodzi do wyszukiwania tekstowego i mówi o tym.
* Graf nie udziela porad prawnych i nie podejmuje decyzji dotyczących zatwierdzeń, płatności ani zgodności.

## Typowe pytania

| Pytanie | Odpowiedź |
| --- | --- |
| Nie widzę **Knowledge Graph** w ustawieniach. | Funkcja **Knowledge graph** jest wyłączona dla Twojej organizacji albo nie jest dostępny magazyn grafu. Zapytaj administratora. |
| Funkcja jest włączona, ale karta Graph jest pusta. | Ustawienie dotyczy dokumentów odczytywanych od teraz. Prześlij nowe dokumenty albo zaakceptuj przebudowę dla istniejących. Poczekaj, aż status dokumentów będzie **Completed**. |
| Dlaczego import jest teraz wolniejszy? | Asystent wykonuje dodatkowe wywołanie modelu dla każdego fragmentu tekstu. Wyłącz wyodrębnianie w bazach wiedzy, w których nie potrzebujesz powiązań. |
| Czy mogę później zmienić **Wyszukiwanie RAG** lub **Baza wiedzy Wiki**? | Nie, gdy baza wiedzy zawiera dokumenty. Utwórz nową bazę wiedzy albo najpierw opróżnij istniejącą. |
| Czy graf zastępuje pulpit? | Nie. Sumy i filtry obejmujące wiele dokumentów pochodzą z pulpitu DocBits. |

Zobacz też [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) oraz [Modele, ograniczenia i słownik pojęć](models-limits-glossary.md).
