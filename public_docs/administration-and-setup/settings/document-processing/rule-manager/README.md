# Zarządzanie regułami

Rule Management określa, co robi DocBits, gdy faktura nie zgadza się ze swoim zamówieniem zakupu (PO): na przykład gdy różnią się ilość, cena jednostkowa, dodatkowe opłaty lub podatek. Zestaw reguł opisuje dla każdego rodzaju różnicy, czy wartości z faktury są akceptowane, czy zamiast nich używa się wartości z PO, oraz jak pozostała różnica jest przekazywana w eksporcie (na przykład jako opłata pozycji albo nota obciążeniowa/uznaniowa).

Używaj go przy eksporcie do ERP, gdy proces wymaga zdefiniowanej obsługi odchyleń od PO. Zestawy reguł edytują administratorzy, zwykle razem z osobą odpowiedzialną za mapowanie eksportu do ERP. Zestaw reguł jest plikiem TOML: można go wybrać jako plik mapowania eksportu M3 (zobacz [Eksport](../export/README.md), opcja **Select TOML**), więc steruje też tym, co jest wysyłane do ERP.

## Gdzie to znaleźć

**Ustawienia** → **Przetwarzanie dokumentów** → **Wyszukaj dane główne** → **Zarządzanie regułami** (obok **Lista wartości**). Jeśli pozycja nie jest widoczna, administrator może sprawdzić, czy moduł Rule Management jest włączony w **Ustawienia** → **Moduł**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-pl.png" alt="Lista Rule Management z przyciskiem New; nazwy zestawów reguł są ukryte"><figcaption><p>Lista Rule Management. Skonfigurowane nazwy są ukryte w tym przykładzie.</p></figcaption></figure>

## Lista zestawów reguł

| Kolumna | Znaczenie |
| --- | --- |
| **Nazwa** | Nazwa zestawu reguł. Pozycje z pomarańczową etykietą **Domyślny** to szablony dostarczane z DocBits. |
| **Opis** | Krótkie podsumowanie tego, czym zajmuje się zestaw reguł. |
| **Ostatnia Modyfikacja Przez** | Użytkownik, który ostatnio zmienił zestaw reguł. |
| **Ostatnia Modyfikacja:** | Czas ostatniej zmiany. |
| **Akcje** | Menu wiersza (trzy kropki) oferuje **Redagować**, **Duplikat** i **Usuwać**. **Usuwać** nie jest dostępne dla wierszy **Domyślny**. |

**Nazwa** i **Opis** można sortować i filtrować; lista pokazuje 25 wierszy na stronę.

Kliknij **Nowy**, aby utworzyć zestaw reguł. Nowy zestaw zaczyna od szablonu domyślnego, jeśli jest dostępny; przed zapisaniem wymagane jest **Nazwa**. Kliknij wiersz (lub wybierz **Redagować**), aby otworzyć edytor.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-pl.png" alt="Lista Zarządzanie regułami z otwartym menu wiersza z pozycjami Redagować, Duplikat i Usuwać"><figcaption><p>Menu wiersza zestawu reguł: Redagować, Duplikat i Usuwać.</p></figcaption></figure>

{% hint style="info" %}
Szablony **Domyślny** są tylko do odczytu: otwierają się jako „Wyświetl Szablon”, ich pola wyboru reguł oraz **Zapisz** są wyłączone i nie można ich usunąć. Aby dostosować szablon, zduplikuj go. Kopia otrzymuje nazwę z sufiksem „(Copy)” i można ją swobodnie edytować.
{% endhint %}

## Edytor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-pl.png" alt="Edytor reguł z polami Nazwa i Opis, wierszem Dodaj regułę z listą Sekcja, tabelą reguł z kolumnami Aktywny, Nazwa, Sekcja i Akcje oraz plikiem TOML po prawej"><figcaption><p>Edytor reguł (szablon domyślny, tylko do odczytu): reguły po lewej, plik TOML po prawej.</p></figcaption></figure>

