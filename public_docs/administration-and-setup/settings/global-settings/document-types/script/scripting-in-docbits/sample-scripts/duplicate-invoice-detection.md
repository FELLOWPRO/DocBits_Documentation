# Wykrywanie Duplikatow Faktur

{% hint style="info" %}
**Wymaganie wstępne:** Wyszukiwanie pełnotekstowe musi być włączone dla Twojej organizacji (preferencja `OPENSEARCH_ENABLED`); zobacz [Funkcje Wyszukiwania Fulltext i Wektorowego](../fulltext-search-functions.md).
{% endhint %}

## Co robi ten skrypt?

Przeszukuje archiwum dokumentow w poszukiwaniu istniejacych faktur z tym samym numerem faktury od tego samego dostawcy. Jesli zostanie znaleziony potencjalny duplikat, pole numeru faktury jest oznaczane jako nieprawidlowe z ostrzezeniem pokazujacym nazwe i status duplikatu.

{% hint style="warning" %}
**Możliwe fałszywe trafienia:** Wyszukiwanie obejmuje pełny tekst wszystkich dokumentów. Numer faktury może pojawić się także w innym dokumencie tego samego dostawcy, na przykład jako odwołanie w nocie kredytowej, i wtedy zostać uznany za duplikat. Skrypt pokazuje więc tylko ostrzeżenie do sprawdzenia przez osobę i ignoruje bieżący dokument. Porównywane są tylko dokumenty ze statusami `ready_for_validation` i `exported`; odrzucone lub usunięte dokumenty nie są liczone. Dostosuj listę w `status=` do swojego przepływu przetwarzania.
{% endhint %}

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pelny Skrypt

```python
inv_id = get_field_value(document_data, "invoice_id", "")
vendor = get_field_value(document_data, "supplier_name", "")

if inv_id and vendor:
    # Szukaj dokumentow z tym samym numerem faktury od tego samego dostawcy
    existing = fulltext_search(
        inv_id,
        vendor_name=vendor,
        status="ready_for_validation,exported",
        size=5
    )

    # Wyklucz biezacy dokument z wynikow
    current_doc_id = document_json["doc_id"]
    duplicates = [
        d for d in existing
        if d["doc_id"] != current_doc_id
        and d.get("doc_type") == "INVOICE"   # ignoruj noty kredytowe i inne dokumenty, które wspominają numer
    ]

    if duplicates:
        dup = duplicates[0]
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Possible duplicate: {dup['name']} ({dup.get('status', 'unknown')})"
        )
```

## Wyjasnienie Krok po Kroku

1. **Odczytaj numer faktury i dostawce** z biezacego dokumentu
2. **Przeszukaj archiwum** za pomoca `fulltext_search()` filtrujac po nazwie dostawcy i odpowiednich statusach
3. **Wyklucz biezacy dokument** z wynikow, aby uniknac samozgodnosci
4. **Oznacz jako nieprawidlowy** jesli znaleziono duplikat, pokazujac nazwe pliku i status istniejacego dokumentu

## Uzyte Funkcje

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Odczytaj wartosc pola
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Przeszukaj tekst OCR wszystkich dokumentow
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Pokaz blad walidacji
