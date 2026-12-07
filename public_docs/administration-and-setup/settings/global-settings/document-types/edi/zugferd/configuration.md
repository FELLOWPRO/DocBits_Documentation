# Konfiguracja ZUGFeRD

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Samouczek DocBits E-Invoice: przetwarzanie XRechnung / ZUGFeRD (Factur-X), walidacja danych i automatyzacja workflowów
{% endembed %}

Faktury ZUGFeRD działają od razu: konfiguracja standardowa jest zawsze aktywna. Zmieniaj ją tylko wtedy, gdy pliki Twoich dostawców zawierają wartości w miejscach, których konfiguracja domyślna nie odczytuje, lub gdy potrzebujesz dodatkowego pola na ekranie walidacji. Ta strona wyjaśnia, gdzie zmienić trzy kroki konfiguracji formatu ZUGFeRD i jak bezpiecznie wprowadzić zmianę. Listę pól, które DocBits odczytuje domyślnie, znajdziesz w [Przeglądzie ZUGFeRD](README.md).

## Obsługiwane wersje

DocBits obsługuje wersje ZUGFeRD 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 i 2.5 (CII i UBL), każdą z własnymi wpisami E-Doc. Szczegóły znajdziesz w [tabeli wersji](README.md#obslugiwane-wersje-zugferd) oraz w [przewodniku: Niemcy](../supported-electronic-documents/germany.md).

## Otwórz konfigurację

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura**.
2. Kliknij **E-Doc**. Lista pokazuje wszystkie dostępne formaty dokumentów elektronicznych, pogrupowane według kraju.
3. Otwórz wersję ZUGFeRD, którą chcesz zmienić. Każda wersja ma trzy kroki: **Transformation**, **Preview** i **Extraction Paths**.

## Który krok zmienić?

| Krok | Co robi | Zmień go, gdy |
| --- | --- | --- |
| **Transformation** | Odczytuje XML wewnątrz pliku PDF i zapisuje wartości w nowej, prostszej strukturze XML. | Wartość znajduje się w miejscu, którego konfiguracja domyślna nie odczytuje, lub chcesz wyprowadzić wartość. |
| **Preview** | Tworzy czytelny widok dokumentu. | Tylko dla **Factur-X**. Dokumenty ZUGFeRD używają oryginalnego pliku PDF jako podglądu. |
| **Extraction Paths** | Wypełnia pola DocBits na ekranie walidacji, na przykład tabelę faktury. | Chcesz użyć innej wartości XML w istniejącym polu DocBits lub wypełnić nowe pole. |

## Bezpieczna zmiana kroku

Wszystkie trzy kroki działają według tego samego schematu. Wersja robocza nie wpływa na aktywne dokumenty, dopóki jej nie aktywujesz.

1. Otwórz krok (**Transformation**, **Preview** lub **Extraction Paths**).
2. Utwórz nową wersję roboczą za pomocą **ikony ołówka** i wybierz ją.
3. Utwórz nowe pole lub zmień istniejące (zob. uwagi dla poszczególnych kroków poniżej).
4. Kliknij **Save**. Zapis tylko zapisuje wersję roboczą.
5. Przetestuj wersję roboczą w panelu testowym **Preview** na reprezentatywnym wgranym dokumencie.
6. Aktywuj wersję roboczą **znacznikiem wyboru**.

{% hint style="warning" %}
Po aktywacji nowa wersja jest używana dla wszystkich przyszłych dokumentów ZUGFeRD tego formatu w Twojej organizacji. Najpierw przetestuj ją na reprezentatywnej fakturze i nocie kredytowej.
{% endhint %}

### Transformation

W transformacji definiujesz ścieżkę, która lokalizuje wartość w pliku XML, i zapisujesz ją w nowej strukturze, co ułatwia późniejszy dostęp do danych.

Jeśli dodajesz lub zmieniasz nazwy wartości w tym miejscu, w **Preview** i w **Extraction Paths** musisz używać **nowo utworzonych ścieżek XML**, a nie oryginalnych.

### Preview

Podgląd jest używany tylko dla **Factur-X**, a nie dla ZUGFeRD; ZUGFeRD używa oryginalnego pliku PDF. Dla Factur-X generuje czytelną wersję dokumentu, którą możesz dostosować za pomocą HTML. Jeśli zmieniono Transformation, odwołaj się w układzie podglądu do nowych ścieżek XML.

### Extraction Paths

Ścieżki ekstrakcji wypełniają ekran walidacji, na przykład tabelę faktury lub pola skonfigurowane w układzie faktury.

* Po lewej stronie znajduje się **identyfikator pola DocBits**. Identyfikatory znajdziesz w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → Pola**.
* Po prawej stronie znajduje się **ścieżka do wartości** utworzonej w Transformation.

## Faktycznie używane reguły i aktywacja

Reguły specyficzne dla organizacji mają pierwszeństwo przed domyślnymi dla wykrytego formatu eDoc. Sprawdź aktywną Transformation i sprawdź, który węzeł dostarcza `invoice_type` w przekształconym XML; ścieżka zależy od formatu. Wygenerowany Preview nie potwierdza zapisanego typu dokumentu. [Przewodnik rozwiązywania problemów z klasyfikacją](../credit-note-recognized-as-invoice.md) opisuje kody 381/261, późniejsze skrypty i środki ostrożności przy ponownym przetwarzaniu.
