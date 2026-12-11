# Konfiguracja bazy wiedzy

Tworząc bazę wiedzy, decydujesz, jak DocBits odczytuje Twoje dokumenty. Ta strona wyjaśnia każdy wybór na przykładzie, aby za pierwszym razem wybór był właściwy. Niektórych wyborów nie można zmienić, gdy baza wiedzy zawiera już dokumenty.

{% hint style="info" %}
W oknie **Utwórz bazę wiedzy** najpierw widzisz tylko nazwę. Otwórz wiersz **Advanced**, aby zobaczyć typ, indeksowanie, opis, fragmentację i pozostałe ustawienia opisane poniżej. Ustawienia istniejącej bazy wiedzy otwierasz symbolem koła zębatego obok karty **Documents**.
{% endhint %}

## Krok 1: Wybierz typ

| Typ | Wybierz go, gdy | Przykład |
| --- | --- | --- |
| **Oparte na dokumentach** | Masz pliki, które ludzie czytają: umowy, polityki, instrukcje, dokumenty dostawy. | Folder umów z dostawcami. Pytasz „Jaki jest okres wypowiedzenia w umowie z dostawcą X?”, a odpowiedź wskazuje umowę. |
| **FAQ Pytania i odpowiedzi** | Masz już listę pytań ze stałymi odpowiedziami. | Lista Twojego zespołu wsparcia „Jak zresetować hasło?” z zatwierdzoną odpowiedzią. |

* **Oparte na dokumentach** odczytuje całe pliki i dzieli je na fragmenty. To właściwy wybór dla większości baz wiedzy.
* **FAQ Pytania i odpowiedzi** służy do uporządkowanych list pytań i odpowiedzi, nie do zwykłych dokumentów. Baza wiedzy FAQ ma własne **FAQ Settings** i nie oferuje poniższych ustawień indeksowania, fragmentacji, zaawansowanych i grafu.

{% hint style="warning" %}
Typu nie można zmienić, gdy baza wiedzy zawiera treść.
{% endhint %}

## Krok 2: Wybierz sposób indeksowania dokumentów

| Indeksowanie | Co robi | Wybierz je, gdy |
| --- | --- | --- |
| **Wyszukiwanie RAG** | Dzieli każdy dokument na fragmenty i umożliwia ich przeszukiwanie według znaczenia i słów kluczowych. | Chcesz precyzyjnych odpowiedzi z konkretnych fragmentów: „Co mówi klauzula 7?” |
| **Baza wiedzy Wiki** | Buduje powiązane strony podsumowań z Twoich dokumentów za pomocą modelu językowego. | Chcesz przeglądu i powiązań między tematami: „Jakie produkty dostarcza ten dostawca?” |

Możesz włączyć oba.

{% hint style="warning" %}
Indeksowanie można zmienić tylko wtedy, gdy baza wiedzy jest pusta. Jeśli najpierw dodasz dokumenty, musisz ją opróżnić, aby to zmienić.
{% endhint %}

## Krok 3: Opisz bazę wiedzy

**Opis bazy wiedzy** (do 200 znaków) mówi ludziom i agentom, co jest w środku. Agenci czytają go, aby zdecydować, czy pytanie należy do tej bazy wiedzy, więc dobry opis kieruje właściwe pytania we właściwe miejsce.

Dobry opis wymienia:

* temat („Umowy z dostawcami 2023 do 2026”),
* rodzaj dokumentów („podpisane umowy PDF i aneksy”),
* do czego baza nie służy („bez faktur, te są w bazie wiedzy Faktury”).

**Opis wygenerowany przez AI:** prześlij dokumenty, poczekaj na zakończenie ich podsumowań, a następnie użyj **Generate AI description**. DocBits pisze opis na podstawie dokumentów. Nigdy nie nadpisuje Twojego tekstu; użyj **Use as description**, aby skopiować go do pola opisu (zostanie skrócony do 200 znaków), a następnie zapisz. Karta wymienia też tematy i typowe pytania oraz pokazuje, kiedy opis wygenerowano i z ilu dokumentów.

{% hint style="info" %}
Generowanie wymaga sub-organizacji. Jeśli pracujesz w organizacji nadrzędnej, najpierw wybierz sub-organizację. W organizacji nadrzędnej nic nie można tworzyć ani przesyłać.
{% endhint %}

## Krok 4: Wybierz rodzaj dokumentu (fragmentacja)

DocBits dzieli każdy dokument na fragmenty. Fragmenty zbyt małe tracą kontekst; zbyt duże sprawiają, że odpowiedzi są niejasne. Przyciski **Document kind** wypełniają rozsądne wartości dla najczęstszych przypadków. Każdą wartość możesz potem nadal zmienić.

