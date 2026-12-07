# Creazione e modifica degli script

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Spiegazione degli script dei documenti: automatizza la logica personalizzata nel flusso di lavoro dei documenti
{% endembed %}

Crea uno script quando vuoi che DocBits applichi una tua regola a ogni documento di un tipo di documento. Gli script sono scritti in Python; l'editor non ha una selezione del linguaggio. Servono il modulo **Document Script** (altrimenti manca il link **Scripts**) e un account amministratore (altrimenti l'editor mostra una scheda **No access**). Questa pagina spiega l'editor e mostra un primo esempio funzionante. L'attivazione e la disattivazione degli script, le versioni e l'ordine di esecuzione sono trattati in [Attivare e gestire gli script](script-activation-and-management.md).

## Creare uno script

1. Apri **Impostazioni → Elaborazione documenti → Tipi di documento** e seleziona **Scripts** sulla scheda del tipo di documento.
2. Fai clic su **Nuovo**. Si apre l'editor degli script.
3. Compila i campi in alto nell'editor:

| Campo | Significato |
| --- | --- |
| **Name** | Un nome significativo che descrive lo scopo dello script. |
| **Document Type** | Il tipo di documento a cui si applica lo script. |
| **Sub Document Type** | Facoltativo. Limita lo script a un sottotipo di documento. |
| **Trigger On** | Quando viene eseguito lo script, ad esempio **After Extraction** o **Before Validation**. Vedi l'elenco in [Script](README.md). |
| **Execution order** | Un numero intero da 0 in su. Tra gli script con lo **stesso trigger**, i numeri più bassi vengono eseguiti per primi; gli script con trigger diversi vengono eseguiti nell'ordine delle fasi di elaborazione e **All** viene eseguito per ultimo. |

4. Scrivi il codice. Ogni script riceve il documento come `document_data`; le funzioni disponibili sono descritte in [Script in DocBits](scripting-in-docbits/README.md). Un nuovo script parte da un modello. La barra degli strumenti dell'editor offre **Format**, **Undo Unsaved Changes**, **Save**, la chat AI ([Assistente AI nell'editor di script](script-ai-assistant.md)) e **Show Version History**.
5. Fai clic su **Save**.

## Un primo esempio

Questo script converte simboli e parole di valuta in codici ISO. Imposta **Trigger On** su **After Extraction** e il tipo di documento su **Invoice**.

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

Altri esempi si trovano negli [script di esempio](scripting-in-docbits/sample-scripts/README.md).

## Prima di affidarti a uno script

Uno script attivo viene eseguito su ogni nuovo documento del tipo di documento. Dopo il salvataggio, controlla lo stato **Active/Inactive**, testa lo script elaborando documenti rappresentativi (l'editor non ha un pulsante **Test**) e tienilo inattivo finché il risultato non è corretto. Vedi [Test degli script](testing-scripts.md).

Per modificare uno script già pubblicato, crea una bozza dalla sua cronologia delle versioni; vedi [Attivare e gestire gli script](script-activation-and-management.md).
