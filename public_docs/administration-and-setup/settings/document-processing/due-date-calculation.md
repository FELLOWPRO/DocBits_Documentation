# Obliczanie terminu płatności

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-pl.png" alt="Strona Obliczanie terminu płatności z kartą Obliczanie terminu płatności faktury, konwencją weekendową, polem kodu przypisania AP i dwiema kartami nadpisań"><figcaption><p>Strona Obliczanie terminu płatności</p></figcaption></figure>

Strona **Due Date Calculation** (**Settings → Document Processing → Due Date Calculation**) kontroluje, jak DocBits oblicza termin płatności faktury, termin płatności rabatu za wcześniejszą płatność (*Skonto*, czyli obniżka ceny za szybszą zapłatę) oraz kod przypisania AP.

**How the calculation works**

* DocBits oblicza **invoice due date** na podstawie daty faktury i warunku płatności zapisanego dla dopasowanego dostawcy w Twoich danych podstawowych dostawców. Warunek płatności nie jest odczytywany z samej faktury. Na przykład jeśli dostawca ma warunek `N30` (netto 30 dni), termin płatności przypada 30 dni po dacie faktury.
* **discount due date** jest obliczany na podstawie daty faktury i warunku rabatu znalezionego na fakturze. Jeśli faktura go nie zawiera, DocBits korzysta z warunku dostawcy.
* **AP assignment code** jest pobierany z pola niestandardowego rekordu danych podstawowych dostawcy (zobacz poniżej).
* Obliczenie uruchamia się dopiero po dopasowaniu dostawcy przez DocBits i tylko wtedy, gdy faktura ma datę faktury. Bez dopasowania dostawcy lub bez daty faktury nic nie jest obliczane.
* Jeśli jedno z tych pól zawiera już wartość, (ponowne) obliczenie ją nadpisuje.
* Ustawienie weekendów opisane poniżej jest stosowane na końcu, zarówno do terminu płatności faktury, jak i do terminu płatności rabatu.

Strona składa się z karty **Invoice Due Date Calculation**, dwóch kart mapowań **Discount Term Overwrites** i **Payment Term Overwrites** oraz zestawienia obsługiwanych formatów. Kliknij nagłówek kolumny w tabeli, aby ją posortować. Każdą kartę można zwinąć jej strzałką.

{% hint style="info" %}
Nie wszystko na tej stronie jest zapisywane przyciskiem **Save**. **Save** zapisuje konwencję weekendową i pole kodu przypisania AP. **Show Calculated Fields** oraz tabele mapowań są zapisywane natychmiast po użyciu.
{% endhint %}

## Obliczanie terminu płatności faktury

### Pokaż pola obliczeniowe

Włącz **Show Calculated Fields**, aby obliczone pola faktury (termin płatności, termin płatności rabatu, warunki płatności i kod przypisania AP) pojawiały się w Ustawieniach pól oraz jako zmienne w Szybkim wyszukiwaniu i szablonach e-mail. Niestandardowe typy dokumentów nigdy nie są objęte.

* **Default:** wyłączone.
* **Effect:** przełącznik jest zapisywany natychmiast, bez **Save**. Steruje wyłącznie widocznością. DocBits oblicza pola w każdym przypadku, więc wyłączenie przełącznika nie zatrzymuje obliczania.
* **When to switch it on:** gdy chcesz pokazywać te pola na dokumencie, wyszukiwać je lub używać w szablonach e-mail.

### Obsługa weekendów

Wybierz **Weekend convention**, aby określić, jak dostosowywany jest termin płatności przypadający w sobotę lub niedzielę. Dotyczy to **both** terminu płatności faktury, jak i terminu płatności rabatu. Wartość domyślna to **None**. Użyj **Save**, aby zapisać wybór.

| Konwencja | Efekt |
|-----------|-------|
| **None** (domyślnie) | Zachowaj datę kalendarzową (bez dostosowania). |
| **Following** | Przenieś sob./niedz. na następny poniedziałek. |
| **Preceding** | Przenieś sob./niedz. na poprzedni piątek. |
| **Nearest** | Sobota → piątek, niedziela → poniedziałek. |
| **Modified Following** | Następny poniedziałek, chyba że wypada w następnym miesiącu; wtedy poprzedni piątek. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-pl.png" alt="Lista konwencji weekendowej z pięcioma opcjami: Brak, Następne, Poprzednio, Najbliższy i Zmodyfikowany następny"><figcaption><p>Opcje konwencji weekendowej</p></figcaption></figure>

Wybierz konwencję zgodną z Twoim cyklem płatności lub umowami. Przesunięcie daty wcześniej (**Preceding**) oznacza zapłatę przed terminem umownym, a przesunięcie później (**Following**) może oznaczać zapłatę po nim i utratę terminu rabatu.

### Kod przydziału AP

Wybierz **AP Assignment Code Field** (Custom Field 1 do 10, domyślnie **Custom Field 2**). DocBits kopiuje wartość tego pola niestandardowego z rekordu danych podstawowych dopasowanego dostawcy, bez zmian, do kodu przypisania AP faktury. Kod może być następnie używany do automatycznego kierowania faktur, na przykład do różnych osób zatwierdzających lub grup rozrachunków z dostawcami. Użyj **Save**, aby zapisać wybór.

Jeśli zmienisz pole, upewnij się, że dane podstawowe dostawcy zawierają w tym polu wartość kierującą; w przeciwnym razie kod pozostaje pusty lub przyjmuje niewłaściwą wartość.

## Nadpisania terminu rabatowego

