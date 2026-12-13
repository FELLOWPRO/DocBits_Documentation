# Dodawanie i edytowanie pól

Dodaj pole, gdy typ dokumentu potrzebuje wartości, której DocBits nie wyodrębnia domyślnie, na przykład odniesienia specyficznego dla klienta lub opłaty. Nowe pole pojawia się na liście pól typu dokumentu, gdzie ustawiasz jego właściwości. Pole jest tworzone w chwili zapisania okna dialogowego.

## Dodaj pole

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Pola** na karcie typu dokumentu.
2. W grupie, do której należy pole (na przykład *Szczegóły faktury*), kliknij **Utwórz pole**. Otworzy się okno **Szczegóły pola dokumentu**.
3. Wypełnij okno dialogowe:

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_1-pl.png" alt="Okno Szczegóły pola dokumentu z polami Nazwa, Tytuł i Wybierz typ pola" width="375"><figcaption><p>Okno Szczegóły pola dokumentu.</p></figcaption></figure>

| Wpis | Znaczenie |
| --- | --- |
| **Nazwa** | Nazwa techniczna pola. Musi zaczynać się od litery i może zawierać tylko litery, cyfry i podkreślenia (bez spacji i innych znaków specjalnych), maksymalnie 64 znaki, oraz musi być unikalna. **Nie można jej zmienić po utworzeniu pola.** |
| **Tytuł** | Nazwa widoczna dla użytkowników w interfejsie. |
| **Wybierz typ pola** | Typ danych, na przykład String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown lub Group dropdown. **Nie można go zmienić po utworzeniu pola.** |
| **Wybierz listę wartości** | Wymagane dla typu **Dropdown**: lista, która dostarcza opcje wyboru. |
| **Kod kreskowy** i **Wzór kodu kreskowego** | Dla typu **Barcode**: typ kodu kreskowego i wzorzec do odczytu. Wzorzec jest wymagany. |
| **Włącz element opłat** | Opcjonalne. Mapuje pole na element kosztowy, aby kwota była przekazywana jako opłata. Po zaznaczeniu wymagane jest **Proszę wybrać mapowanie kosztów**. Zob. [Nowe pola z dodatkowymi opłatami](new-fields-with-charges.md). |

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-pl.png" alt="Okno Szczegóły pola dokumentu z otwartą listą Wybierz typ pola: Kwota, String, Data, Numer, Boolean, Waluta, Dropdown, LOV, Barcode, Rozwijana lista użytkownika i Grupa rozwijana"><figcaption><p>Lista typów pól.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-dropdown-20261207-pl.png" alt="Okno Szczegóły pola dokumentu z typem Dropdown i dodatkowym polem Select List of Values"><figcaption><p>Typ <strong>Dropdown</strong> dodaje pole wyboru listy wartości (w interfejsie: Select List of Values).</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-pl.png" alt="Okno Szczegóły pola dokumentu z typem Barcode i dodatkowymi polami Kod kreskowy oraz Wzór kodu kreskowego"><figcaption><p>Typ <strong>Barcode</strong> dodaje pola <strong>Kod kreskowy</strong> i <strong>Wzór kodu kreskowego</strong>.</p></figcaption></figure>

Typy **User dropdown** i **Group dropdown** są zapisywane jako pola tekstowe, które oferują użytkowników lub grupy użytkowników do wyboru.

4. Kliknij **Zapisz**. Pole jest tworzone natychmiast i pojawia się w swojej grupie; samo utworzenie nie wymaga **Zapisz ustawienia**. **Z powrotem** zamyka okno bez tworzenia pola. Jeśli pola nie można utworzyć, okno zgłasza, że nazwa pola już istnieje; sprawdź powyższe zasady dotyczące nazw.

## Ustaw właściwości pola

Właściwości pola, takie jak **Wymagany**, **Tylko do czytania**, **Ukryty**, **Wymuszenie walidacji**, **Użyj sztucznej inteligencji** oraz progi **OCR** i **Wynik dopasowania**, nie są częścią okna dialogowego. Ustawiasz je w wierszu pola na liście pól. Zob. [Konfigurowanie właściwości pól](configuring-field-properties-1.md) oraz [Ustawianie walidacji i wyniku dopasowania](setting-validation-and-match-score.md).

## Edytuj pole

Dla istniejącego pola nie ma okna edycji. Nazwa widoczna dla użytkowników jest polem wejściowym w komórce **Pola** wiersza; zmień ją tam i kliknij **Zapisz ustawienia**. Nazwy technicznej i typu danych nie można zmienić. Jeśli pole ma złą nazwę lub typ, utwórz nowe pole i przestań używać starego; pola utworzone przez Ciebie można usunąć ikoną kosza w wierszu po potwierdzeniu pytania o pewność (pola domyślne są zablokowane). Przed usunięciem pola sprawdź układy i reguły, które go używają.

## Grupy

**Utwórz nową grupę** w nagłówku strony prosi o **Nazwę** (bez spacji) i **Tytuł** i od razu tworzy grupę. Grupę utworzoną przez Ciebie można usunąć ikoną kosza w jej nagłówku; grup domyślnych nie można. Aby przenieść pola między grupami, zaznacz je w pierwszej kolumnie i wybierz **Przypisz ponownie grupę pól**.

Więcej o liście pól i wyszukiwaniu znajdziesz w [Pola](README.md).

**Gdzie dodać pole?** · [Pola i reguły](../../../../../practice/50-cases.md#set-3) · [Młodszy konsultant · konfiguracja faktur korygujących](../../../../../practice/50-cases.md#chat-2)
