# Funzioni

La documentazione delle funzioni di scripting è stata riorganizzata in categorie mirate per facilitare la navigazione.

## Categorie di funzioni

### [Funzioni di Campo](field-functions.md)

Leggere, scrivere e controllare i campi del documento — `get_field_value()`, `set_field_value()`, `set_date_value()`, `set_amount_value()`, `set_field_as_invalid()`, `set_is_required()`, `set_is_hidden()`, `set_group_is_hidden()`, `set_is_readonly()` e altre.

### [Funzioni di Tabella](table-functions.md)

Leggere, scrivere e manipolare tabelle e righe di tabella — `get_column_value()`, `set_column_value()`, `add_table_column()`, `remove_rows_from_table()`, `delete_tables()` e altre.

### [Funzioni di Logica Aziendale](business-logic-functions.md)

Lookup, abbinamento degli ordini di acquisto, attività, gestione di utenti e gruppi e cambi di stato — `get_lookup_records()`, `auto_po_match_for_purchase_orders()`, `get_next_sequence_number()`, `create_document_task()`, `get_group_by_name()` e altre.

### [Funzioni di Utilità](utility-functions.md)

Funzioni integrate di Python, operazioni sulle stringhe, matematica, regex, data/ora e strutture di dati — `re_search()`, `strptime()`, `levenshtein_distance()`, `parse_decimal()` e altre.

### [Funzioni di Ricerca Fulltext e Vettoriale](fulltext-search-functions.md)

Cercare negli archivi di documenti, trovare documenti simili e interrogare i dati anagrafici ERP — `fulltext_search()`, `vector_search()`, `fulltext_search_erp()`, `fulltext_suggestions()`. Richiede che la ricerca fulltext sia abilitata per la tua organizzazione.

## Riferimento rapido

| Categoria | Funzioni principali |
| --------- | ------------------- |
| **Campi** | `get_field_value`, `set_field_value`, `set_date_value`, `set_amount_value`, `set_field_as_invalid`, `set_field_as_valid`, `set_is_required`, `set_is_readonly`, `set_is_hidden`, `set_group_is_hidden` |
| **Tabelle** | `get_column_value`, `set_column_value`, `set_column_date_value`, `set_column_amount_value`, `add_table_column`, `remove_rows_from_table` |
| **Logica aziendale** | `get_lookup_records`, `auto_po_match_for_purchase_orders`, `get_next_sequence_number`, `create_document_task`, `update_document_status_with_doc_id`, `get_group_by_name` |
| **Ricerca** | `fulltext_search`, `vector_search`, `fulltext_search_erp`, `fulltext_suggestions` |
| **Utilità** | `re_search`, `re_sub`, `re_findall`, `strptime`, `strftime`, `levenshtein_distance`, `parse_decimal`, `deepcopy` |
