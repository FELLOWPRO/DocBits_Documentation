# Zarządzanie regułami

Rule Management określa, co robi DocBits, gdy faktura nie zgadza się ze swoim zamówieniem zakupu (PO): na przykład gdy różnią się ilość, cena jednostkowa, dodatkowe opłaty lub podatek. Zestaw reguł opisuje dla każdego rodzaju różnicy, czy wartości z faktury są akceptowane, czy zamiast nich używa się wartości z PO, oraz jak pozostała różnica jest przekazywana w eksporcie (na przykład jako opłata pozycji albo nota obciążeniowa/uznaniowa).

Używaj go przy eksporcie do ERP, gdy proces wymaga zdefiniowanej obsługi odchyleń od PO. Zestawy reguł edytują administratorzy, zwykle razem z osobą odpowiedzialną za mapowanie eksportu do ERP. Zestaw reguł jest plikiem TOML: można go wybrać jako plik mapowania eksportu M3 (zobacz [Eksport](../export.md), opcja **Select TOML**), więc steruje też tym, co jest wysyłane do ERP.

## Gdzie to znaleźć

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management** (obok **List of Values**). Jeśli pozycja nie jest widoczna, administrator może sprawdzić, czy moduł Rule Management jest włączony w **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-pl.png" alt="Lista Rule Management z przyciskiem New; nazwy zestawów reguł są ukryte"><figcaption><p>Lista Rule Management. Skonfigurowane nazwy są ukryte w tym przykładzie.</p></figcaption></figure>

## Lista zestawów reguł

| Kolumna | Znaczenie |
| --- | --- |
| **Name** | Nazwa zestawu reguł. Pozycje z pomarańczową etykietą **Default** to szablony dostarczane z DocBits. |
| **Description** | Krótkie podsumowanie tego, czym zajmuje się zestaw reguł. |
| **Last Modified By** | Użytkownik, który ostatnio zmienił zestaw reguł. |
| **Last Modified At** | Czas ostatniej zmiany. |
| **Actions** | Menu wiersza (trzy kropki) oferuje **Edit**, **Duplicate** i **Delete**. **Delete** nie jest dostępne dla wierszy **Default**. |

**Name** i **Description** można sortować i filtrować; lista pokazuje 25 wierszy na stronę.

Kliknij **New**, aby utworzyć zestaw reguł. Nowy zestaw zaczyna od szablonu domyślnego, jeśli jest dostępny; przed zapisaniem wymagane jest **Name**. Kliknij wiersz (lub wybierz **Edit**), aby otworzyć edytor.

{% hint style="info" %}
Szablony **Default** są tylko do odczytu: otwierają się jako „View Template”, ich pola wyboru reguł, **Save** i **Test Export Json** są wyłączone i nie można ich usunąć. Aby dostosować szablon, zduplikuj go. Kopia otrzymuje nazwę z sufiksem „(Copy)” i można ją swobodnie edytować.
{% endhint %}

## Edytor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-pl.png" alt="Edytor reguł z polami Name i Description, wierszem Add Rule z listą Section, tabelą reguł z kolumnami Active, Name i Section oraz plikiem TOML po prawej"><figcaption><p>Edytor reguł: reguły po lewej, plik TOML po prawej.</p></figcaption></figure>

