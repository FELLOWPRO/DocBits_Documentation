# Skrypt

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-pl.png" alt="Lista skryptów typu dokumentu Faktura z kartami skryptów, polem wyszukiwania, filtrami Wszystko, Aktywny i Nieaktywny oraz przyciskiem Nowy"><figcaption><p>Lista skryptów typu dokumentu.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Wyjaśnienie skryptów dokumentów: Zautomatyzuj niestandardową logikę w obiegu dokumentów
{% endembed %}

## Do czego służą skrypty

Skrypty automatyzują reguły specyficzne dla Twojej organizacji, aby ludzie nie musieli stosować ich ręcznie na ekranie walidacji. Typowe zastosowania w DocBits:

* **Czyszczenie i ujednolicanie wartości**, na przykład zamiana symboli walut na kody ISO lub uzupełnianie numerów referencyjnych (zobacz [Formatowanie i łączenie pól](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Stosowanie reguł biznesowych**, na przykład wymaganie numeru PO tylko dla faktur zakupowych lub tworzenie zadania zatwierdzenia dla wysokich kwot (zobacz [Zadanie dla wysokiej kwoty](scripting-in-docbits/sample-scripts/task-high-amount.md) i [Dynamiczne pola wymagane](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Sprawdzanie danych względem innych danych**, na przykład dostawcy względem danych głównych lub sum linii względem kwoty netto (zobacz [Walidacja dostawcy przez wyszukiwanie](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) i [Walidacja sumy tabeli](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automatyzowanie powtarzalnych kroków**, na przykład uruchomienie dopasowania PO lub obliczenie terminu płatności (zobacz [Automatyczne dopasowanie PO](scripting-in-docbits/sample-scripts/auto-po-matching.md) i [Obliczanie terminu płatności](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Skryptami zarządza się w **Settings → Document Types** (grupa **Document Processing**): wybierz **Scripts** przy typie dokumentu. Zacznij od [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md).

## Przegląd

Skrypty dodają własną logikę biznesową do przetwarzania dokumentów: wypełniają lub poprawiają pola, obliczają daty i sumy, czynią pola wymaganymi lub ukrytymi, oznaczają wartości jako nieprawidłowe albo tworzą zadania. Skrypty są pisane w Pythonie i uruchamiane automatycznie w wybranym przez Ciebie punkcie przetwarzania, dla każdego dokumentu wybranego typu dokumentu.

Użyj skryptu, gdy reguły nie da się wyrazić standardowymi ustawieniami pól lub regułami walidacji, na przykład „zamień symbol waluty na kod ISO” lub „ustaw termin płatności 30 dni po dacie faktury”.

Otwórz skrypty w **Settings → Document Processing → Document Types** i wybierz **Scripts** na karcie typu dokumentu.

## Wymagania wstępne

* Moduł **Document Script** musi być włączony dla Twojej organizacji. Bez niego łącze **Scripts** nie pojawia się na karcie typu dokumentu.
* Otwarcie edytora wymaga administratora. Jeśli nie masz dostępu, edytor pokazuje zamiast skryptu kartę **No access**.
* Edytor akceptuje wyłącznie **Python**; nie ma wyboru języka.

## Główne funkcje i opcje

1. **Zarządzanie skryptem**:
   * **Name**: unikalna nazwa skryptu.
   * **Document Type** i **Sub Document Type**: dokumenty, do których skrypt się odnosi.
   * **Trigger On**: kiedy skrypt jest uruchamiany. Dostępne opcje: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** i **All**.
   * **Execution order**: określa kolejność skryptów uruchamianych przy **tym samym wyzwalaczu** (najpierw niższe numery). Skrypty z różnymi wyzwalaczami są uruchamiane w kolejności etapów przetwarzania (na przykład **After Extraction** przed **Before Validation**), niezależnie od swoich numerów; skrypty z wyzwalaczem **All** są uruchamiane na końcu.
   * **Active/Inactive**: włączanie lub wyłączanie skryptu bez jego usuwania. Nieaktywny skrypt nie jest uruchamiany.
2. **Edytor skryptów**: pisanie i edycja kodu Python, z asystentem AI i historią wersji. Zobacz [Tworzenie i edycja skryptów](creating-and-editing-scripts.md) oraz [Asystent AI w edytorze skryptów](script-ai-assistant.md).
3. **Funkcje i przykłady**: [Skrypty w DocBits](scripting-in-docbits/README.md) wymienia funkcje, [zmienne kontekstowe](scripting-in-docbits/context-variables.md) i gotowe [przykładowe skrypty](scripting-in-docbits/sample-scripts/README.md).

## Jak działają skrypty

* Skrypty działają w ograniczonym środowisku Python. Możesz używać funkcji DocBits i standardowych operacji Pythona, ale nie `import`, `open`, `eval` ani podobnych funkcji; skrypt jest sprawdzany przy zapisie i ponownie przy uruchomieniu.
* Jeśli skrypt zawiedzie, dokument **nie** jest zatrzymywany: DocBits zapisuje niepowodzenie dla tego skryptu (powodzenie lub niepowodzenie, czas działania i komunikat o błędzie) i kontynuuje przetwarzanie z następnym skryptem. Widać to w logu skryptów na ekranie walidacji dokumentu.
* Uruchamiane są tylko **aktywne** skrypty. Kolejność wykonania sortuje tylko skrypty o wspólnym wyzwalaczu (zobacz wyżej).

## Zanim zaczniesz używać skryptów

Skrypt uruchamiany automatycznie może zmieniać wartości w każdym dokumencie. Edytor nie ma przycisku **Test**. Najpierw przetestuj skrypt, przetwarzając reprezentatywne dokumenty, najlepiej w organizacji testowej, i włącz go dopiero, gdy wynik jest prawidłowy. Zobacz [Testowanie skryptów](testing-scripts.md) oraz [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md).
