# And

Użyj karty **And**, aby zdecydować, czy workflow powinien być kontynuowany po wyzwoleniu **When**. Dodaj potrzebne kontrole przed akcją **Then**. Każda karta pokazuje pola do wypełnienia, takie jak **Operator**, **Field Name** lub **Value**; zrzuty ekranu pokazują dostępne szablony kart, a nie gotowe reguły.

W **Workflow Builder** wybierz **Add Card** w sekcji **And...**. Wybierz kategorię po lewej stronie lub wpisz nazwę karty w polu **Search Card**. Wybierz podgląd karty, aby dodać ją do workflow. Możesz przewijać listę podglądu, aby zobaczyć więcej kart. Użyj **×**, aby zamknąć selektor bez wybierania kolejnej karty. Po skonfigurowaniu kart zapisz workflow. Zobacz [Workflow](../../), aby zapoznać się z otaczającymi krokami **When**, **And** i **Then**.

## Porównaj z zamówieniem zakupu

Użyj tych kart, aby porównać dane zamówienia lub faktury z zamówieniem zakupu, takie jak cena jednostkowa, obiecany termin dostawy, opłaty lub ilość. Wybierz pola, operator i ewentualną tolerancję, o które prosi wybrana karta. Aby poznać poszczególne karty, zobacz [Porównaj z zamówieniem zakupu](../../and/compare-with-purchase-order/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u035-pl.png" alt="Warunki porównania z zamówieniem zakupu."><figcaption><p>Warunki porównania z zamówieniem zakupu.</p></figcaption></figure>

## Pole dokumentu

Wybierz tę kategorię, aby sprawdzić pole wyboru lub stan pola, porównać pole z wartością lub porównać dwa pola. Wypełnij symbole zastępcze **Field Name** i **Operator** na wybranej karcie. Niektóre porównania wymagają również tolerancji. Zobacz [Pole dokumentu](../../and/document-field/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u036-pl.png" alt="Warunki pól dokumentu."><figcaption><p>Warunki pól dokumentu.</p></figcaption></figure>

## Data i godzina

Użyj **Date & Time**, aby porównać datę lub godzinę z zakresem, lub porównaj **Today** z wybraną datą. Wybierz **Operator** i wartości daty na karcie. Zobacz [Data i godzina](../../and/date-and-time/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u037-pl.png" alt="Warunki daty i godziny."><figcaption><p>Warunki daty i godziny.</p></figcaption></figure>

## Dokument

Użyj tych kart, gdy workflow powinien zależeć od **document type** lub **sub-organization**. Wybierz typ lub organizację wymienioną na karcie. Zobacz [Dokument](../../and/document/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u038-pl.png" alt="Warunki dokumentu."><figcaption><p>Warunki dokumentu.</p></figcaption></figure>

## Logika

Ta kategoria obejmuje kontrole z użyciem tabeli decyzyjnej, odpowiedzi HTTPS, dostępności modułu, podanej ceny artykułu, wartości losowej lub dwóch wartości. Otwórz konkretną kartę i wypełnij jej nazwane symbole zastępcze; na przykład karta HTTPS pyta o adres URL, metodę i akceptowany kod statusu. Zobacz [Logika](../../and/logic/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u039-pl.png" alt="Warunki logiczne."><figcaption><p>Warunki logiczne.</p></figcaption></figure>

## Status

Użyj **Status**, aby sprawdzić, czy dokument ma wybrany status lub czy jego status należy do wybranego zestawu. Wybierz **Operator** i **Status** na karcie. Zobacz [Status](../../and/status/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u040-pl.png" alt="Warunki statusu."><figcaption><p>Warunki statusu.</p></figcaption></figure>

## Tabela

Te karty sprawdzają wiersze tabeli dokumentu. Widoczne opcje obejmują kontrole dat, wzorce tekstu, okres przydatności i porównania między kolumnami. Wybierz nazwę tabeli i nazwę kolumny przed wybraniem operatora lub wzorca. Zobacz [Tabela](../../and/table/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u041-pl.png" alt="Warunki tabeli danych."><figcaption><p>Warunki tabeli danych.</p></figcaption></figure>

## Porównaj z ceną ofertową

Użyj tych kart, aby porównać artykuł z podanymi danymi cenowymi. Widoczne opcje obejmują identyfikator artykułu, typ dostawcy, identyfikator artykułu dostawcy, cenę jednostkową i jednostkę miary. **Operator** i symbole zastępcze danych zależą od wybranej karty.

<figure><img src="../../../../.gitbook/assets/prior-u042-pl.png" alt="Warunki cen ofertowych."><figcaption><p>Warunki cen ofertowych.</p></figcaption></figure>

## Osoba przypisana

Użyj **Assignee**, gdy warunek zależy od przypisanego użytkownika lub grupy. Wybierz, czy porównać z jednym użytkownikiem lub grupą, czy z wybranym zestawem. Zobacz [Osoba przypisana](../../and/assignee/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u043-pl.png" alt="Warunki przypisania."><figcaption><p>Warunki przypisania.</p></figcaption></figure>

[Szczegółowe karty porównawcze ofert i zachowanie Any/All](../quote-comparison-guide.md).
