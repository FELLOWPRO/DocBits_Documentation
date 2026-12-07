# Aktualizuj status zamówienia zakupu

**Aktualizacja dokumentu Status zamówienia zakupu** utrzymuje status zamówienia zakupu wyświetlany na tablicy rozdzielczej zgodny ze statusem zamówienia. Gdy zmienia się status powiązanego zamówienia zakupu, zmienia się razem z nim wartość **Statusu PO** dokumentu, dzięki czemu użytkownicy widzą na tablicy rozdzielczej, czy zamówienie jest nadal otwarte, odebrane lub zamknięte, bez otwierania dokumentu.

Przełącznik jest konfigurowany osobno dla każdego rodzaju dokumentu. Aby zobaczyć status zamówienia zakupu na tablicy rozdzielczej, odpowiednie pole musi być również dostępne i widoczne jako kolumna.

Do edycji ustawień rodzaju dokumentu potrzebny jest dostęp administratora. Zamówienie zakupu musi być powiązane z dokumentem, zanim jego status będzie mógł zostać zaktualizowany.

## Włącz ustawienie

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Znajdź rodzaj dokumentu używany dla dokumentów powiązanych z zamówieniem zakupu, na przykład **Faktura**, i wybierz zębatkę na jego karcie, aby otworzyć **Więcej Ustawień**.
3. Rozwiń sekcję **Zamówienie zakupu**. Znajdź **Aktualizacja dokumentu Status zamówienia zakupu** i włącz je. Ikona pomocy obok przełącznika wyjaśnia tę opcję w aplikacji.

<figure><img src="../../../../../../.gitbook/assets/dbdc700-document-types-pl-20261011.png" alt="Strona Typy dokumentów z kartą Faktura i zębatką Więcej Ustawień"><figcaption>Otwórz ustawienia rodzaju dokumentu, którego używasz.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/dbdc700-po-settings-pl-20261011.png" alt="Sekcja Zamówienie zakupu w Więcej Ustawień z przełącznikiem Aktualizacja dokumentu Status zamówienia zakupu"><figcaption>Przełącznik aktualizacji statusu w ustawieniach Zamówienie zakupu.</figcaption></figure>

## Wyświetl status zamówienia zakupu na tablicy rozdzielczej

1. Wróć na tablicę rozdzielczą i wybierz zębatkę nad tabelą dokumentów.
2. Otwórz **Ustawienia kolumn** z menu **Ustawienia zaawansowane**.
3. Wybierz **Dodaj pole z typu dokumentu**, wskaż rodzaj dokumentu i wyszukaj **Status PO**. Jeśli to pole jest dostępne, wybierz je, wskaż **Dodaj do widocznych kolumn**, a następnie wybierz **Zrobione**.

Okno kolumn zawiera sekcje **Ukryte kolumny** i **Widoczne kolumny**. Strzałki przenoszą wybraną kolumnę między nimi. Pełny przewodnik po kolumnach znajdziesz w artykule [Zmiana Kolumn Dokumentu](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md). Jeśli **Status PO** nie jest dostępny dla wybranego rodzaju dokumentu, poproś administratora o sprawdzenie konfiguracji jego pola i wyszukiwania; sam przełącznik wyświetlania nie tworzy brakującego pola.

<figure><img src="../../../../../../.gitbook/assets/dbdc700-dashboard-columns-pl-20261011.png" alt="Okno Ustawienia kolumn na tablicy rozdzielczej z sekcjami Ukryte kolumny, Widoczne kolumny i Dodaj pole z typu dokumentu"><figcaption>Wybierz, które kolumny mają pojawiać się na tablicy rozdzielczej.</figcaption></figure>

## Sprawdź wyszukiwanie zamówienia zakupu

W **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Pola → Ustawienia Danych Głównych** rozwiń **Wyszukaj dane główne**, a następnie **Order Header Lookup**. Sprawdź, czy wymagane mapowanie pól zamówienia zakupu istnieje i czy odpowiednie wyszukiwanie ma włączone **Automatyczne Wyzwalanie**, gdy potrzebne jest automatyczne wyszukiwanie. Poniższy zrzut ekranu pokazuje listę konfiguracji. Czerwony krzyżyk oznacza, że **Automatyczne Wyzwalanie** jest wyłączone dla danego wiersza.

<figure><img src="../../../../../../.gitbook/assets/dbdc700-lookup-po-header-pl-20261011.png" alt="Konfiguracja wyszukiwania Order Header Lookup ze statusem Przeszukiwalny i Automatyczne Wyzwalanie dla każdego pola"><figcaption>Sprawdź faktyczne wiersze wyszukiwania dla danego rodzaju dokumentu.</figcaption></figure>

Pomoc w konfigurowaniu wyszukiwania znajdziesz w artykule [Konfiguracja danych rozmytych z danymi głównymi](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Zweryfikuj na znanym dokumencie

Użyj dokumentu powiązanego z testowym zamówieniem zakupu. Zmień status tego zamówienia zakupu w zwykły sposób, odśwież tablicę rozdzielczą i sprawdź kolumnę **Status PO** dokumentu. Jeśli status nie aktualizuje się, sprawdź powiązanie dokumentu z zamówieniem zakupu, konfigurację wyszukiwania oraz to, czy pole zostało dodane na tablicę rozdzielczą.