* **Nazwa** i **Opis** identyfikują zestaw reguł na liście.
* **Dodaj regułę**: wpisz nazwę reguły, wybierz **Sekcja**, której dotyczy (**Linie kosztów**, **Linie podatkowe**, **Position Lines**, **Opłaty za linię** lub **Opłaty za nagłówek**), i kliknij **Dodaj regułę**. Sekcja **Position Lines** jest w tabeli reguł wyświetlana jako **Linie pokwitowań**.
* Tabela reguł pokazuje każdą regułę z polem wyboru **Aktywny**, **Nazwa** i **Sekcja** oraz menu **Akcje** (trzy kropki) z opcją **Delete** dla reguły. Reguły, które nie są aktywne, nie są stosowane.
* Kliknij regułę, aby ją zaznaczyć. Przycisk **Dodaj regułę** zmienia się wtedy na **Update Rule** (z **Cancel**) i otwierają się panele **Kryteria** i **Akcje** dla tej reguły (zobacz poniżej).
* Panel **Plik TOML** pokazuje pełną konfigurację zestawu reguł jako tekst. Dodawane reguły są do niego zapisywane; zaawansowani użytkownicy mogą edytować go bezpośrednio.
* **Zapisz** zapisuje zestaw reguł.
* **Test eksportu Json** otwiera panel testowy: wpisz **Document id** i kliknij **Test**. Pokazuje JSON eksportu, który dokument aktualnie generuje przy konfiguracji eksportu zapisanej dla jego typu dokumentu. Zmiany reguł pojawiają się tam dopiero po zapisaniu TOML i przypisaniu go w ustawieniach eksportu (**Select TOML**); niezapisane zmiany w edytorze nie są używane. Przycisk działa także dla szablonów **Domyślny**, dzięki czemu możesz sprawdzić ich JSON eksportu, zanim duplikujesz jeden z nich.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-pl.png" alt="Panel testowy obok pliku TOML z polem Document id i przyciskiem Test"><figcaption><p>Panel testowy otwiera się obok pliku TOML: wpisz identyfikator dokumentu i kliknij Test.</p></figcaption></figure>

Przetestuj na dokumencie reprezentującym konfigurowane odchylenie, zanim zaczniesz polegać na zmienionym zestawie reguł w produkcji.

## Jak zbudowane są reguły

Każda reguła składa się z kryteriów i akcji, edytowanych w panelach **Kryteria** i **Akcje** po zaznaczeniu reguły.

* **Kryteria** decydują, kiedy reguła ma zastosowanie. Wybierz wartość do porównania (na przykład ilość, cenę jednostkową lub opłatę za jednostkę), **Typ porównania** (**Różnica** lub **Value**) i **Operator porównania** (**Równy**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**), a następnie wpisz **Wartość**. Wybór **Approved** / **Rejected** jest oferowany tylko dla **Outside tolerance**. Pojedyncze kryteria można usuwać z tabeli kryteriów.
* **Akcje** określają, co zrobić, gdy kryteria są spełnione: wybierz **Typ akcji** (użyj pozycji przyjęcia, pozycji kosztowej, opłaty nagłówka, opłaty pozycji lub pozycji podatkowej albo utwórz odpowiedni wpis noty obciążeniowej lub uznaniowej; nota uznaniowa także pozycja podatkowa). W zależności od akcji możesz ustawić wartości takie jak ilość, cena jednostkowa, kwota, element kosztowy, kolejność, konto księgowe, tekst dokumentu księgowego oraz **Dimension 1** do **Dimension 7**, a opcjonalnie włączyć **Add condition expression**, aby dodatkowo ograniczyć akcję.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-pl.png" alt="Panele Kryteria i Akcje zaznaczonej reguły pod tabelą reguł"><figcaption><p>Panele Kryteria i Akcje zaznaczonej reguły.</p></figcaption></figure>

Plik TOML zawiera też blok metadanych (wersja, rewizja, autor, opis, czas utworzenia i aktualizacji) oraz konfigurację eksportu, która mapuje pola DocBits na pola eksportu (nagłówek, pozycje podatkowe, opłaty nagłówka zamówienia, pozycje przyjęcia, opłaty pozycji zamówienia, pozycje kosztowe, nota obciążeniowa i uznaniowa). Konfigurację eksportu zmieniaj wyłącznie razem z osobami odpowiedzialnymi za eksport do ERP.

## Przykłady

[TransactionConfig Pro Template](transactionconfig-pro-template/README.md) przedstawia 18 ilustracyjnych przypadków (ilość, cena jednostkowa, opłaty i podatek, każdy w granicach tolerancji lub poza nią, zatwierdzony lub odrzucony) z przykładowymi liczbami.

## Ryzyka

* Zestawy reguł wpływają na wyniki PO matchingu i na to, co jest eksportowane do ERP. Błędna reguła może prowadzić do błędnych kwot lub dokumentów w systemie docelowym.
* To, czy różnica stanie się notą obciążeniową, notą uznaniową, opłatą pozycji, czy nic, zależy od zestawu reguł i mapowania eksportu. Uzgodnij zamierzone ujęcie księgowe z działem finansów.
* Usunięcie zestawu reguł (lub pojedynczej reguły) działa natychmiast; nie ma monitu o potwierdzenie. Jeśli możesz go jeszcze potrzebować, najpierw zduplikuj zestaw reguł.
