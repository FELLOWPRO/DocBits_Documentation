---
description: Uno script che imposta USD come valuta predefinita e verifica che la valuta sia uno dei codici accettati
---

# USD come Valuta Predefinita

## Cosa fa questo script?

Compila un campo valuta vuoto con `USD`, converte due diciture lunghe comuni del dollaro statunitense nel codice `USD` e contrassegna il campo come non valido se il valore finale non è uno dei codici di valuta accettati. Modifica solo il campo `currency` del documento; non converte alcun importo.

## Prima di usarlo

I codici accettati nell'elenco (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) sono esempi. Sostituiscili con le valute che elabori davvero.

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalizzare
if not currency:
    currency = "USD"                       # valore predefinito per un campo vuoto
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Controllare rispetto ai codici accettati
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "La valuta non è valida")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Spiegazione Passo per Passo

1. **Leggere la valuta** del documento.
2. **Normalizzarla**: un valore vuoto diventa `USD` e le diciture «USD US Dollar» e «U.S. Dollars» diventano `USD`.
3. **Riscrivere il valore** e conservarlo nella variabile `currency`, così il controllo successivo vede il valore finale.
4. **Controllare il codice** rispetto all'elenco delle valute accettate e mostrare un messaggio di validazione se non è nell'elenco.

## Funzioni Utilizzate

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Leggere il valore del campo
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Scrivere il valore del campo
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrare un messaggio di validazione
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Cancellare il messaggio di validazione