* **Name** i **Description** identyfikują zestaw reguł na liście.
* **Add Rule**: wpisz nazwę reguły, wybierz **Section**, której dotyczy (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** lub **Header Charges**), i kliknij **Add Rule**. Sekcja **Position Lines** jest w tabeli reguł wyświetlana jako **Receipt Lines**.
* Tabela reguł pokazuje każdą regułę z polem wyboru **Active**, **Name** i **Section** oraz menu **Actions** (trzy kropki) z opcją **Delete** dla reguły. Reguły, które nie są aktywne, nie są stosowane.
* Kliknij regułę, aby ją zaznaczyć. Przycisk **Add Rule** zmienia się wtedy na **Update Rule** (z **Cancel**) i otwierają się panele **Criteria** i **Actions** dla tej reguły (zobacz poniżej).
* Panel **TOML-File** pokazuje pełną konfigurację zestawu reguł jako tekst. Dodawane reguły są do niego zapisywane; zaawansowani użytkownicy mogą edytować go bezpośrednio.
* **Save** zapisuje zestaw reguł.
* **Test Export Json** otwiera panel testowy: wpisz **Document id** i kliknij **Test**. Pokazuje JSON eksportu, który dokument aktualnie generuje przy konfiguracji eksportu zapisanej dla jego typu dokumentu. Zmiany reguł pojawiają się tam dopiero po zapisaniu TOML i przypisaniu go w ustawieniach eksportu (**Select TOML**); niezapisane zmiany w edytorze nie są używane. Przycisk jest wyłączony dla szablonów **Default**.

Przetestuj na dokumencie reprezentującym konfigurowane odchylenie, zanim zaczniesz polegać na zmienionym zestawie reguł w produkcji.

## Jak zbudowane są reguły

Każda reguła składa się z kryteriów i akcji, edytowanych w panelach **Criteria** i **Actions** po zaznaczeniu reguły.

* **Criteria** decydują, kiedy reguła ma zastosowanie. Wybierz wartość do porównania (na przykład ilość, cenę jednostkową lub opłatę za jednostkę), **Comparison Type** (**Difference** lub **Value**) i **Comparison Operator** (**Equal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**), a następnie wpisz **Value**. Wybór **Approved** / **Rejected** jest oferowany tylko dla **Outside tolerance**. Pojedyncze kryteria można usuwać z tabeli kryteriów.
* **Actions** określają, co zrobić, gdy kryteria są spełnione: wybierz **Action Type** (użyj pozycji przyjęcia, pozycji kosztowej, opłaty nagłówka, opłaty pozycji lub pozycji podatkowej albo utwórz odpowiedni wpis noty obciążeniowej lub uznaniowej; nota uznaniowa także pozycja podatkowa). W zależności od akcji możesz ustawić wartości takie jak ilość, cena jednostkowa, kwota, element kosztowy, kolejność, konto księgowe, tekst dokumentu księgowego oraz **Dimension 1** do **Dimension 7**, a opcjonalnie włączyć **Add condition expression**, aby dodatkowo ograniczyć akcję.

Plik TOML zawiera też blok metadanych (wersja, rewizja, autor, opis, czas utworzenia i aktualizacji) oraz konfigurację eksportu, która mapuje pola DocBits na pola eksportu (nagłówek, pozycje podatkowe, opłaty nagłówka zamówienia, pozycje przyjęcia, opłaty pozycji zamówienia, pozycje kosztowe, nota obciążeniowa i uznaniowa). Konfigurację eksportu zmieniaj wyłącznie razem z osobami odpowiedzialnymi za eksport do ERP.

## Przykłady

[TransactionConfig Pro Template](transactionconfig-pro-template/README.md) przedstawia 18 ilustracyjnych przypadków (ilość, cena jednostkowa, opłaty i podatek, każdy w granicach tolerancji lub poza nią, zatwierdzony lub odrzucony) z przykładowymi liczbami.

## Ryzyka

* Zestawy reguł wpływają na wyniki PO matchingu i na to, co jest eksportowane do ERP. Błędna reguła może prowadzić do błędnych kwot lub dokumentów w systemie docelowym.
* To, czy różnica stanie się notą obciążeniową, notą uznaniową, opłatą pozycji, czy nic, zależy od zestawu reguł i mapowania eksportu. Uzgodnij zamierzone ujęcie księgowe z działem finansów.
* Usunięcie zestawu reguł (lub pojedynczej reguły) działa natychmiast; nie ma monitu o potwierdzenie. Jeśli możesz go jeszcze potrzebować, najpierw zduplikuj zestaw reguł.
