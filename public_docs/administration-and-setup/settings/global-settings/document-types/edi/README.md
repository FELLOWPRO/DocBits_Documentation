# Dokumenty elektroniczne i konfiguracja EDI

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Samouczek e-faktur DocBits: przetwarzanie XRechnung / ZUGFeRD (Factur-X), walidacja danych i automatyzacja przepływów pracy
{% endembed %}

Dokumenty elektroniczne, takie jak XRechnung, ZUGFeRD/Factur-X, CFDI czy FatturaPA, przychodzą jako XML lub hybrydowy plik PDF. DocBits odczytuje plik, wyodrębnia dane faktury i tworzy z nich czytelny plik PDF. W ustawieniach **E-Doc** znajdują się reguły dla każdego formatu używanego w Twojej organizacji.

**Kiedy potrzebujesz tej strony?** W większości przypadków reguły domyślne wystarczają i nie trzeba niczego zmieniać. Otwórz administrację E-Doc, gdy pole jest odczytywane z niewłaściwego miejsca, typ dokumentu, taki jak nota kredytowa, nie jest rozpoznawany albo klient potrzebuje zmiany układu w czytelnym pliku PDF. Zmiana reguł to zadanie dla administratorów, którzy znają dany format XML. Strony E-Doc pokazują **Nowy**, **Resetuj wszystko do domyślnych** i **Usuń** tylko administratorom; pozostałe akcje są widoczne dla każdego użytkownika, który może otworzyć stronę, dlatego ogranicz dostęp do strony do osób, które powinny zmieniać reguły.

{% hint style="warning" %}
**Wpływ na dokumenty produkcyjne:** Aktywna wersja reguły obowiązuje dla wszystkich nowych dokumentów elektronicznych tego formatu w Twojej organizacji. Najpierw przetestuj zmiany na wersji roboczej z przykładowym dokumentem i aktywuj wersję roboczą dopiero, gdy wynik jest poprawny. Dokumenty już przetworzone nie są zmieniane po aktywacji nowej wersji.
{% endhint %}

## Otwieranie administracji E-Doc

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Wybierz typ dokumentu, na przykład **Faktura**, i otwórz **E-dokument** w stopce jego karty. Link pojawia się tylko dla typów dokumentów, które obsługują dokumenty elektroniczne.

Formaty są pogrupowane według krajów. Każdy kraj pokazuje swoją flagę, nazwę i liczbę zawartych formatów.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-pl.png" alt="Administracja E-Doc z formatami pogrupowanymi według krajów, każdy kraj z flagą, nazwą i liczbą formatów"><figcaption><p>Formaty są pogrupowane według krajów i początkowo zwinięte.</p></figcaption></figure>

Wybierz kraj, aby otworzyć jego formaty. W ramach kraju najnowsza wersja znajduje się na początku. Formaty łączone, takie jak Factur-X / ZUGFeRD, znajdują się pod Niemcami. Pole wyszukiwania przeszukuje jednocześnie nazwy formatów i krajów; DocBits zapamiętuje Twoje wyszukiwanie dla każdego użytkownika i typu dokumentu.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-pl.png" alt="Niemcy otwarte w administracji E-Doc, z niemieckimi formatami i ich liczbą kroków"><figcaption><p>Otwórz kraj, aby zobaczyć jego formaty.</p></figcaption></figure>

## Formaty i ich kroki

Każdy format pokazuje swoje kroki jako trzy karty połączone strzałkami, w kolejności, w jakiej DocBits je wykonuje:

| Krok | Co robi |
| --- | --- |
| **Transformacja** | Mapuje przychodzący XML na XML DocBits. |
| **Ścieżki ekstrakcji** | Określa, jakie wartości DocBits pobiera z przekształconego XML. |
| **Podgląd** | Określa układ czytelnego pliku PDF, który generuje DocBits. |

Pozostałe atrybuty formatu, na przykład Structure Descriptor formatów EDI, są wymienione pod kartami. Każda karta pokazuje, czy krok jest **domyślny** (**Default**), czy **niestandardowy** (**Custom**), jego typ (XSLT lub JSON), numer wersji i datę. Kraj i format pokazują plakietkę **custom** z liczbą zawartych w nich kroków niestandardowych.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-pl.png" alt="Rozwinięty format w administracji E-Doc z kartami Transformacja, Ścieżki ekstrakcji i Podgląd połączonymi strzałkami"><figcaption><p>Trzy kroki formatu: Transformacja, Ścieżki ekstrakcji i Podgląd.</p></figcaption></figure>

