# Eksport do M3 z mapowaniem TOML

Mapowanie TOML określa, **jakie dane faktury M3 ma otrzymać i jak DocBits ma je przygotować**. Pozwala przypisać numer faktury, walutę i pozycje zamówienia do pól M3. Plik może też zawierać reguły dotyczące określonych różnic między fakturą a zamówieniem zakupu.

TOML zawiera instrukcje; sam nie wysyła faktury. DocBits używa go poprzez aktywną konfigurację **Infor IDM + M3 (TOML)** właściwą dla dokumentu.

## Co mogę zrobić za pomocą TOML?

| Cel | Konfiguracja | Przykład |
| --- | --- | --- |
| Wysłać dane faktury | Przypisać pole DocBits do pola nagłówka M3. | Numer faktury w `SINO`. |
| Wysłać dane zamówienia | Przypisać wartości każdej przygotowanej pozycji przyjęcia. | Numer zamówienia pozycji w `PUNO`. |
| Wysłać kwoty i dodatkowe pozycje | Zmapować obecne pozycje podatku, kosztów i opłat. | Kwota kosztu w pozycji M3. |
| Obsłużyć różnice względem zamówienia | Określić kryteria i działania dla obsługiwanych przypadków. | Ustalić postępowanie z ceną poza tolerancją. |
| Obsłużyć noty obciążeniowe lub uznaniowe | Skonfigurować oddzielne mapowania, gdy proces je tworzy. | Nagłówek i pozycje powstałej noty. |

Pola wymagane zależą od konfiguracji M3. Uzgodnij reguły i skutki księgowe z osobami odpowiedzialnymi za M3 i finanse. Nie każda faktura tworzy każdy rodzaj pozycji.

## Prześledź eksport jednej faktury

Wyobraź sobie fakturę testową **INV-1001** z pozycją zamówienia:

1. DocBits odczytuje fakturę i wyodrębnione pola.
2. Jeśli faktura jest dopasowana do zamówienia, skonfigurowane reguły współdecydują o przygotowanych pozycjach i wartościach.
3. TOML umieszcza wartości w polach M3: w tym przykładzie numer faktury w `SINO`, a numer zamówienia każdej pozycji przyjęcia w `PUNO`.
4. Aktywna konfiguracja TOML wysyła dane do skonfigurowanego celu. Sprawdź wynik w DocBits i potwierdź odbiór oraz zaksięgowanie w M3.

Podgląd lub aktywna konfiguracja same nie potwierdzają odbioru ani księgowania. Przykład nie oznacza również, że każdy eksport tworzy pozycje zamówienia lub automatycznie księguje.

## Krok 1: Przygotuj bezpieczny test

1. Ustal organizację, typ dokumentu i ewentualną podorganizację.
2. Uzyskaj zatwierdzony szablon TOML oraz właściwe pliki połączenia Infor i mapowania IDM. Plik połączenia może zawierać dane dostępowe; przechowuj go bezpiecznie.
3. Zachowaj kopię działającego mapowania. Przygotuj reprezentatywną fakturę i cel **testowy** M3, uwzględniając istotne przypadki zamówień i różnic.

## Krok 2: Wybierz dane dla M3

Otwórz **Ustawienia → Przetwarzanie dokumentów → Wyszukiwanie danych podstawowych → Zarządzanie regułami** i właściwy zestaw reguł. Najpierw zduplikuj szablon **Default** tylko do odczytu. Panel pliku TOML pokazuje mapowanie, a lista reguł — to, co może wpływać na przygotowane dane.

Znajdź mapowanie nagłówka i pozycji przyjęcia. Ten fragment jest przykładem, **nie kompletnym plikiem**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Odczytaj `SINO = "[invoice_id]"` następująco:

1. `SINO` to pole docelowe w M3.
2. `[invoice_id]` wskazuje pole dokumentu DocBits do odczytania.
3. Jeśli zawiera `INV-1001`, taka jest oczekiwana wartość `SINO`.

`[[purchase_order]]` odczytuje numer zamówienia **bieżącej pozycji**. W tych przykładach pojedyncze nawiasy wewnątrz cudzysłowów oznaczają pole dokumentu, a podwójne — wartość pozycji. Tekst bez nawiasów jest stałą wartością. Nawiasy nagłówka sekcji oznaczają część pliku i mają inne znaczenie.

Potwierdź identyfikatory źródłowe i docelowe z administratorem integracji. Zachowaj cudzysłowy i nawiasy przy edycji, a następnie zapisz zestaw reguł. Poprawny składniowo TOML może zwrócić błędne wartości, jeśli nazwa pola lub rodzaj pozycji jest niewłaściwy.

### Pozostałe części pliku