| Rodzaj dokumentu | Sposób dzielenia | Wybierz dla |
| --- | --- | --- |
| **Standard** | Wybiera strategię dla każdego dokumentu. Małe fragmenty zwracają otaczającą sekcję. | Dokumenty mieszane. Zacznij tutaj, jeśli nie masz pewności. |
| **Scans** | Dzieli według zdań z większym nakładaniem, ponieważ tekst odczytany ze skanów nie ma nagłówków. | Zeskanowane listy, faksy, sfotografowane strony. |
| **Long reports** | Dzieli na nagłówkach na większe fragmenty i zwraca otaczającą sekcję. | Raporty roczne, raporty z audytów, instrukcje z rozdziałami. |
| **Tables / Excel** | Utrzymuje tabele razem, bez nakładania. Podsumowania podają arkusz i każdą kolumnę. | Cenniki, listy magazynowe, arkusze kalkulacyjne. |
| **Contracts** | Dzieli na klauzulach i nagłówkach z nakładaniem, aby klauzula zachowała kontekst. Niemiecki i angielski. | Umowy, regulaminy, umowy ramowe. |
| **Custom** | Pokazywany automatycznie, gdy Twoje wartości nie pasują do żadnego wzorca. DocBits wskazuje najbliższy wzorzec. | Wszystko, co zostało dostrojone ręcznie. |

W **Ustawienia fragmentacji** (Chunking Settings) możesz też ustawić rozmiar fragmentu, nakładanie między fragmentami, fragmentację nadrzędny-podrzędny i wskazówki językowe. **Preview chunking** pozwala wkleić przykładowy tekst i zobaczyć, jak zostałby podzielony, bez przesyłania dokumentu.

{% hint style="warning" %}
Po zapisaniu ustawień fragmentacji sprawdź swoje wartości. We wcześniejszych testach zapisanie rozmiaru sekcji nie zawsze odnosiło skutek.
{% endhint %}

## Krok 5: Ustawienia zaawansowane

Wszystkie są opcjonalne. Zmieniają czas, jaki zajmuje przetworzenie dokumentu.

| Ustawienie | Co robi | Przykład |
| --- | --- | --- |
| **AI Question Generation** | Podczas odczytu dokumentu tworzy powiązane pytania dla każdego fragmentu. Pomaga to wyszukiwaniu znaleźć fragment, gdy ktoś pyta innymi słowami. Przetwarzanie trwa dłużej. Możesz ustawić model, liczbę pytań (od 1 do 10) i instrukcje. | Instrukcja: „Pisz pytania tak, jak zadałby je kupiec w dziale zakupów.” |
| **Automatic Tagging** | Po odczycie wybiera pasujące tagi spośród utworzonych już przez Ciebie. Nigdy nie tworzy ani nie usuwa tagów i kosztuje jedno dodatkowe wywołanie modelu. Możesz ograniczyć liczbę tagów na dokument i pomijać dokumenty, które już mają tagi. | Tagi „Umowa”, „Faktura”, „Oferta” są przypisywane automatycznie. |
| **Auto-generate knowledge base description** | Aktualizuje opis po dodaniu, usunięciu lub ponownym podsumowaniu dokumentów. | Baza wiedzy, która rośnie co tydzień. |
| **Table Metadata Instructions** | Dodaje kontekst biznesowy do podsumowań plików CSV i Excel. | „To jest cennik. Kwoty są w EUR i za 100 sztuk.” |

## Krok 6: Graf wiedzy

**Knowledge Graph** to osobne ustawienie. Pojawia się w sekcji **Indeksowanie i parsowanie** tylko wtedy, gdy administrator włączył dla organizacji funkcję **Knowledge graph**, a Ty pracujesz w sub-organizacji. Włącz **Enable Entity-Relationship Extraction**, a DocBits odczyta tekst i znajdzie w nim rzeczy (encje, takie jak firmy, osoby czy produkty) oraz to, jak są ze sobą powiązane (relacje).

Przykład: ze zdania „Müller GmbH dostarcza pompę P-200 do zakładu w Hamburgu” graf zachowuje *Müller GmbH*, *pompę P-200* i *Hamburg* jako encje, z relacjami „dostarcza” i „znajduje się w”.

Możesz wpisać typy relacji do wyszukania, dodać instrukcje, na przykład „skup się na stronach umowy, kwotach i datach”, i przetestować wyodrębnianie na przykładowym tekście, zanim zaczniesz z niego korzystać.

{% hint style="info" %}
To nie to samo co graf odnośników wewnątrz Wiki. Graf Wiki pokazuje odwołania między stronami Wiki. Knowledge Graph pokazuje encje i relacje wyodrębnione z Twojego tekstu. Wynik jest wyświetlany w [Knowledge Graph Explorer](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-pl.png" alt="Karta Baza wiedzy z przyciskiem Utwórz bazę wiedzy, informacją o bazach wiedzy dla całej organizacji i kartami baz wiedzy z liczbą dokumentów"><figcaption><p>Karta Baza wiedzy.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-pl.png" alt="Okno Utwórz bazę wiedzy, Informacje podstawowe, z nazwą, typem Oparte na dokumentach lub FAQ Pytania i odpowiedzi, strategią indeksowania Wyszukiwanie RAG lub Baza wiedzy Wiki oraz opisem"><figcaption><p>Okno „Utwórz bazę wiedzy”.</p></figcaption></figure>

## Dalsze kroki

* [Czym jest baza wiedzy DocBits?](what-is-the-knowledge-base.md)
* [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md)
* [Wybór odpowiedniego agenta](choose-the-right-agent.md)