Użyj **Discount Term Overwrites**, aby zdefiniować własne znaczenie kodu rabatu. Wpisz kod rabatu, tak jak występuje na fakturze, lub jego prefiks (na przykład `143`). Mapowanie ustawia procent i liczbę dni dla najdłuższego pasującego wpisu, więc wpis dla pełnego kodu ma pierwszeństwo przed wpisem dla krótszego prefiksu. Pozostaw **Percentage** lub **Days** puste, aby zachować standardowy odczyt tej części (zobacz Obsługiwane formaty).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-pl.png" alt="Karta Nadpisania terminu rabatowego z tabelą prefiksów, procentów i dni"><figcaption><p>Karta Nadpisania terminu rabatowego</p></figcaption></figure>

Kliknij **Add Mapping**, aby dodać wiersz z następującymi polami:

| Pole | Reguła |
|------|--------|
| **Prefix** | Wymagane, do 10 znaków. |
| **Percentage** | 0 do 100. |
| **Days** | 0 do 365. |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-pl.png" alt="Okno Dodaj zniżkę Nadpisz z polami Prefiks, Procent i DNI"><figcaption><p>Okno dodawania nadpisania rabatu</p></figcaption></figure>

Tabela zawiera kolumny **Prefix**, **Percentage**, **Days** i **Actions**. Procent lub liczba dni równa 0 lub mniejsza oznacza brak rabatu.

* **Add:** dodanie mapowania działa natychmiast.
* **Change:** nie ma akcji edycji. Kliknij **Add Mapping** i wpisz ten sam prefiks ponownie: istniejący wiersz zostanie nadpisany.
* **Remove:** otwórz menu wiersza (⋮) i wybierz **Delete**, a następnie potwierdź.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-pl.png" alt="Menu wiersza mapowania rabatu zawierające tylko pozycję Usuwać"><figcaption><p>Menu wiersza zawiera tylko pozycję Usuwać</p></figcaption></figure>

Mapowania dotyczą wyłącznie Twojej organizacji.

## Nadpisanie terminu płatności

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-pl.png" alt="Karta Nadpisanie terminu płatności z tabelą kodów, typów terminu, dni i opisów"><figcaption><p>Karta Nadpisanie terminu płatności</p></figcaption></figure>

Użyj **Payment Term Overwrites**, aby zdefiniować własne znaczenie kodu warunków płatności, na przykład kodu specyficznego dla jednego dostawcy lub Twojego systemu ERP. DocBits sprawdza te mapowania w pierwszej kolejności, przed standardowym odczytem kodu. Kliknij **Add Mapping**, aby dodać wiersz z następującymi polami:

| Pole | Reguła |
|------|--------|
| **ERP Code** (kolumna **Code**) | Wymagane, do 20 znaków, zapisywane wielkimi literami. |
| **Term Type** | Zobacz tabelę poniżej. Domyślnie: Net (Standard). |
| **Days** | 0 do 365 (dla Day of Month: 1 do 31). |
| **Description** | Do 100 znaków. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-pl.png" alt="Okno Dodaj mapowanie warunków płatności z otwartą listą Typ terminu: Net, Receipt, DOM i EOM"><figcaption><p>Okno dodawania mapowania warunków płatności z listą Typ terminu</p></figcaption></figure>

| Typ terminu | Znaczenie |
|-------------|-----------|
| **Net (Standard)** | Płatne po podanej liczbie dni liczonej od daty faktury. |
| **Receipt (Immediate)** | Płatne w dniu daty faktury. |
| **DOM (Day of Month)** | Płatne w ustalonym dniu miesiąca (1 do 31). |
| **EOM (End of Month)** | Płatne na koniec miesiąca plus podana liczba dni. |

* **Add:** dodanie mapowania działa natychmiast.
* **Change:** nie ma akcji edycji. Kliknij **Add Mapping** i wpisz ten sam kod ponownie: istniejący wiersz zostanie nadpisany.
* **Remove:** otwórz menu wiersza (⋮) i wybierz **Delete**, a następnie potwierdź.

## Obsługiwane formaty

DocBits rozpoznaje następujące kody warunków płatności i rabatu.

**Supported Payment Term Formats**

| Format | Przykład | Znaczenie |
|--------|----------|-----------|
| Infor M3 | `N90`, `N30`, `B28` | Netto 90 / 30 / 28 dni |
| Infor M3 | `NET` | Płatne przy odbiorze |
| Infor M3 | `M20` | 20. dzień miesiąca (w tym miesiącu, jeśli data faktury jest przed 20., w przeciwnym razie w następnym) |
| Infor M3 | `E15`, `EOM` | Koniec miesiąca + 15 dni; koniec miesiąca |
| Infor ERP / SAP | `030`, `30` | Netto 30 dni |
| Reversed | `14N`, `30N`, `15E` | Netto 14 / 30 dni; koniec miesiąca + 15 dni |
| Kody tekstowe | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Płatne przy odbiorze |

Wartości zastępcze, takie jak `-`, `XXX`, `ZZZ`, `TBD` i `PND`, są ignorowane.

**Discount Term Format**

Cyfry przed ostatnimi dwiema to procent rabatu, a ostatnie dwie cyfry to liczba dni, w ciągu których należy zapłacić. Wbudowane prefiksy specjalne to `5` = 0,5%, `8` = 10% i `9` = brak rabatu.

| Kod | Znaczenie |
|-----|-----------|
| `210` | 2% rabatu przy płatności w ciągu 10 dni |
| `314` | 3% rabatu przy płatności w ciągu 14 dni |
| `510` | 0,5% rabatu przy płatności w ciągu 10 dni |
| `545` | 0,5% rabatu przy płatności w ciągu 45 dni |
| `0` | Brak rabatu |

**Related guides** · [Przetwarzanie Dokumentów](README.md)