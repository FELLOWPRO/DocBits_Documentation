# Wyszukiwanie Tekstu Zgodności (Reverse Charge)

{% hint style="info" %}
**Wymaganie wstępne:** Wyszukiwanie pełnotekstowe musi być włączone dla Twojej organizacji (preferencja `OPENSEARCH_ENABLED`); zobacz [Funkcje Wyszukiwania Fulltext i Wektorowego](../fulltext-search-functions.md).
{% endhint %}

## Co robi ten skrypt?

Pokazuje, jak użyć archiwum dokumentów, aby sprawdzić, czy dostawca użył frazy zgodności, takiej jak „REVERSE CHARGE”, na wcześniejszych fakturach, i zwrócić na to uwagę osoby sprawdzającej. Ponieważ wyszukiwanie w archiwum obejmuje **wszystkie** dokumenty organizacji, nigdy nie może samo rozstrzygać, co zawiera bieżąca faktura.

{% hint style="warning" %}
**Nie ustawiaj kodu podatkowego na podstawie archiwum.** `fulltext_search()` przeszukuje wszystkie dokumenty. Jeśli jakakolwiek faktura w archiwum zawiera tę frazę, wyszukiwanie zwraca trafienie dla każdej nowej faktury. Aby sprawdzić, czy **bieżący** dokument zawiera frazę, odczytaj jego własny tekst za pomocą `get_document_content()`, jak pokazano w [Wykrywanie Kodu Podatkowego](tax-code-detection.md).
{% endhint %}

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pełny Skrypt

Skrypt szuka wcześniejszych faktur tego **samego dostawcy**, które zawierają frazę, i pokazuje tylko wskazówkę.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## Wariant: Wyszukiwanie Rozmyte (Tolerancja Błędów OCR)

Użyj `search_type="fuzzy"`, aby znaleźć także teksty z błędami odczytu OCR, takimi jak „REVERS CHARG” (do 2 znaków różnicy). Znajduje więcej, ale daje też więcej fałszywych trafień.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Wyjaśnienie Krok po Kroku

1. **Odczytaj nazwę dostawcy** bieżącego dokumentu.
2. **Przeszukaj archiwum** pod kątem frazy, ograniczając do faktur tego dostawcy.
3. **Wyklucz bieżący dokument** z trafień.
4. **Pokaż wskazówkę** przy kodzie podatkowym, aby osoba sprawdzająca zweryfikowała traktowanie podatkowe. Skrypt nie zmienia kodu podatkowego.

## Użyte Funkcje

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Przeszukaj tekst OCR wszystkich dokumentów
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Pokaż komunikat walidacyjny