| Sekcja | Zastosowanie |
| --- | --- |
| `metadata` | Opis pliku i wersji; nie aktywuje eksportu. |
| `export_configuration.header.fields` | Mapowanie danych całej faktury. |
| `export_configuration.receipt_lines.fields` | Mapowanie każdej przygotowanej pozycji przyjęcia. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Mapowanie obecnych podatków, kosztów i opłat. |
| `debit_note`, `credit_note` | Oddzielne mapowania not tworzonych przez proces. |
| `conflict_resolution.rule` | Reguły ze znacznikiem aktywności, kryteriami i działaniami. |
| `enums` | Nazwane opcje; nie włącza ich automatycznie jako reguł. |

[Zarządzanie regułami](../../../administration-and-setup/settings/document-processing/rule-manager/README.md) opisuje kryteria i działania. Sprawdź przypadek spełniający warunek i taki, który go nie spełnia; prawidłowy wynik zależy od uzgodnionej reguły.

## Krok 3: Przypisz TOML do eksportu

<figure><img src="../../../.gitbook/assets/prior-u024-pl.png" alt="Konfiguracja eksportu Infor IDM + M3 z TOML"><figcaption><p>Konfiguracja eksportu Infor IDM + M3 z TOML</p></figcaption></figure>

1. Otwórz **Ustawienia → Eksport** we właściwej organizacji. Utwórz lub otwórz konfigurację, którą możesz zarządzać.
2. Wybierz **Typ dokumentu** i ewentualną **Podorganizację**.
3. Wybierz **Infor** jako eksport i **Infor IDM + M3 (TOML)** jako typ Infor. Na ilustracji etykieta **Informacje** oznacza markę Infor, a **Typ informacji** — jej podtyp.
4. Dodaj wymagane pliki połączenia i mapowania IDM. W polu mapowania TOML prześlij zatwierdzony plik lub wybierz zapisany zestaw przez wybór TOML. Na ilustracji przycisk nazywa się **Wybierz próbkę Toml**; inne wersje używają **Select Toml Sample** lub **Select TOML**. Plik `.properties` drugiego wariantu M3 jest innym plikiem.
5. Przed zapisem sprawdź typ dokumentu, zakres i pliki. Otwórz konfigurację ponownie i sprawdź przypisany TOML. Przy aktywacji lub zmianie stosuj obowiązujący proces zatwierdzania.

## Krok 4: Sprawdź aktywny eksport TOML

Na liście eksportów znajdź właściwy typ dokumentu i podorganizację:

1. Konfiguracja musi być **aktywna**, z zielonym wskaźnikiem.
2. **Metoda eksportu** musi wynosić `infor-m3-toml-cloud`. `infor-m3-cloud` oznacza drugi wariant mapowania M3.
3. Otwórz konfigurację i potwierdź właściwy plik lub zestaw TOML. Tytuł jest dowolny i sam nie identyfikuje metody.

To pokazuje bieżącą konfigurację; nie dowodzi, jaki plik wykorzystał wcześniejszy eksport ani czy M3 otrzymał fakturę.

## Krok 5: Przetestuj wartości i przesyłanie

1. W środowisku nieprodukcyjnym zapisz zestaw i przypisz go do właściwej konfiguracji. W Zarządzaniu regułami otwórz **Test Export Json**, podaj ID dokumentu testowego i wybierz **Test**. Używana jest zapisana i przypisana konfiguracja, a nie niezapisane zmiany.
2. Porównaj numer faktury, dostawcę, walutę, daty i sumę z dokumentem. Następnie sprawdź wszystkie właściwe pozycje przyjęcia, podatków, kosztów i opłat. W przykładzie `SINO` musi zawierać `INV-1001`.
3. Sprawdź istotne przypadki zamówień i różnic. Prawidłowy nagłówek nie potwierdza samodzielnie pozycji ani reguł.
4. Przeprowadź uzgodniony pełny test do zatwierdzonego celu. Sprawdź DocBits i uzyskaj od osoby odpowiedzialnej za M3 **osobne potwierdzenie odbioru i zaksięgowania**. Przyjęte żądanie nie potwierdza księgowania.

## Gdy wynik jest inny niż oczekiwany

| Obserwacja | Co sprawdzić najpierw |
| --- | --- |
| Puste lub błędne pole | ID pola DocBits, nawiasy, rodzaj pozycji i zapisany TOML aktywnej konfiguracji. |
| Brak pozycji lub inna kwota | Dokument źródłowy, przygotowane pozycje i wynik reguł przed zmianą mapowania. |
| M3 odrzuca przesyłanie | Odpowiedź, wymagania pól docelowych i połączenie. Przed ponowną wysyłką sprawdź, czy dokument został już odebrany. |

Zobacz też [integrację M3](README.md).
