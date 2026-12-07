# Zarządzanie regułami

Rule Management określa, co robi DocBits, gdy faktura nie zgadza się ze swoim zamówieniem zakupu (PO): na przykład gdy różnią się ilość, cena jednostkowa, dodatkowe opłaty lub podatek. Zestaw reguł opisuje dla każdego rodzaju różnicy, czy wartości z faktury są akceptowane, czy zamiast nich używa się wartości z PO, oraz jak pozostała różnica jest przekazywana w eksporcie (na przykład jako opłata pozycji albo nota obciążeniowa/uznaniowa).

Używaj go przy eksporcie do ERP, gdy proces wymaga zdefiniowanej obsługi odchyleń od PO. Zestawy reguł edytują administratorzy, zwykle razem z osobą odpowiedzialną za mapowanie eksportu do ERP.

## Gdzie to znaleźć

**Ustawienia** → **Przetwarzanie dokumentów** → **Lookup Master Data** → **Rule Management**. Jeśli pozycja nie jest widoczna, administrator może sprawdzić, czy moduł Rule Management jest włączony w **Ustawienia** → **Moduł**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-pl.png" alt="Lista Rule Management z przyciskiem New; nazwy zestawów reguł są ukryte"><figcaption><p>Lista Rule Management. Skonfigurowane nazwy są ukryte w tym przykładzie.</p></figcaption></figure>

## Lista zestawów reguł

| Kolumna | Znaczenie |
| --- | --- |
| **Nazwa** | Nazwa zestawu reguł. Pozycje oznaczone tagiem **domyślny** to szablony dostarczane z DocBits. |
| **Opis** | Krótkie podsumowanie tego, czym zajmuje się zestaw reguł. |
| **Ostatnia modyfikacja przez** | Użytkownik, który ostatnio zmienił zestaw reguł. |
| **Ostatnia modyfikacja** | Czas ostatniej zmiany. |
| **Akcje** | Edycja, duplikowanie lub usuwanie zestawu reguł. |

Kliknij **New**, aby utworzyć zestaw reguł. Nowy zestaw zaczyna od szablonu domyślnego, jeśli jest dostępny. Kliknij nazwę (lub wybierz edycję), aby otworzyć edytor.

{% hint style="info" %}
Szablony **domyślne** są tylko do odczytu: nie można zapisać w nich zmian ani ich usunąć. Aby dostosować szablon, zduplikuj go. Kopia otrzymuje nazwę z sufiksem „(Copy)” i można ją swobodnie edytować.
{% endhint %}

## Edytor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-pl.png" alt="Edytor reguł z polami Name i Description, wierszem Add Rule z listą Section, tabelą reguł z kolumnami Active, Name i Section oraz plikiem TOML po prawej"><figcaption><p>Edytor reguł: reguły po lewej, plik TOML po prawej.</p></figcaption></figure>

* **Name** i **Description** identyfikują zestaw reguł na liście.
* **Add Rule**: wpisz nazwę reguły, wybierz **Section**, której dotyczy (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** lub **Header Charges**), i kliknij **Add Rule**.
* Tabela reguł pokazuje każdą regułę z przełącznikiem **Active**, **Name** i **Section**. Reguły, które nie są aktywne, nie są stosowane.
* Panel **TOML-File** pokazuje pełną konfigurację zestawu reguł jako tekst. Dodawane reguły są do niego zapisywane; zaawansowani użytkownicy mogą edytować go bezpośrednio.
* **Save** zapisuje zestaw reguł.
* **Test Export Json** otwiera panel testowy: wpisz **Document id** i kliknij **Test**, aby zobaczyć wynik eksportu tego dokumentu z bieżącym zestawem reguł.

Przetestuj na dokumencie reprezentującym konfigurowane odchylenie, zanim zaczniesz polegać na zmienionym zestawie reguł w produkcji.

## Jak zbudowane są reguły

Każda reguła składa się z warunków i akcji.

* **Warunki** porównują wartość z faktury z oczekiwaną wartością z PO za pomocą operatora (równe, większe niż, większe lub równe, mniejsze niż, mniejsze lub równe, w granicach tolerancji, poza tolerancją) oraz statusu zatwierdzenia (**approved**, **rejected** lub **any**).
* **Akcje** określają, co zrobić, gdy warunki są spełnione: użyć pozycji przyjęcia, pozycji kosztowej, opłaty nagłówka, opłaty pozycji lub pozycji podatkowej albo utworzyć odpowiedni wpis noty obciążeniowej lub uznaniowej (pozycja przyjęcia, pozycja kosztowa, opłata nagłówka, opłata pozycji; nota uznaniowa także pozycja podatkowa).

Plik TOML zawiera też blok metadanych (wersja, rewizja, autor, opis, czas utworzenia i aktualizacji) oraz konfigurację eksportu, która mapuje pola DocBits na pola eksportu (nagłówek, pozycje podatkowe, opłaty nagłówka zamówienia, pozycje przyjęcia, opłaty pozycji zamówienia, pozycje kosztowe, nota obciążeniowa i uznaniowa). Konfigurację eksportu zmieniaj wyłącznie razem z osobami odpowiedzialnymi za eksport do ERP.

## Przykłady

[TransactionConfig Pro Template](transactionconfig-pro-template/README.md) przedstawia 18 ilustracyjnych przypadków (ilość, cena jednostkowa, opłaty i podatek, każdy w granicach tolerancji lub poza nią, zatwierdzony lub odrzucony) z przykładowymi liczbami.

## Ryzyka

* Zestawy reguł wpływają na wyniki PO matchingu i na to, co jest eksportowane do ERP. Błędna reguła może prowadzić do błędnych kwot lub dokumentów w systemie docelowym.
* To, czy różnica stanie się notą obciążeniową, notą uznaniową, opłatą pozycji, czy nic, zależy od zestawu reguł i mapowania eksportu. Uzgodnij zamierzone ujęcie księgowe z działem finansów.
* Usunięcie zestawu reguł usuwa jego konfigurację. Jeśli możesz go jeszcze potrzebować, najpierw go zduplikuj.
