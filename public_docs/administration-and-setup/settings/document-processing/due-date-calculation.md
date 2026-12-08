# Obliczanie terminu płatności

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-pl.png" alt="Ustawienia obliczania terminu płatności"><figcaption><p>Ustawienia obliczania terminu płatności</p></figcaption></figure>

Strona **Obliczanie terminu płatności** (**Ustawienia → Przetwarzanie dokumentów → Obliczanie terminu płatności**) kontroluje, jak DocBits oblicza termin płatności faktury, termin płatności rabatu za wcześniejszą płatność (*Skonto*, czyli obniżka ceny za szybszą zapłatę) oraz kod przypisania AP.

**Jak działa obliczanie**

* DocBits oblicza **termin płatności faktury** na podstawie daty faktury i warunku płatności zapisanego dla dopasowanego dostawcy w Twoich danych podstawowych dostawców. Warunek płatności nie jest odczytywany z samej faktury. Na przykład jeśli dostawca ma warunek `N30` (netto 30 dni), termin płatności przypada 30 dni po dacie faktury.
* **Termin płatności rabatu** jest obliczany na podstawie daty faktury i warunku rabatu znalezionego na fakturze. Jeśli faktura go nie zawiera, DocBits korzysta z warunku dostawcy.
* **Kod przypisania AP** jest pobierany z pola niestandardowego rekordu danych podstawowych dostawcy (zobacz poniżej).
* Obliczenie uruchamia się dopiero po dopasowaniu dostawcy przez DocBits i tylko wtedy, gdy faktura ma datę faktury. Bez dopasowania dostawcy lub bez daty faktury nic nie jest obliczane.
* Jeśli jedno z tych pól zawiera już wartość, (ponowne) obliczenie ją nadpisuje.
* Ustawienie weekendów opisane poniżej jest stosowane na końcu, zarówno do terminu płatności faktury, jak i do terminu płatności rabatu.

Strona składa się z karty **Invoice Due Date Calculation**, dwóch kart mapowań **Nadpisania warunków rabatu** i **Nadpisania warunków płatności** oraz zestawienia obsługiwanych formatów. Kliknij nagłówek kolumny w tabeli, aby ją posortować. Każdą kartę można zwinąć jej strzałką.

{% hint style="info" %}
Nie wszystko na tej stronie jest zapisywane przyciskiem **Zapisz**. **Zapisz** zapisuje konwencję weekendową i pole kodu przypisania AP. **Pokaż obliczone pola** oraz tabele mapowań są zapisywane natychmiast po użyciu.
{% endhint %}

## Obliczanie terminu płatności faktury

### Pokaż obliczone pola

Włącz **Pokaż obliczone pola**, aby obliczone pola faktury (termin płatności, termin płatności rabatu, warunki płatności i kod przypisania AP) pojawiały się w Ustawieniach pól oraz jako zmienne w Szybkim wyszukiwaniu i szablonach e-mail. Niestandardowe typy dokumentów nigdy nie są objęte.

* **Domyślnie:** wyłączone.
* **Skutek:** przełącznik jest zapisywany natychmiast, bez **Zapisz**. Steruje wyłącznie widocznością. DocBits oblicza pola w każdym przypadku, więc wyłączenie przełącznika nie zatrzymuje obliczania.
* **Kiedy włączyć:** gdy chcesz pokazywać te pola na dokumencie, wyszukiwać je lub używać w szablonach e-mail.

### Obsługa weekendów

Wybierz **Obsługę weekendów**, aby określić, jak dostosowywany jest termin płatności przypadający w sobotę lub niedzielę. Dotyczy to **zarówno** terminu płatności faktury, jak i terminu płatności rabatu. Wartość domyślna to **Brak**. Użyj **Zapisz**, aby zapisać wybór.

| Konwencja | Efekt |
|-----------|-------|
| **Brak** (domyślnie) | Zachowaj datę kalendarzową (bez dostosowania). |
| **Następna** | Przenieś sob./niedz. na następny poniedziałek. |
| **Poprzednia** | Przenieś sob./niedz. na poprzedni piątek. |
| **Najbliższa** | Sobota → piątek, niedziela → poniedziałek. |
| **Zmodyfikowana następna** | Następny poniedziałek, chyba że wypada w następnym miesiącu; wtedy poprzedni piątek. |

Wybierz konwencję zgodną z Twoim cyklem płatności lub umowami. Przesunięcie daty wcześniej (**Poprzednia**) oznacza zapłatę przed terminem umownym, a przesunięcie później (**Następna**) może oznaczać zapłatę po nim i utratę terminu rabatu.

### Kod przypisania AP

