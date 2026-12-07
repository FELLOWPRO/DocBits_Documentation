# Rilevamento Fatture Duplicate

{% hint style="info" %}
**Prerequisito:** la ricerca fulltext deve essere abilitata per la tua organizzazione (preferenza `OPENSEARCH_ENABLED`); vedi [Funzioni di Ricerca Fulltext e Vettoriale](../fulltext-search-functions.md).
{% endhint %}

## Cosa fa questo script?

Cerca nell'archivio documenti le fatture esistenti con lo stesso numero di fattura dallo stesso fornitore. Se viene trovato un potenziale duplicato, il campo del numero fattura viene contrassegnato come non valido con un avviso che mostra il nome del documento duplicato e il suo stato.

{% hint style="warning" %}
**Possibili falsi riscontri:** La ricerca esamina il testo completo di tutti i documenti. Un numero di fattura può comparire anche in un altro documento dello stesso fornitore, ad esempio come riferimento in una nota di credito, e allora contare come duplicato. Lo script mostra quindi solo un avviso che una persona deve controllare e ignora il documento corrente. Vengono confrontati solo i documenti con gli stati `ready_for_validation` e `exported`; i documenti rifiutati o eliminati non vengono conteggiati. Adatta l'elenco in `status=` al tuo flusso di elaborazione.
{% endhint %}

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

```python
inv_id = get_field_value(document_data, "invoice_id", "")
vendor = get_field_value(document_data, "supplier_name", "")

if inv_id and vendor:
    # Cerca documenti con lo stesso numero fattura dallo stesso fornitore
    existing = fulltext_search(
        inv_id,
        vendor_name=vendor,
        status="ready_for_validation,exported",
        size=5
    )

    # Escludi il documento corrente dai risultati
    current_doc_id = document_json["doc_id"]
    duplicates = [
        d for d in existing
        if d["doc_id"] != current_doc_id
        and d.get("doc_type") == "INVOICE"   # ignora note di credito e altri documenti che citano il numero
    ]

    if duplicates:
        dup = duplicates[0]
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Possible duplicate: {dup['name']} ({dup.get('status', 'unknown')})"
        )
```

## Spiegazione Passo per Passo

1. **Leggi numero fattura e fornitore** dal documento corrente
2. **Cerca nell'archivio** con `fulltext_search()` filtrando per nome fornitore e stati rilevanti
3. **Escludi il documento corrente** dai risultati per evitare auto-corrispondenze
4. **Contrassegna come non valido** se viene trovato un duplicato, mostrando il nome del file e lo stato del documento esistente

## Funzioni Utilizzate

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Leggi valore campo
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Cerca nel testo OCR di tutti i documenti
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostra errore di validazione
