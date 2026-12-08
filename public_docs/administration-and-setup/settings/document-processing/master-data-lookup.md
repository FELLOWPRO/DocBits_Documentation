---
description: Przeglądaj, wyszukuj, importuj i utrzymuj dane podstawowe, których DocBits używa do walidacji dokumentów, oraz określ, jak długo przechowywane są zamknięte zamówienia zakupu.
---

# Wyszukiwanie danych podstawowych

**Wyszukaj dane główne** (Wyszukiwanie danych podstawowych) to miejsce, w którym przeglądasz i utrzymujesz dane referencyjne, z którymi DocBits porównuje wartości wyodrębnione z dokumentów: dostawców, zamówienia zakupu, przyjęcia towaru oraz własne listy. Dokładne dane podstawowe sprawiają, że dopasowanie PO, walidacja dostawców i automatyczne uzupełnianie pól działają niezawodnie. Otwórz stronę z poziomu **Ustawienia → Przetwarzanie dokumentów → Wyszukaj dane główne** (grupa na pasku bocznym **Przetwarzanie dokumentów**). Strona jest dostępna tylko dla administratorów.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207-pl.png" alt="Strona Wyszukaj dane główne z grupami Dane wejściowe BOD, Dane API ERP, Importowany i Dane główne DocBits po lewej stronie oraz tabelą Dostawca z wyszukiwaniem, menu Akcje i stronicowaniem po prawej"><figcaption><p>Strona <strong>Wyszukaj dane główne</strong>: cztery grupy danych po lewej i tabela <strong>Dostawca</strong> z wyszukiwaniem, menu <strong>Akcje</strong> i stronicowaniem po prawej.</p></figcaption></figure>

Powiązane strony w tym samym menu: [Listy wartości](list-of-values.md) i [Zarządzanie regułami](rule-manager/README.md).

## Źródła danych

Panel po lewej stronie grupuje dane podstawowe w cztery kategorie. Każda grupa zawiera po jednej tabeli dla każdego typu danych podstawowych.

