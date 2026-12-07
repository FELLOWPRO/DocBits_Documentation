# Tworzenie i edytowanie skryptów

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Wyjaśnienie skryptów dokumentów: Zautomatyzuj niestandardową logikę w obiegu dokumentów
{% endembed %}

Utwórz skrypt, gdy chcesz, aby DocBits stosował Twoją własną regułę do każdego dokumentu danego typu. Skrypty są pisane w Pythonie; edytor nie ma wyboru języka. Potrzebujesz modułu **Document Script** (w przeciwnym razie brakuje łącza **Scripts**) oraz konta administratora (w przeciwnym razie edytor pokazuje kartę **No access**). Ta strona wyjaśnia edytor i pokazuje pierwszy działający przykład. Włączanie i wyłączanie skryptów, wersje i kolejność wykonania opisuje [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md).

## Tworzenie skryptu

1. Otwórz **Settings → Document Processing → Document Types** i wybierz **Scripts** na karcie typu dokumentu.
2. Kliknij **New**. Otworzy się edytor skryptu.
3. Wypełnij pola u góry edytora:

| Pole | Znaczenie |
| --- | --- |
| **Name** | Znacząca nazwa opisująca przeznaczenie skryptu. |
| **Document Type** | Typ dokumentu, do którego skrypt się odnosi. |
| **Sub Document Type** | Opcjonalne. Ogranicza skrypt do podtypu dokumentu. |
| **Trigger On** | Kiedy skrypt jest uruchamiany, na przykład **After Extraction** lub **Before Validation**. Zobacz listę w [Skrypt](README.md). |
| **Execution order** | Liczba całkowita od 0 wzwyż. Wśród skryptów z **tym samym wyzwalaczem** najpierw uruchamiane są niższe numery; skrypty z różnymi wyzwalaczami są uruchamiane w kolejności etapów przetwarzania, a **All** jest uruchamiane na końcu. |

4. Napisz kod. Każdy skrypt otrzymuje dokument jako `document_data`; dostępne funkcje opisano w [Skrypty w DocBits](scripting-in-docbits/README.md). Nowy skrypt zaczyna od szablonu. Pasek narzędzi edytora oferuje **Format**, **Undo Unsaved Changes**, **Save**, czat AI ([Asystent AI w edytorze skryptów](script-ai-assistant.md)) oraz **Show Version History**.
5. Kliknij **Save**.

## Pierwszy przykład

Ten skrypt mapuje symbole i słowa walut na kody ISO. Ustaw **Trigger On** na **After Extraction**, a typ dokumentu na **Invoice**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

Więcej przykładów znajdziesz w [przykładowych skryptach](scripting-in-docbits/sample-scripts/README.md).

## Zanim zaczniesz polegać na skrypcie

Aktywny skrypt jest uruchamiany dla każdego nowego dokumentu danego typu. Po zapisaniu sprawdź status **Active/Inactive**, przetestuj skrypt, przetwarzając reprezentatywne dokumenty (edytor nie ma przycisku **Test**), i pozostaw go nieaktywnym, dopóki wynik nie będzie prawidłowy. Zobacz [Testowanie skryptów](testing-scripts.md).

Aby zmienić skrypt, który jest już opublikowany, utwórz wersję roboczą z jego historii wersji; zobacz [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md).