Wybierz kartę, aby otworzyć ten krok. Menu trzech kropek na karcie oferuje następujące akcje:

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-pl.png" alt="Menu trzech kropek karty Transformacja formatu EDI z akcją Dostosuj"><figcaption><p>Menu trzech kropek kroku domyślnego oferuje <strong>Dostosuj</strong>.</p></figcaption></figure>

| Akcja | Kiedy | Co robi |
| --- | --- | --- |
| **Dostosuj** (Customize) | Krok domyślny | Tworzy własną kopię kroku dla Twojej organizacji (wersja 1 Twojego kroku niestandardowego) i ją otwiera. Wersja domyślna pozostaje bez zmian. |
| **Redagować** (Edit) | Krok niestandardowy | Otwiera krok. |
| **Reset to default** | Krok niestandardowy | Usuwa Twój krok niestandardowy wraz z **wszystkimi jego wersjami**, dzięki czemu znów obowiązuje wersja domyślna. Nie można tego cofnąć. |
| **Delete** | Widok administratora | Usuwa krok niestandardowy ze wszystkimi jego wersjami. Kroku domyślnego nie można usunąć. Nie można tego cofnąć. |

Nad kartami **Nowy** dodaje dodatkowy atrybut formatu, a **Resetuj wszystko do domyślnych** (widoczne tylko wtedy, gdy istnieją kroki niestandardowe) usuwa wszystkie kroki niestandardowe formatu ze wszystkimi ich wersjami. Interfejs pokazuje **Nowy**, **Resetuj wszystko do domyślnych** i **Usuń** tylko administratorom.

## Edytowanie kroku

Strona szczegółów ma tę samą strukturę dla wszystkich trzech kroków:

* Nagłówek pokazuje format i rozwijaną listę z jego wersjami, w tym status każdej wersji. Z rozwijanej listy możesz aktywować, edytować lub usunąć wersję.
* **Kreator**, **Kod** i **Przepływ** przełączają między edytorem wizualnym, podstawowym arkuszem stylów lub plikiem JSON oraz wynikiem potoku.
* **Dokument przykładowy** oferuje najnowsze dokumenty tego formatu; możesz też wkleić identyfikator lub adres URL dokumentu.
* **Uruchom wszystkie kroki** wykonuje transformację, ekstrakcję i podgląd dla dokumentu przykładowego za jednym razem. Uruchomienie jest ograniczone do 5 MB na wartość i 20 uruchomień na minutę dla Twojej organizacji; jeśli DocBits zgłasza zbyt wiele żądań, poczekaj chwilę.
* **Zapisz** (lub **Ctrl + S**) zapisuje wersję roboczą. Zapis jest wyłączony, dopóki XML (XSLT) lub JSON jest nieprawidłowy, dzięki czemu błędy są wychwytywane przed zapisaniem.
* Jeśli opuścisz krok z niezapisanymi zmianami, DocBits zapyta, czy anulować, odrzucić, czy zapisać zmiany.

Edycja aktywnej lub już używanej wersji jej nie zmienia: DocBits tworzy kopię roboczą i ją otwiera. Krok domyślny nigdy nie jest zmieniany: pierwsza edycja tworzy własną kopię dla Twojej organizacji. Nieużywana wersja robocza jest edytowana bezpośrednio. Krok napisany ręcznie otwiera się na karcie **Kreator** z banerem, który proponuje przekonwertowanie go na kreator; konwersja tworzy nową wersję, a oryginał pozostaje dostępny.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-pl.png" alt="Karta Kreator kroku Podgląd formatu EDI z komunikatem Ten krok nie jest jeszcze szablonem kreatora i przyciskami Pokaż kod oraz Utwórz nową wersję i przekształć"><figcaption><p>Krok napisany ręcznie proponuje przekonwertowanie go na szablon kreatora.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-pl.png" alt="Rozwijana lista wersji transformacji EDI otwarta w nagłówku z wersjami v4 Aktywny, v3 Zatwierdzony i v2 Zatwierdzony wraz z datami, znacznikami wyboru do aktywacji i ołówkami do edycji"><figcaption><p>Rozwijana lista wersji pokazuje każdą wersję ze statusem i oferuje aktywację oraz edycję.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-pl.png" alt="Strona szczegółów transformacji z rozwijaną listą wersji, kartami Kreator, Kod i Przepływ, selektorem dokumentu przykładowego i arkuszem stylów w edytorze kodu"><figcaption><p>Strona szczegółów: rozwijana lista wersji w nagłówku, karty Kreator, Kod i Przepływ, dokument przykładowy i sam krok.</p></figcaption></figure>