| Źródło | Co zawiera | Co możesz zrobić |
|--------|------------|------------------|
| **Dane wejściowe BOD** | Dane otrzymane z Twojego systemu ERP jako komunikaty BOD: Dostawca, Konta Dostawców, Zamówienie Zakupu, Nagłówek Zamówienia Zakupu, Purchase_order_address, Odbierz Dostawę i Odbierz Linie Dostaw. | Przeglądać i wyszukiwać. Zawartość jest wypełniana przez import BOD, zobacz [Importowanie danych podstawowych](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Dane API ERP** | Dane z Twoich własnych punktów końcowych API ([Własne dane podstawowe](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | Ikona koła zębatego jest widoczna tylko wtedy, gdy moduł **Custom Master Data** jest aktywny (**Ustawienia → Przetwarzanie dokumentów → Moduł → Document Integration**). Otwiera okno **Niestandardowe dane główne** z przyciskami **Utwórz szablon** i **Utwórz punkt końcowy**. |
| **Importowany** | Tabele, które sam wczytujesz jako pliki CSV. | Kliknij **+**, aby otworzyć okno **Prześlij plik CSV** (zobacz poniżej). |
| **Dane główne DocBits** | Dane podstawowe utrzymywane w DocBits, na przykład Supplier_item_number_mapping_2 i Customer_item_alias. | Przeglądać i wyszukiwać. |

## Tabela danych

Wybranie tabeli otwiera ją po prawej stronie. Karty można zamykać i zmieniać ich kolejność metodą przeciągnij i upuść.

* **Szukaj według kolumny** i **Szukaj Tekst** – wybierz kolumnę (lista zawiera wszystkie kolumny tabeli) i wpisz szukany tekst. Dzięki temu poznasz dokładne nazwy kolumn danej tabeli.
* **Nagłówki kolumn** – sortuj za pomocą strzałek; menu kolumny oferuje dalsze opcje.
* **Stronicowanie** – elementy sterujące: pierwsza, poprzednia, następna i ostatnia strona.
* **Akcje** – menu z czterema pozycjami:
  * **Pobierz jako CSV** – eksportuje tabelę.
  * **Aktualizuj alias** – wybierz tabelę (**Select Table**) i wpisz **Alias**, czyli nazwę wyświetlaną, aby użytkownicy rozpoznawali tabelę.
  * **Ukryj puste kolumny** – ukrywa kolumny bez wartości, dzięki czemu szerokie tabele są czytelniejsze.
  * **Zaktualizuj etykietę kolumny niestandardowej** – nadaje ogólnym kolumnom (na przykład Custom Field 1 / `custom_field_1`) czytelny nagłówek. Zmienia to tylko wyświetlaną etykietę, nie dane.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207-pl.png" alt="Menu Akcje tabeli danych głównych z pozycjami Pobierz jako CSV, Aktualizuj alias, Ukryj puste kolumny i Zaktualizuj etykietę kolumny niestandardowej"><figcaption><p>Menu <strong>Akcje</strong> tabeli.</p></figcaption></figure>

## Wczytywanie pliku CSV

Użyj **+** obok **Importowany**, aby wczytać własną tabelę.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207-pl.png" alt="Okno Prześlij plik CSV z polami Typ danych, Plik, Rozgranicznik, O konflikcie, Zamień wszystko i Automatyczne generowanie identyfikatora"><figcaption><p>Okno <strong>Prześlij plik CSV</strong> z wartościami domyślnymi: rozgranicznik <code>;</code> i <strong>O konflikcie</strong> REPLACE.</p></figcaption></figure>

| Pole | Znaczenie | Domyślnie |
|------|-----------|-----------|
| **Typ danych** | Tabela, do której wczytywane są dane. | – |
| **Plik** | Plik CSV do przesłania. | – |
| **Rozgranicznik** | Znak oddzielający kolumny w pliku (`;` lub `,`). Wybierz ten, którego używa Twój plik, w przeciwnym razie kolumny nie zostaną poprawnie rozdzielone. | `;` |
| **O konflikcie** | Co się dzieje, gdy wiersz o tym samym ID już istnieje. **REPLACE** nadpisuje istniejący wiersz; **IGNORE** zachowuje istniejący wiersz i dodaje tylko nowe. | REPLACE |
| **Zamień wszystko** | Usuwa istniejące dane tabeli przed wczytaniem, tak aby po wczytaniu tabela zawierała dokładnie zawartość pliku. Używaj tylko do pełnego odświeżenia; starych danych nie można przywrócić. | Wyłączone |
| **Automatyczne generowanie identyfikatora** | DocBits tworzy identyfikatory wierszy samodzielnie zamiast odczytywać je z pliku. | Wyłączone |

## Ustawienia

Kliknij **Ustawienia** (ikona koła zębatego) w lewym dolnym rogu panelu źródeł danych. Nie ma przycisku zapisu: każda zmiana jest zapisywana natychmiast.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207-pl.png" alt="Karta Ustawienia z przełącznikiem BOD dostawcy i asystentem usuwania zamówień zakupu z otwartą listą Usuń zamówienie zakupu po"><figcaption><p>Karta <strong>Ustawienia</strong> z otwartą listą <strong>Usuń zamówienie zakupu po</strong>. Nic nie wybrano i nic nie zapisano.</p></figcaption></figure>

### BOD dostawcy

**Zezwól na synchronizację wielu kont dostawców** – określa, co się dzieje, gdy BOD dostawcy zawiera kilka elementów `<FinancialParty>` (zwykle dlatego, że dostawca ma kilka numerów IBAN lub kont bankowych).

* **Włączone**: wszystkie wpisy `<FinancialParty>` są zapisywane, dzięki czemu dla dostawcy można przechowywać kilka atrybutów finansowych.
* **Wyłączone** (domyślnie): zapisywany jest tylko ostatni element `<FinancialParty>`; wcześniejsze (na przykład dodatkowe numery IBAN) są ignorowane.

Ustawienie dotyczy BOD-ów importowanych po zmianie. Włącz je tylko wtedy, gdy walidujesz względem kilku kont bankowych dostawcy.

### Asystent usuwania zamówień zakupu

**Usuń zamówienie zakupu po** – utrzymuje niewielki zbiór zamówień zakupu, automatycznie usuwając stare, zamknięte zamówienia.

* **Opcje**: 3 miesiące, 6 miesięcy, 1, 2, 3, 4 lub 5 lat (w niektórych wersjach pierwsze dwie opcje są wyświetlane jako 90D i 180D).
* **Domyślnie**: 6 miesięcy. Dotyczy to również organizacji, które nigdy nie zmieniły tego ustawienia.
* **Co jest usuwane**: zamówienia zakupu (wraz z pozycjami) o statusie *closed*, gdy ostatnia zmiana zamówienia jest starsza niż wybrany okres. Otwarte zamówienia nigdy nie są usuwane.
* **Kiedy**: kontrola uruchamia się automatycznie co 12 godzin.
* **Skutek**: usunięcie jest trwałe; usuniętych zamówień nie można przywrócić i nie są już dostępne do dopasowania PO.

{% hint style="warning" %}
Wybierz okres dłuższy niż czas, w którym mogą jeszcze nadejść faktury do danego zamówienia. Jeśli faktura nadejdzie po usunięciu jej zamkniętego zamówienia, DocBits nie może jej do tego zamówienia dopasować.
{% endhint %}

## Samouczki wideo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/pl.mp4" %}
Źródła danych podstawowych, listy wartości i ustawienia danych podstawowych w DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Samouczek wideo: Lookup Master Data
{% endembed %}
