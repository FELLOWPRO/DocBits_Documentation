# Formattare e Combinare i Campi

Due brevi esempi per valori di campo che devono seguire un formato fisso. Entrambi usano il trigger `AFTER_FORMATTING`; vedi [Script di esempio](README.md#triggers) per sapere dove si seleziona. I nomi dei campi sono esempi; sostituiscili con i campi del tuo tipo di documento.

## Completare i numeri di riferimento con zeri iniziali

**Scopo:** Alcuni sistemi esterni o autorità si aspettano numeri di riferimento di lunghezza fissa, ad esempio 10 caratteri. Lo script completa a sinistra con zeri i numeri più corti, ad esempio `12345` diventa `0000012345`. Si applica a un tipo di documento con un campo `reference_number`, come un certificato di esportazione.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Completare fino a una lunghezza minima di 10 caratteri
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Un campo vuoto resta invariato. Verifica con il sistema ricevente la lunghezza richiesta prima di usare lo script.

## Costruire un numero di fattura esteso

**Scopo:** Combina il numero di fattura e il numero dell'ordine di acquisto in un unico identificatore, ad esempio `INV-1001-PO-77`, per rendere i documenti più facili da rintracciare. Il risultato viene scritto nel campo `invoice_extended_number`, che viene creato se non esiste.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Unire le parti presenti, separate da un trattino
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Se manca una parte, viene usata solo quella disponibile. Se mancano entrambe, il campo non viene modificato.

## Funzioni Utilizzate

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Leggere il valore del campo
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Scrivere il valore del campo, crea il campo se necessario
