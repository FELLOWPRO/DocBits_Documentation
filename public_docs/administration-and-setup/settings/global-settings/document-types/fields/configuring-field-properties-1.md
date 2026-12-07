# Konfigurowanie właściwości pól

Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Pola** na karcie typu dokumentu. Obrazy pokazują pola faktury; identyfikatory techniczne, takie jak `invoice_id`, pozostają bez zmian. Zmiana dotyczy tylko tego typu dokumentu.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-overview-pl.png" alt="Właściwości pól: wymagane, tylko do odczytu, ukryte i wymuszona walidacja. Etykieta WYNIK MECZU oznacza tu próg dopasowania (Match Score), nie wynik sportowy."><figcaption><p>Właściwości pól: wymagane, tylko do odczytu, ukryte i wymuszona walidacja. Etykieta WYNIK MECZU oznacza tu próg dopasowania (Match Score), nie wynik sportowy.</p></figcaption></figure>

## Znajdź pole i zmień jego właściwości

1. W polu **Szukaj według nazwy** wpisz nazwę lub etykietę pola. To filtruje listę; nie zmienia pola.
2. Znajdź wiersz pola. Na przykład **Numer faktury** ma nazwę techniczną `invoice_id`.
3. Dostosuj kontrolki w tym wierszu, a następnie wybierz **Zapisz ustawienia**. Ten sam przycisk zapisu jest dostępny nad tabelą i pod nią.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-filtered-pl.png" alt="Pola filtrowane według invoice_id z progami OCR i Match Score. Etykieta WYNIK MECZU oznacza tu próg dopasowania (Match Score), nie wynik sportowy."><figcaption><p>Pola filtrowane według invoice_id z progami OCR i Match Score. Etykieta WYNIK MECZU oznacza tu próg dopasowania (Match Score), nie wynik sportowy.</p></figcaption></figure>

| Kontrolka | Do czego służy |
| --- | --- |
| **Wymagany** | Oznacz informacje, które muszą być obecne do walidacji. Po zmianie tego ustawienia sprawdź wynik walidacji dokumentu. |
| **Tylko do czytania** | Pokaż pole bez możliwości edycji jego wartości przez użytkowników. Nie blokuje pozostałych pól wyboru wiersza. |
| **Ukryty** | Usuń pole ze zwykłego widoku dokumentu. Włączenie tej opcji wyłącza też **Wymagany** i **Wymuszenie walidacji** i blokuje oba pola wyboru. |
| **Wymuszenie walidacji** | Wymaga jawnego sprawdzenia pola. Nie tworzy reguły porównania ani wyrażenia regularnego; niestandardowe reguły walidacji konfiguruje się osobno. |
| **Liczy się jako korekta** | Po wyłączeniu zmiana wartości tego pola nie jest liczona jako ręczna korekta we wskaźniku touchless. |
| **Użyj sztucznej inteligencji** | **Domyślne** zachowuje wbudowane zachowanie pola, **Tak** żąda ekstrakcji AI dla tego pola, a **Nie** ją wyłącza, więc pole nie jest wypełniane przez AI. Wiersz wyświetla, czy ekstrakcja jest żądana. |
| **OCR** | Wprowadź próg pewności OCR pola. To liczba, a nie przełącznik włącz/wyłącz ani ustawienie języka. Nowy wiersz zaczyna od 50. |
| **Wynik dopasowania** | Wprowadź próg dopasowania pola. To liczba, a nie przełącznik włącz/wyłącz. Nowy wiersz zaczyna od 50. |

Suwaki **OCR** i **Wynik dopasowania** w sekcji **Ustawienia rozpoznawania** zapisują swoją wartość w każdym wierszu listy pól, zastępując wartość ustawioną dla pojedynczego pola. Pola wyboru bezpośrednio pod tytułami kolumn stosują **Wymagany**, **Tylko do czytania**, **Ukryty** lub **Wymuszenie walidacji** w całej liście. Przed wybraniem **Zapisz ustawienia** przejrzyj dotknięte wiersze.

{% hint style="warning" %}
**Przywróć ustawienia domyślne** resetuje wszystkie ustawienia pól typu dokumentu (Wymagany, Tylko do czytania, Ukryty, Wymuszenie walidacji, progi, nazwy wyświetlane, Użyj sztucznej inteligencji i Liczy się jako korekta) natychmiast, bez potwierdzenia i bez **Zapisz ustawienia**. Pola i grupy utworzone przez Ciebie są zachowywane. Używaj go tylko wtedy, gdy zamierzasz zastąpić wszystkie swoje zmiany.
{% endhint %}

## Łączenie właściwości

**Ukryty** i **Wymagany** wzajemnie się wykluczają: włączenie **Ukryty** wyłącza **Wymagany** i **Wymuszenie walidacji** dla wiersza. **Tylko do czytania** można łączyć z **Wymagany**; upewnij się, że takie pole jest wypełniane przez ekstrakcję lub skrypt, w przeciwnym razie użytkownicy nie mogą ukończyć dokumentu.

## Inne kontrolki w tym widoku

- **Utwórz nową grupę** i **Utwórz pole** dodają grupę lub pole. Zob. [Dodawanie i edytowanie pól](adding-and-editing-fields.md).
- **Ustawienia danych głównych** otwierają [konfigurację danych głównych](master-data-settings.md).
- Pola wyboru po lewej stronie zaznaczają pola. Sąsiednie menu oferuje **Przypisz ponownie grupę pól** dla zaznaczonych pól.
- Ikona **informacji** pokazuje informacje o polu. Ikona kosza usuwa utworzone przez Ciebie pole po potwierdzeniu i jest zablokowana dla pól standardowych. Ikona tłumaczenia otwiera **Zaktualizuj klucz tłumaczenia** dla etykiety pola.
- Dla podtypu strona ma drugą kartę nazwaną od nadrzędnego typu dokumentu i kończącą się na **Fields (ReadOnly)**, która pokazuje pola nadrzędnego typu dokumentu.

Więcej o walidacji i dopasowaniu znajdziesz w [Ustawianie walidacji i wyniku dopasowania](setting-validation-and-match-score.md).
