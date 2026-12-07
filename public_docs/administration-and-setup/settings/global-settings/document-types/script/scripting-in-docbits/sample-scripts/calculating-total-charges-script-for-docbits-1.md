# Calcolo degli Addebiti Totali

## Cosa fa questo script?

Somma addebiti aggiuntivi, qui trasporto e imballaggio, e scrive il totale nel campo `total_charges`. Usalo quando i tuoi documenti riportano gli addebiti in campi separati e l'esportazione richiede un unico totale.

## Prima di usarlo

I nomi dei campi `additional_amount_2` (trasporto) e `additional_amount` (imballaggio) e il campo di destinazione `total_charges` sono esempi. Sostituiscili con i campi del tuo tipo di documento.

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignora i valori che non sono semplici numeri

# set_field_value crea il campo se non esiste
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Spiegazione Passo dopo Passo

1. **Leggere gli importi di trasporto e imballaggio** con `get_field_value()`.
2. **Sommare i valori numerici**. I campi vuoti valgono 0 e un valore che non è un semplice numero viene saltato invece di fermare lo script.
3. **Scrivere la somma** con due cifre decimali in `total_charges`. Il campo viene creato automaticamente se non esiste.

## Funzioni Utilizzate

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Leggere il valore del campo
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Scrivere il valore del campo, crea il campo se necessario
