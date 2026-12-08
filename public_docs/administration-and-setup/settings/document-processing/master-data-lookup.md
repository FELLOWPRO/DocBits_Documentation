---
description: Przeglądaj, wyszukuj, importuj i utrzymuj dane podstawowe, których DocBits używa do walidacji dokumentów, oraz określ, jak długo przechowywane są zamknięte zamówienia zakupu.
---

# Wyszukiwanie danych podstawowych

**Lookup Master Data** (Wyszukiwanie danych podstawowych) to miejsce, w którym przeglądasz i utrzymujesz dane referencyjne, z którymi DocBits porównuje wartości wyodrębnione z dokumentów: dostawców, zamówienia zakupu, przyjęcia towaru oraz własne listy. Dokładne dane podstawowe sprawiają, że dopasowanie PO, walidacja dostawców i automatyczne uzupełnianie pól działają niezawodnie. Otwórz stronę z poziomu **Settings → Document Processing → Lookup Master Data** (grupa na pasku bocznym **Document Processing**). Strona jest dostępna tylko dla administratorów.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-pl.png" alt="Wyszukiwanie danych podstawowych: źródła i tabela dostawców z ukrytymi wartościami."><figcaption><p>Wyszukiwanie danych podstawowych: źródła i tabela dostawców z ukrytymi wartościami.</p></figcaption></figure>

Powiązane strony w tym samym menu: [Listy wartości](list-of-values.md) i [Zarządzanie regułami](rule-manager/README.md).

## Źródła danych

Panel po lewej stronie grupuje dane podstawowe w cztery kategorie. Każda grupa zawiera po jednej tabeli dla każdego typu danych podstawowych.

| Źródło | Co zawiera | Co możesz zrobić |
|--------|------------|------------------|
| **BOD Input data** | Dane otrzymane z Twojego systemu ERP jako komunikaty BOD: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery i Receive Delivery Lines. | Przeglądać i wyszukiwać. Zawartość jest wypełniana przez import BOD, zobacz [Importowanie danych podstawowych](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP API Data** | Dane z Twoich własnych punktów końcowych API ([Własne dane podstawowe](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | Ikona koła zębatego jest widoczna tylko wtedy, gdy moduł **Custom Master Data** jest aktywny (**Settings → Document Processing → Module → Document Integration**). Otwiera okno **Custom Master Data** z przyciskami **Create Template** i **Create Endpoint**. |
| **Imported** | Tabele, które sam wczytujesz jako pliki CSV. | Kliknij **+**, aby otworzyć okno **Upload CSV** (zobacz poniżej). |
| **DocBits Master Data** | Dane podstawowe utrzymywane w DocBits, na przykład Supplier_item_number_mapping_2 i Customer_item_alias. | Przeglądać i wyszukiwać. |

## Tabela danych

Wybranie tabeli otwiera ją po prawej stronie. Karty można zamykać i zmieniać ich kolejność metodą przeciągnij i upuść.

* **Search by column** i **Search String** – wybierz kolumnę (lista zawiera wszystkie kolumny tabeli) i wpisz szukany tekst. Dzięki temu poznasz dokładne nazwy kolumn danej tabeli.
* **Nagłówki kolumn** – sortuj za pomocą strzałek; menu kolumny oferuje dalsze opcje.
* **Stronicowanie** – elementy sterujące: pierwsza, poprzednia, następna i ostatnia strona.
* **Actions** – menu z czterema pozycjami:
  * **Download as CSV** – eksportuje tabelę.
  * **Update alias** – wybierz tabelę (**Select Table**) i wpisz **Alias**, czyli nazwę wyświetlaną, aby użytkownicy rozpoznawali tabelę.
  * **Hide Empty Columns** – ukrywa kolumny bez wartości, dzięki czemu szerokie tabele są czytelniejsze.
  * **Update custom column label** – nadaje ogólnym kolumnom (na przykład Custom Field 1 / `custom_field_1`) czytelny nagłówek. Zmienia to tylko wyświetlaną etykietę, nie dane.

## Wczytywanie pliku CSV

Użyj **+** obok **Imported**, aby wczytać własną tabelę.

| Pole | Znaczenie | Domyślnie |
|------|-----------|-----------|
| **Data Type** | Tabela, do której wczytywane są dane. | – |
| **File** | Plik CSV do przesłania. | – |
| **Delimiter** | Znak oddzielający kolumny w pliku (`;` lub `,`). Wybierz ten, którego używa Twój plik, w przeciwnym razie kolumny nie zostaną poprawnie rozdzielone. | `;` |
| **On Conflict** | Co się dzieje, gdy wiersz o tym samym ID już istnieje. **REPLACE** nadpisuje istniejący wiersz; **IGNORE** zachowuje istniejący wiersz i dodaje tylko nowe. | REPLACE |
| **Replace All** | Usuwa istniejące dane tabeli przed wczytaniem, tak aby po wczytaniu tabela zawierała dokładnie zawartość pliku. Używaj tylko do pełnego odświeżenia; starych danych nie można przywrócić. | Wyłączone |
| **Auto Generate Id** | DocBits tworzy identyfikatory wierszy samodzielnie zamiast odczytywać je z pliku. | Wyłączone |

## Ustawienia

Kliknij **Settings** (ikona koła zębatego) w lewym dolnym rogu panelu źródeł danych. Nie ma przycisku zapisu: każda zmiana jest zapisywana natychmiast.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-pl.png" alt="Ustawienia synchronizacji dostawców i okresu przechowywania zamówień zakupu."><figcaption><p>Ustawienia synchronizacji dostawców i okresu przechowywania zamówień zakupu.</p></figcaption></figure>

### BOD dostawcy

**Allow Multiple Supplier Accounts Sync** – określa, co się dzieje, gdy BOD dostawcy zawiera kilka elementów `<FinancialParty>` (zwykle dlatego, że dostawca ma kilka numerów IBAN lub kont bankowych).

* **Włączone**: wszystkie wpisy `<FinancialParty>` są zapisywane, dzięki czemu dla dostawcy można przechowywać kilka atrybutów finansowych.
* **Wyłączone** (domyślnie): zapisywany jest tylko ostatni element `<FinancialParty>`; wcześniejsze (na przykład dodatkowe numery IBAN) są ignorowane.

Ustawienie dotyczy BOD-ów importowanych po zmianie. Włącz je tylko wtedy, gdy walidujesz względem kilku kont bankowych dostawcy.

### Asystent usuwania zamówień zakupu

**Delete Purchase Order After** – utrzymuje niewielki zbiór zamówień zakupu, automatycznie usuwając stare, zamknięte zamówienia.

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
