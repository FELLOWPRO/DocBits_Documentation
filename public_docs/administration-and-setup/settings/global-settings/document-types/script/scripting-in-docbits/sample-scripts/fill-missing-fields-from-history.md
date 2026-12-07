# Uzupelnianie Brakujacych Pol z Historii

{% hint style="info" %}
**Wymaganie wstępne:** Wyszukiwanie pełnotekstowe musi być włączone dla Twojej organizacji (preferencja `OPENSEARCH_ENABLED`); zobacz [Funkcje Wyszukiwania Fulltext i Wektorowego](../fulltext-search-functions.md).
{% endhint %}

## Co robi ten skrypt?

Gdy dokument ma numer PO, ale nie ma nazwy dostawcy, skrypt przeszukuje archiwum pod kątem wcześniejszych faktur wspominających ten sam numer PO i uzupełnia znalezioną tam nazwę dostawcy. Oszczędza to pisania, ale wartość pochodzi z innego dokumentu, więc trzeba ją sprawdzić.

{% hint style="warning" %}
**Uzupełniaj tylko pola niekrytyczne i nigdy kwot.** Wyszukiwanie w archiwum znajduje każdy dokument zawierający numer PO, niekoniecznie od tego samego dostawcy ani dla tej samej dostawy. Kopiuj tylko wartości opisowe, takie jak nazwa dostawcy lub warunek płatności, i pozwól osobie je potwierdzić. Nie kopiuj kwot (na przykład `total_amount`) z innego dokumentu: błędna kwota przeszłaby do eksportu.
{% endhint %}

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pelny Skrypt

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Przeszukaj archiwum pod katem dokumentow z tym numerem ZZ
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## Wyjaśnienie Krok po Kroku

1. **Odczytaj numer PO i dostawcę** z bieżącego dokumentu.
2. **Sprawdź warunek**: kontynuuj tylko wtedy, gdy numer PO istnieje, ale brakuje dostawcy.
3. **Przeszukaj archiwum** pod kątem innych faktur zawierających numer PO, z pominięciem bieżącego dokumentu.
4. **Skopiuj nazwę dostawcy** z pierwszego dopasowania, które ją ma, i oznacz pole, aby osoba sprawdzająca potwierdziła sugestię.

## Uzyte Funkcje

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Odczytaj wartosc pola
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Przeszukaj tekst OCR wszystkich dokumentow
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Zapisz wartosc pola
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Pokaż komunikat walidacyjny
