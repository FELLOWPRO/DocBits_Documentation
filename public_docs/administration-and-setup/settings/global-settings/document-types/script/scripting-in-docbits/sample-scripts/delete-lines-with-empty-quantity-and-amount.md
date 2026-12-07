# Eliminare Righe Vuote e Controllare l'Importo Netto

## Cosa fa questo script?

Due passaggi in un unico script per fatture con una tabella di righe:

1. **Rimuovere le righe vuote.** Le righe in cui quantità e importo di riga sono entrambi vuoti o pari a zero vengono contrassegnate come eliminate. Spesso si tratta di piè di pagina o righe vuote lette per errore come righe di tabella, che altrimenti verrebbero esportate.
2. **Controllare i totali.** Gli importi di riga vengono sommati e confrontati con l'importo netto del documento. Se differiscono di più di 0,05, l'importo netto viene contrassegnato come non valido, così che una persona lo controlli.

## Prima di usarlo

* La tabella `INVOICE_TABLE`, le colonne `TOTAL_AMOUNT` e `QUANTITY` e il campo `net_amount` sono esempi; usa i nomi del tuo tipo di documento.
* Lo script contrassegna le righe con `is_deleted`; non usa `remove_rows_from_table()`. Provalo su documenti di esempio e controlla le righe nella schermata di validazione prima di affidarti a esso. Per rimuovere invece le righe per posizione, vedi [Funzioni di Tabella](../table-functions.md#remove\_rows\_from\_table).
* La tolleranza di 0,05 è un esempio. [Validazione Somma Tabella](table-sum-validation.md) usa 0,01; scegli un unico valore per tutti i tuoi script.

## Trigger

`AFTER_FORMATTING` sul tipo di documento **INVOICE**. Il trigger si seleziona quando crei lo script; vedi [Script di esempio](README.md#triggers).

## Script Completo

```python
table = tables_dict.get("INVOICE_TABLE")
if table:
    # Passaggio 1: contrassegnare come eliminate le righe con quantità e importo vuoti
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # lascia invariate le righe con valori non numerici

    # Passaggio 2: confrontare la somma delle righe rimanenti con l'importo netto
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Spiegazione Passo per Passo

1. **Leggere la tabella** `INVOICE_TABLE`. Non succede nulla se il documento non ha una tabella di questo tipo.
2. **Contrassegnare le righe vuote**: una riga viene contrassegnata come eliminata quando quantità e importo di riga sono entrambi zero o vuoti.
3. **Sommare le righe rimanenti** (le righe eliminate vengono saltate).
4. **Confrontare** la somma con l'importo netto. Se la differenza è superiore a 0,05, l'importo netto viene contrassegnato come non valido con il codice `AMOUNTS_MISMATCH` e il messaggio «Invoice total mismatches lines total».

Questo aiuta a mantenere coerenti i dati per un sistema ERP che si aspetta importi esatti.

## Funzioni Utilizzate

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Leggere i valori delle colonne dalle righe
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Leggere l'importo netto
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrare un messaggio di validazione
