# Rilevamento Documenti Simili (Ricerca Vettoriale)

{% hint style="info" %}
**Prerequisito:** la ricerca fulltext deve essere abilitata per la tua organizzazione (preferenza `OPENSEARCH_ENABLED`); vedi [Funzioni di Ricerca Fulltext e Vettoriale](../fulltext-search-functions.md).
{% endhint %}

## Cosa fa questo script?

Cerca documenti il cui contenuto è quasi identico a quello del documento corrente e mostra un **avviso** sul numero di fattura. L'avviso aiuta una persona a decidere se il documento è una copia rinviata di una fattura già elaborata.

{% hint style="warning" %}
**Perché è solo un avviso:** Le fatture dello stesso fornitore usano di solito lo stesso layout e formulazioni simili, quindi anche fatture diverse possono essere molto simili. Un'alta similarità da sola non prova quindi né un duplicato né una frode. Usa una soglia alta (ad esempio il 98 % o più) e lascia decidere a una persona nella fase di controllo. Per un controllo esatto dei duplicati usa [Rilevamento Fatture Duplicate](duplicate-invoice-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Molto simile a: {doc['name']} ({doc['similarity_percent']}%) - controllare se è un duplicato"
        )
        break
```

## Spiegazione Passo per Passo

1. **Ottenere l'ID del documento corrente** da `document_json`.
2. **Trovare documenti simili** con `vector_search()`, che restituisce i 5 documenti più vicini.
3. **Applicare una soglia alta**: solo un documento con una similarità del 98 % o più fa scattare l'avviso.
4. **Mostrare l'avviso** sul numero di fattura con il nome del documento simile, così chi controlla può aprirlo e confrontarlo.

## Come Funziona la Ricerca Vettoriale

Quando un documento viene indicizzato, il suo testo viene convertito in un'impronta numerica. `vector_search()` restituisce i documenti la cui impronta è più vicina, cioè documenti con contenuto simile anche se le parole esatte differiscono. La similarità viene mostrata come percentuale.

## Funzioni Utilizzate

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Trova documenti semanticamente simili
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostra errore di validazione
