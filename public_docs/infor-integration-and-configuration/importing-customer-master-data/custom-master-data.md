---
description: Skonfiguruj w DocBits własny szablon danych podstawowych lub punkt końcowy API.
---

# Własne dane podstawowe

**Custom Master Data** (Własne dane podstawowe) pozwala połączyć DocBits z jednym z Twoich własnych punktów końcowych API i używać zwracanych przez niego danych jako danych podstawowych — na przykład własnej tabeli dostawców lub artykułów — obok danych, które DocBits utrzymuje dla Ciebie. Przed rozpoczęciem przygotuj razem z administratorem integracji adres URL API, dane uwierzytelniające i przykładową odpowiedź.

## Aktywacja własnych danych podstawowych

Custom Master Data jest modułem. Aby go włączyć, przejdź do **Settings → DOCUMENT PROCESSING → Module → Document Integration** i aktywuj przełącznik **Custom Master Data** w sekcji **Document type configuration**.

<figure><img src="../../.gitbook/assets/custom-master-data-module-en-20261012.png" alt="Strona Module w Settings, sekcja Document Integration, Document type configuration, z przełącznikiem Custom Master Data"><figcaption><p><em>Ilustracja · angielski</em> — Przełącznik Custom Master Data w sekcji Document type configuration w Document Integration</p></figcaption></figure>

Więcej o modułach znajdziesz na stronie [Moduł](../../administration-and-setup/settings/document-processing/module/README.md).

## Otwieranie okna Custom Master Data

Gdy moduł jest aktywny, przejdź do **Ustawienia → Przetwarzanie dokumentów → Wyszukaj dane główne**. Na liście grup danych podstawowych po lewej stronie kliknij ikonę **ustawień** obok **Dane API ERP**, aby otworzyć okno **Niestandardowe dane główne**. Ikona plus obok **Importowany** służy do wczytywania plików CSV, a nie do punktów końcowych API.

<figure><img src="../../.gitbook/assets/custom-master-data-lookup-en-20261012.png" alt="Strona Lookup Master Data z listą grup danych podstawowych po lewej stronie"><figcaption><p><em>Ilustracja · angielski</em> — Lookup Master Data — ikona ustawień obok ERP API Data otwiera okno Custom Master Data</p></figcaption></figure>

Okno wyświetla Twoje tabele własnych danych podstawowych z kolumnami **Nazwa**, **Mode**, **Metoda** i **Typ Sylwetki** oraz oferuje dwa sposoby dodania nowej:

- **Utwórz szablon** — zdefiniuj wielokrotnego użytku ustawienie wstępne, które możesz wybrać podczas tworzenia punktów końcowych.
- **Utwórz punkt końcowy** — połącz tabelę danych podstawowych, którą DocBits wypełnia z Twojego API.

<figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-pl.png" alt="Okno Niestandardowe dane główne z przyciskami Utwórz szablon i Utwórz punkt końcowy oraz listą istniejących punktów końcowych"><figcaption><p>Okno Niestandardowe dane główne z przyciskami Utwórz szablon i Utwórz punkt końcowy</p></figcaption></figure>

Każde istniejące połączenie ma cztery akcje w wierszu:

* **Edit** otwiera konfigurację punktu końcowego.
* **Trigger Endpoint** natychmiast uruchamia wywołanie API zamiast czekać na następne automatyczne wyszukiwanie.
* **Clear data** usuwa wszystkie rekordy zbioru danych, także rekordy z innych źródeł, na przykład z wczytanego pliku CSV. Konfiguracja punktu końcowego pozostaje, więc możesz uruchomić go ponownie; do tego czasu wyszukiwania korzystające ze zbioru danych nie zwracają wyników.
* **Delete** usuwa połączenie z DocBits. Źródło danych po Twojej stronie pozostaje bez zmian.

## Tworzenie szablonu

Kliknij **Create Template**, aby zdefiniować ustawienie wstępne, które możesz wykorzystać w kilku punktach końcowych. Szablonami zarządza się na stronie **Create Preset** (**Settings → Lookup Master Data → Create Preset**).

Pierwszy krok to **Select Preset**: wybierz, czy ustawienie wstępne ma używać pliku **ION API** Twojej organizacji, czy **OAUTH2**. W przypadku ION API na następnym ekranie wczytujesz plik JSON ION API organizacji; w przypadku OAUTH2 podajesz dane uwierzytelniające podczas konfiguracji ustawienia wstępnego.

<figure><img src="../../.gitbook/assets/custom-master-data-template-en-20261012.png" alt="Strona Create Preset z krokiem Select Preset oferującym ION API i OAUTH2"><figcaption><p><em>Ilustracja · angielski</em> — Create Preset — Select Preset: ION API lub OAUTH2</p></figcaption></figure>

