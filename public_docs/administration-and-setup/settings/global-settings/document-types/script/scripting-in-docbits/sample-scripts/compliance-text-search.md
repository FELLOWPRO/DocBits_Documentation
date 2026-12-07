# Ricerca Testo di Conformita (Reverse Charge)

{% hint style="info" %}
**Prerequisito:** la ricerca fulltext deve essere abilitata per la tua organizzazione (preferenza `OPENSEARCH_ENABLED`); vedi [Funzioni di Ricerca Fulltext e Vettoriale](../fulltext-search-functions.md).
{% endhint %}

## Cosa fa questo script?

Mostra come usare l'archivio documenti per vedere se un fornitore ha già usato in fatture precedenti una formulazione di conformità come «REVERSE CHARGE» e per segnalarlo a chi controlla. Poiché la ricerca nell'archivio copre **tutti** i documenti dell'organizzazione, non deve mai decidere da sola cosa contiene la fattura corrente.

{% hint style="warning" %}
**Non impostare il codice fiscale dall'archivio.** `fulltext_search()` cerca in tutti i documenti. Se una qualsiasi fattura dell'archivio contiene la frase, la ricerca restituisce un riscontro per ogni nuova fattura. Per verificare se il documento **corrente** contiene la frase, leggi il suo testo con `get_document_content()`, come mostrato in [Rilevamento Codice Fiscale](tax-code-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

Lo script cerca fatture precedenti dello **stesso fornitore** che contengono la frase e mostra soltanto un avviso.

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
            f"Fatture precedenti di questo fornitore menzionano il reverse charge (ad esempio {earlier[0]['name']}) - controllare il codice fiscale"
        )
```

## Variante: Ricerca Fuzzy (Tollerante agli Errori OCR)

Usa `search_type="fuzzy"` per trovare anche testi con errori di lettura OCR come «REVERS CHARG» (fino a 2 caratteri di differenza). Trova di più, ma produce anche più falsi riscontri.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Spiegazione Passo per Passo

1. **Leggere il nome del fornitore** del documento corrente.
2. **Cercare nell'archivio** la frase, limitandosi alle fatture di quel fornitore.
3. **Escludere il documento corrente** dai riscontri.
4. **Mostrare un avviso** sul codice fiscale, così chi controlla verifica il trattamento fiscale. Lo script non modifica il codice fiscale.

## Funzioni Utilizzate

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Cerca nel testo OCR di tutti i documenti
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrare un messaggio di validazione
