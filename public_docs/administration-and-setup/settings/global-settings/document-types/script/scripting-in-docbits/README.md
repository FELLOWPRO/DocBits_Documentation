# Skrypty w DocBits

## Film instruktażowy: najważniejsze funkcje skryptów

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-script-functions/v3/pl.mp4" %}
Najważniejsze funkcje skryptów w DocBits
{% endembed %}

Film pokazuje w edytorze skryptów, jak odczytać pole (`get_field_value`), ustawić wartość (`set_field_value`), obliczyć termin płatności (`set_date_value`), oznaczyć pole jako nieprawidłowe (`set_field_as_invalid`) i uczynić je obowiązkowym (`set_is_required`).

## Przewodnik po skryptach DocBits

Witamy w przewodniku po skryptach DocBits! Tutaj dowiesz się, jak używać skryptów do automatyzacji i ulepszania przetwarzania dokumentów w DocBits. Skrypty umożliwiają niestandardową manipulację polami, transformację danych i implementację logiki w różnych typach dokumentów.

### Pierwsze kroki

Skrypty w DocBits są pisane w języku Python. Wchodzą w interakcję z polami dokumentów i metadanymi, aby wykonywać szeroki zakres operacji, od prostego formatowania danych po złożoną logikę. Skrypt jest uruchamiany w punkcie przetwarzania ustawionym w opcji **Trigger On** (na przykład **After Extraction** lub **Before Validation**); pełną listę znajdziesz w [Skrypt](../README.md), a edytor opisuje [Tworzenie i edycja skryptów](../creating-and-editing-scripts.md).

Zmienne, które otrzymuje każdy skrypt, takie jak `document_data`, są wymienione w [Zmienne kontekstowe](context-variables.md). Funkcje są pogrupowane w [Funkcje](functions.md).

#### Kluczowe funkcje

Każdy skrypt otrzymuje dokument pod nazwą `document_data`. Przekazuj go jako pierwszy argument do funkcji pól. Pełną dokumentację znajdziesz na stronie [Funkcje Pol](field-functions.md).

* `get_field_value(document_data, field_name, default_value=None, is_clean=False)`: Odczytuje wartość pola.
* `set_field_value(document_data, field_name, value)`: Zapisuje wartość w polu i tworzy pole, jeśli nie istnieje.
* `set_date_value(document_data, field_name, value, add_days=0, skip_weekend=False)`: Zapisuje datę, opcjonalnie z dodaniem dni i pominięciem weekendów.
* `set_amount_value(document_data, field_name, value)`: Zapisuje kwotę sformatowaną zgodnie z lokalizacją dokumentu.
* `set_field_as_invalid(document_data, field_name, message, code=None)`: Oznacza pole jako nieprawidłowe i wyświetla użytkownikowi komunikat.
* `set_is_required(document_data, field_name, value)`: Ustawia pole jako wymagane lub opcjonalne.

### Przykładowe skrypty

Poniżej znajduje się kilka przykładów demonstrujących typowe zadania skryptowe.

#### Przykład 1: Mapowanie walut dla faktur

Standaryzacja symboli walut lub tekstu do kodów walut ISO.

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

Więcej przykładów dla wyszukiwania, dopasowania PO, zadań, terminów płatności, kodów podatkowych i wykrywania duplikatów znajduje się w [przykładowych skryptach](sample-scripts/README.md). Przetestuj każdy skrypt, zanim go włączysz, zobacz [Testowanie skryptów](../testing-scripts.md).