W kroku **Configure Preset** nadaj ustawieniu wstępnemu nazwę bez spacji, wybierz typ treści (body type) i metodę żądania oraz wpisz bazowy adres URL i adres URL wywołania API. Pozostałe karty opisują samo wywołanie:

- **Params** — parametry zapytania jako pary klucz/wartość.
- **Headers** — pola nagłówka HTTP jako pary klucz/wartość.
- **Authorization** — typ uwierzytelnienia i jego dane w formacie JSON; pole wczytywania akceptuje plik JSON z uwierzytelnieniem.
- **Body** — treść żądania, wysyłana dla metod, które jej używają.

Kontynuuj krokami **Select Tabledata Path** i **Create Table with Response**, jak opisano poniżej dla punktu końcowego, i zakończ przyciskiem **Done**. Zapisane ustawienie wstępne pojawi się następnie w kroku **Select Preset** kreatora punktu końcowego.

## Tworzenie punktu końcowego

Kliknij **Create Endpoint**, aby połączyć tabelę danych podstawowych. Kreator ma cztery kroki.

### Krok 1 — Select Preset

Wybierz punkt wyjścia: **Blank**, aby skonfigurować wszystko samodzielnie, **ION API**, aby wstępnie uzupełnić uwierzytelnienie z pliku ION API Twojej organizacji, **OAUTH2**, aby wstępnie uzupełnić uwierzytelnienie OAuth2, albo jeden z zapisanych szablonów.

<figure><img src="../../.gitbook/assets/custom-master-data-create-en-20261012.png" alt="Strona tworzenia z krokiem Select Preset oferującym Blank, ION API, OAuth2 i zapisane szablony"><figcaption><p><em>Ilustracja · angielski</em> — Create Endpoint — Select Preset: Blank, ION API, OAuth2 lub zapisany szablon</p></figcaption></figure>

### Krok 2 — Configure API Endpoint

Wpisz **Endpoint Name** bez spacji; ta nazwa staje się nazwą Twojej tabeli danych podstawowych.

Aktywuj **Dynamic Lookup Population Based on Document Fields**, jeśli wyszukiwanie ma zależeć od przetwarzanego dokumentu. DocBits uzupełnia wtedy symbole zastępcze w wywołaniu API — w adresie URL, parametrach zapytania lub nagłówkach — wartościami z bieżącego dokumentu, dzięki czemu wywołanie może zwrócić dane pasujące do tego dokumentu.

Wybierz **Body Type** i **Method** wywołania oraz wpisz **Base URL**. Karty poniżej opisują wywołanie:

- **Params** — parametry zapytania jako pary klucz/wartość; przy dynamicznym uzupełnianiu wyszukiwania wartości mogą pochodzić z pól dokumentu.
- **Headers** — pola nagłówka HTTP jako pary klucz/wartość, dodawane przyciskiem **Add New**.
- **Authorization** — typ uwierzytelnienia i jego dane w formacie JSON. Dostępne typy zależą od wybranego ustawienia wstępnego.
- **Body** — treść żądania dla metod, które ją wysyłają. **Beautify** formatuje JSON dla lepszej czytelności.

<figure><img src="../../.gitbook/assets/custom-master-data-endpoint-en-20261012.png" alt="Krok Configure API Endpoint z polami Endpoint Name, Dynamic Lookup Population Based on Document Fields, Body Type, Method, Base URL oraz kartami Params, Headers, Authorization i Body"><figcaption><p><em>Ilustracja · angielski</em> — Create Endpoint — Configure API Endpoint</p></figcaption></figure>

Użyj **Continue**, aby przejść dalej; **Back** wraca do poprzedniego kroku bez utraty wprowadzonych danych.

### Krok 3 — Select Tabledata Path

Wpisz **ścieżkę JSON** w notacji kropkowej do pola odpowiedzi API, które zawiera dane tabeli. Strona pokazuje odpowiedź API obok wyodrębnionych danych, abyś mógł sprawdzić, czy ścieżka wybiera właściwe wpisy. Więcej o notacji kropkowej znajdziesz w artykule [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Krok 4 — Create Table with Response

Zmapuj wartości odpowiedzi na kolumny, które chcesz utworzyć: wpisz nazwę kolumny i odpowiadającą jej wartość z odpowiedzi, a następnie kliknij **Add**. Użyj **Test Extraction**, aby przed zapisaniem sprawdzić, czy DocBits odczytuje oczekiwane wartości.

Na koniec kliknij **Done**, aby nowa tabela danych podstawowych została utworzona i wypełniona.

Wskazówki dotyczące wyszukiwania i używania danych podstawowych po konfiguracji znajdziesz w [Wyszukiwanie danych podstawowych](../../administration-and-setup/settings/document-processing/master-data-lookup.md).
