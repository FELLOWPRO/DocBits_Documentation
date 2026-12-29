# Kolumny i poprawki

[AI Table](README.md) · [Structured Output dla tabel](structured-output.md)

## Zmiana kolumny

### Wybierz właściwą kolumnę (ponowne mapowanie)

Użyj tej funkcji, gdy wartość znajduje się w złej kolumnie, na przykład kwota netto jest w kolumnie *Całkowita kwota* albo *Ilość* jest pusta, chociaż faktura ją zawiera.

1. Kliknij **nazwę kolumny** w nagłówku.
2. Wybierz skonfigurowaną kolumnę tabeli, do której wartości naprawdę należą.

<figure><img src="../../../.gitbook/assets/ai-table-map-column-pl.png" alt="Lista nazw kolumn otwarta nad kolumną Opis"><figcaption><p>Kliknij nazwę kolumny i wybierz kolumnę, którą ma być. Przewiń listę, aby zobaczyć każdą skonfigurowaną kolumnę tabeli.</p></figcaption></figure>

DocBits od razu formatuje tabelę na nowo, tylko dla tego dokumentu. Jeśli wybrana kolumna jest już używana przez inną kolumnę, okno dialogowe *Zmapować "…"?* ostrzega, że tamta kolumna stanie się niezmapowana. Potwierdź, aby kontynuować; tamta kolumna pokazuje wtedy ikonę błędu *Wybierz kolumnę do mapowania z listy rozwijanej*, abyś mógł wybrać kolumnę także dla niej.

### Menu trzech kropek

<figure><img src="../../../.gitbook/assets/ai-table-column-menu-pl.png" alt="Menu trzech kropek z pozycjami Usuń kolumnę i Extract From"><figcaption><p>Menu trzech kropek kolumny, tutaj Opis. Otwiera się w lewo, poniżej trzech kropek tej kolumny.</p></figcaption></figure>

| Pozycja | Co robi |
| --- | --- |
| **Usuń kolumnę** | Ukrywa kolumnę. Potwierdzenie informuje: *Zmiany zostaną odrzucone*; wybierz **Zrobione**. Tabela jest odbudowywana bez tej kolumny. Aby przywrócić ukryte kolumny, użyj **Przywróć kolumnę tabeli** na pasku narzędzi w stopce. |
| **Wyłącz kolumnę** | Dla kolumny dodanej przez Ciebie: ukrywa ją bez ponownego uruchamiania AI. |
| **Formatowanie kwoty** | Tylko dla kolumn z kwotami. Wybierz, jak odczytywać liczby (separatory dziesiętny i tysięcy). **Automatyczny** pozwala DocBits zdecydować. |
| **Extract From** | Informuje AI, że wartość ma pochodzić z wiersza **Above** (powyżej) lub **Below** (poniżej) etykiety kolumny. Pozostaw puste, jeśli wartość znajduje się w zwykłym miejscu. |

### Pasek narzędzi w stopce

<figure><img src="../../../.gitbook/assets/ai-table-footer-toolbar-pl.png" alt="Ikony paska narzędzi w stopce dla tabeli"><figcaption><p>Ikony tabeli w stopce ekranu walidacji, od lewej do prawej.</p></figcaption></figure>

| Ikona (podpowiedź) | Co robi |
| --- | --- |
| **Przejdź do widoku ekstrakcji tabeli** | Otwiera klasyczne szkolenie tabeli. Jeśli dokument ma tabelę AI, DocBits ostrzega: *Tabela została już wyodrębniona przez sztuczną inteligencję. Czy chcesz ją wytrenować ręcznie? Po zapisaniu reguł zostaną one użyte jako pierwsze, a sztuczna inteligencja wyodrębni tabelę tylko wtedy, gdy nie znajdzie żadnych wierszy. Zapisane reguły tabel mają zastosowanie do wszystkich dokumentów tego typu w Twojej organizacji, które DocBits rozpoznaje jako mające ten sam układ, nawet jeśli pochodzą od innych dostawców.* |
| **Dodaj puste kolumny mapowane** | Otwiera **Ustawienia kolumn**, aby dodać skonfigurowane kolumny, których AI nie wypełniła, i wpisać wartości ręcznie. |
| **Pokaż kolumny niemapowane** / **Ukryj kolumny niemapowane** | Pokazuje lub ukrywa kolumny zwrócone przez AI, które nie są zmapowane na skonfigurowaną kolumnę. Domyślnie są ukryte. Wybór jest zapisywany z dokumentem. Dopóki te kolumny są pokazane, niezmapowana kolumna zawierająca wartości może wstrzymać dokument. Zmapuj kolumnę, ponownie ukryj kolumny niemapowane albo użyj opcji **Ignoruj walidację tabeli**. Puste kolumny i kolumny usunięte przez Ciebie nie blokują dokumentu. |
| **Ekstrakcja tabeli bloków dla tego dostawcy** | Wyłącza ekstrakcję tabeli dla tego układu, a nie dla nazwy dostawcy. Blokada obowiązuje dla wszystkich dokumentów tego samego typu w Twojej organizacji, które DocBits przypisuje do tego układu, także dla dokumentów innych dostawców. |
| **Usuń tabelę** | Czyści tabelę w edytorze. |
| **Dodaj nową kolumnę tabeli** | Dodaje własną kolumnę. Tylko dla administratorów. |
| **Dodaj nowy wiersz tabeli** | Dodaje pusty wiersz. |
| **Ignoruj walidację tabeli** | Ignoruje walidację tabeli dla tego dokumentu. |
| **Przywróć kolumnę tabeli** | Przywraca każdą usuniętą kolumnę. |

<figure><img src="../../../.gitbook/assets/ai-table-columns-settings-pl.png" alt="Okno Ustawienia kolumn z dwiema listami"><figcaption><p>Ustawienia kolumn: przenieś kolumny z listy <em>Dostępne kolumny</em> do <em>Kolumny w tabeli</em> za pomocą przycisków strzałek, a następnie wybierz <strong>Zrobione</strong>.</p></figcaption></figure>

**Jak sprawdzić przesuniętą kolumnę?** · [Weryfikacja dokumentu](../../../practice/50-cases.md#set-2)