### Transformacja

**Kreator** pokazuje źródłowy XML po lewej, mapowanie na środku i wynikowy XML po prawej. Wybierz element w drzewie źródłowym i przeciągnij go na pole albo dodaj stałą wartość tekstową.

Pole może składać się z kilku części, a każda część może mieć warunek: **istnieje**, **brak**, **równe**, **nierówne** lub dowolne wyrażenie XPath, połączone za pomocą **wszystkie** lub **dowolne**. Rozmiar trzech paneli można zmieniać, a obszar wyników ma listę **Pola** i widok **XML**.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-pl.png" alt="Karta Kreator transformacji EDI z drzewem XML źródłowego po lewej, mapowaniem z warunkami na środku i wynikiem z widokami Pola i XML po prawej; nie wybrano jeszcze dokumentu przykładowego"><figcaption><p>Kreator transformacji: XML źródłowy, mapowanie z warunkami i wynik.</p></figcaption></figure>

### Ścieżki ekstrakcji

Kreator ścieżek ekstrakcji pokazuje XML DocBits po lewej, pola na środku i ścieżkę używaną przez każde pole po prawej. Wybierz pole i ustaw jego ścieżkę; istniejące wpisy, w tym starsze wpisy płaskie, nadal działają.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-pl.png" alt="Kreator ścieżek ekstrakcji z drzewem XML DocBits po lewej, listą pól na środku i XPath każdego pola po prawej"><figcaption><p>Kreator ścieżek ekstrakcji: XML DocBits, pola i ich ścieżki.</p></figcaption></figure>

### Podgląd

Kreator podglądu układa PDF za pomocą bloków przeciąganych myszą i pokazuje obok wynik. Rozmiar strony, marginesy, rozmiar czcionki, kolory i odstępy bloków ustawia się dla całego dokumentu i obowiązują one każdy blok.

### Przepływ

**Przepływ** pokazuje cały potok dla wybranego dokumentu przykładowego: co wyprodukowała transformacja, jakie wartości znalazły ścieżki ekstrakcji i jak podgląd je prezentuje. Użyj tego, aby sprawdzić zmianę od początku do końca bez opuszczania strony.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-pl.png" alt="Karta Przepływ transformacji EDI z potokiem XML źródłowy, Transformacja, XML DocBits, Ścieżki ekstrakcji z polami i tabelami oraz Podgląd z dokumentem podglądu; obszar szczegółów prosi o wybranie dokumentu przykładowego"><figcaption><p>Karta Przepływ pokazuje cały potok. Wybierz dokument przykładowy, aby zobaczyć dane na każdym etapie.</p></figcaption></figure>

## Obowiązujące reguły i aktywacja

Twoja organizacja może mieć własną wersję reguły, która ma wtedy pierwszeństwo przed wersją domyślną dla danego formatu. Nowa lub zmieniona wersja jest **wersją roboczą**, dopóki nie aktywujesz jej z rozwijanej listy wersji w nagłówku; działa tylko wersja aktywna. Aby wrócić do wcześniejszej wersji niestandardowej, aktywuj ją ponownie. Aby wrócić do reguły standardowej, użyj **Reset to default**, co usuwa także Twoje wersje niestandardowe.

Jeśli elektroniczna nota kredytowa jest wyświetlana jako Faktura, skorzystaj z [przewodnika rozwiązywania problemów z klasyfikacją](credit-note-recognized-as-invoice.md). Obejmuje on źródło domyślne lub specyficzne dla organizacji, kody typów, ścieżki ekstrakcji i bezpieczną aktywację.

## Przewodniki krajowe

Dla każdego kraju przewodniki krajowe wymieniają dokładne etykiety formatów, składnię XML, wersje i dostępne komponenty reguł: [Formaty eDocs, wersje i przewodniki krajowe](supported-electronic-documents/README.md). Przykładowe pliki i zrzuty ekranu eksportu znajdują się w [Przykładach e-faktur](e-invoice-examples/README.md).

## Powiązane strony

* [Ustawienia EDI](edi/README.md)
* [Przewodnik po pliku transformacji EDI](edi/edi-transformation-file-guide.md)
* [Obsługiwane dokumenty elektroniczne](supported-electronic-documents/README.md)
