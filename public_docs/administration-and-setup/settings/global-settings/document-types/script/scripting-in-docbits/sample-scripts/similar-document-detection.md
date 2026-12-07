# Wykrywanie Podobnych Dokumentow (Wyszukiwanie Wektorowe)

{% hint style="info" %}
**Wymaganie wstępne:** Wyszukiwanie pełnotekstowe musi być włączone dla Twojej organizacji (preferencja `OPENSEARCH_ENABLED`); zobacz [Funkcje Wyszukiwania Fulltext i Wektorowego](../fulltext-search-functions.md).
{% endhint %}

## Co robi ten skrypt?

Szuka dokumentów, których treść jest niemal identyczna z bieżącym dokumentem, i pokazuje **wskazówkę** przy numerze faktury. Wskazówka pomaga osobie ocenić, czy dokument jest ponownie przesłaną kopią faktury, która została już przetworzona.

{% hint style="warning" %}
**Dlaczego to tylko wskazówka:** Faktury tego samego dostawcy zwykle mają ten sam układ i podobne sformułowania, więc nawet różne faktury mogą być bardzo podobne. Wysokie podobieństwo samo w sobie nie dowodzi więc duplikatu ani oszustwa. Użyj wysokiego progu (na przykład 98 % lub więcej) i pozwól osobie zdecydować w kroku przeglądu. Do dokładnej kontroli duplikatów użyj [Wykrywanie Duplikatow Faktur](duplicate-invoice-detection.md).
{% endhint %}

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pelny Skrypt

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## Wyjasnienie Krok po Kroku

1. **Pobierz ID bieżącego dokumentu** z `document_json`.
2. **Znajdź podobne dokumenty** za pomocą `vector_search()`, które zwraca 5 najbliższych dokumentów.
3. **Zastosuj wysoki próg**: wskazówkę wyzwala tylko dokument z podobieństwem co najmniej 98 %.
4. **Pokaż wskazówkę** przy numerze faktury wraz z nazwą podobnego dokumentu, aby osoba sprawdzająca mogła go otworzyć i porównać.

## Jak działa wyszukiwanie wektorowe

Gdy dokument jest indeksowany, jego tekst jest zamieniany na numeryczny odcisk. `vector_search()` zwraca dokumenty, których odcisk jest najbliższy, czyli dokumenty o podobnej treści, nawet jeśli dokładne słowa są inne. Podobieństwo jest pokazywane jako wartość procentowa.

## Uzyte Funkcje

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Znajdz semantycznie podobne dokumenty
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Pokaż komunikat walidacyjny