Wybierz **pole kodu przypisania AP** (Custom Field 1 do 10, domyślnie **Custom Field 2**). DocBits kopiuje wartość tego pola niestandardowego z rekordu danych podstawowych dopasowanego dostawcy, bez zmian, do kodu przypisania AP faktury. Kod może być następnie używany do automatycznego kierowania faktur, na przykład do różnych osób zatwierdzających lub grup rozrachunków z dostawcami. Użyj **Zapisz**, aby zapisać wybór.

Jeśli zmienisz pole, upewnij się, że dane podstawowe dostawcy zawierają w tym polu wartość kierującą; w przeciwnym razie kod pozostaje pusty lub przyjmuje niewłaściwą wartość.

## Nadpisania warunków rabatu

Użyj **Nadpisań warunków rabatu**, aby zdefiniować własne znaczenie kodu rabatu. Wpisz pełny kod rabatu, tak jak występuje na fakturze (na przykład `143`). Mapowanie ustawia procent i liczbę dni dokładnie dla tego kodu. Pozostaw **Procent** lub **Dni** puste, aby zachować standardowy odczyt tej części (zobacz Obsługiwane formaty).

Kliknij **Dodaj mapowanie**, aby dodać wiersz z następującymi polami:

| Pole | Reguła |
|------|--------|
| **Prefiks** | Wymagane, do 10 znaków. |
| **Procent** | 0 do 100. |
| **Dni** | 0 do 365. |

Tabela zawiera kolumny **Prefiks**, **Procent**, **Dni** i **Akcje**. Procent lub liczba dni równa 0 lub mniejsza oznacza brak rabatu.

* **Dodawanie:** dodanie mapowania działa natychmiast.
* **Zmiana:** nie ma akcji edycji. Kliknij **Dodaj mapowanie** i wpisz ten sam prefiks ponownie: istniejący wiersz zostanie nadpisany.
* **Usuwanie:** otwórz menu wiersza (⋮) i wybierz **Usuń**, a następnie potwierdź.

Mapowania dotyczą wyłącznie Twojej organizacji.

## Nadpisania warunków płatności

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-pl.png" alt="Nadpisania warunków płatności"><figcaption><p>Nadpisania warunków płatności</p></figcaption></figure>

Użyj **Nadpisań warunków płatności**, aby zdefiniować własne znaczenie kodu warunków płatności, na przykład kodu specyficznego dla jednego dostawcy lub Twojego systemu ERP. DocBits sprawdza te mapowania w pierwszej kolejności, przed standardowym odczytem kodu. Kliknij **Dodaj mapowanie**, aby dodać wiersz z następującymi polami:

| Pole | Reguła |
|------|--------|
| **Kod ERP** (kolumna **Kod**) | Wymagane, do 20 znaków, zapisywane wielkimi literami. |
| **Typ terminu** | Zobacz tabelę poniżej. Domyślnie: Net (Standard). |
| **Dni** | 0 do 365 (dla Day of Month: 1 do 31). |
| **Opis** | Do 100 znaków. |

| Typ terminu | Znaczenie |
|-------------|-----------|
| **Net (Standard)** | Płatne po podanej liczbie dni od daty faktury. |
| **Receipt (Immediate)** | Płatne w dniu daty faktury. |
| **DOM (Day of Month)** | Płatne w ustalonym dniu miesiąca (1 do 31). |
| **EOM (End of Month)** | Płatne na koniec miesiąca plus podana liczba dni. |

* **Dodawanie:** dodanie mapowania działa natychmiast.
* **Zmiana:** nie ma akcji edycji. Kliknij **Dodaj mapowanie** i wpisz ten sam kod ponownie: istniejący wiersz zostanie nadpisany.
* **Usuwanie:** otwórz menu wiersza (⋮) i wybierz **Usuń**, a następnie potwierdź.

## Obsługiwane formaty

DocBits rozpoznaje następujące kody warunków płatności i rabatu.

**Obsługiwane formaty warunków płatności**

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

**Format warunków rabatu**

Cyfry przed ostatnimi dwiema to procent rabatu, a ostatnie dwie cyfry to liczba dni, w ciągu których należy zapłacić. Wbudowane prefiksy specjalne to `5` = 0,5%, `8` = 10% i `9` = brak rabatu.

| Kod | Znaczenie |
|-----|-----------|
| `210` | 2% rabatu przy płatności w ciągu 10 dni |
| `314` | 3% rabatu przy płatności w ciągu 14 dni |
| `510` | 0,5% rabatu przy płatności w ciągu 10 dni |
| `545` | 0,5% rabatu przy płatności w ciągu 45 dni |
| `0` | Brak rabatu |
