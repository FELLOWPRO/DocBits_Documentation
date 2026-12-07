# Compilazione Campi Mancanti dalla Cronologia dei Documenti

{% hint style="info" %}
**Prerequisito:** la ricerca fulltext deve essere abilitata per la tua organizzazione (preferenza `OPENSEARCH_ENABLED`); vedi [Funzioni di Ricerca Fulltext e Vettoriale](../fulltext-search-functions.md).
{% endhint %}

## Cosa fa questo script?

Quando un documento ha un numero OdA ma manca il nome del fornitore, lo script cerca nell'archivio fatture precedenti che citano lo stesso numero OdA e inserisce il nome del fornitore trovato lì. Fa risparmiare digitazione, ma il valore proviene da un altro documento e deve quindi essere controllato.

{% hint style="warning" %}
**Compila solo campi non critici e mai importi.** La ricerca nell'archivio trova qualsiasi documento che contenga il numero OdA, non necessariamente uno dello stesso fornitore o per la stessa consegna. Copia solo valori descrittivi come il nome di un fornitore o una condizione di pagamento e lascia che una persona li confermi. Non copiare importi (ad esempio `total_amount`) da un altro documento: un importo sbagliato passerebbe fino all'esportazione.
{% endhint %}

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Cerca nell'archivio i documenti con questo numero OdA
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
                f"Suggerito da {doc['name']} - confermare"
            )
            break
```

## Spiegazione Passo per Passo

1. **Leggere il numero OdA e il fornitore** dal documento corrente.
2. **Controllare la condizione**: procedere solo se esiste un numero OdA ma manca il fornitore.
3. **Cercare nell'archivio** altre fatture che contengono il numero OdA, escludendo il documento corrente.
4. **Copiare il nome del fornitore** dalla prima corrispondenza che ne ha uno e contrassegnare il campo, così chi controlla conferma il suggerimento.

## Funzioni Utilizzate

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Leggi valore campo
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Cerca nel testo OCR di tutti i documenti
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Scrivi valore campo
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostra un messaggio di validazione
