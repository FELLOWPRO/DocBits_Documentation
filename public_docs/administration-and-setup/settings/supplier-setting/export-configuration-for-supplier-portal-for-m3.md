# Esportazione della Configurazione per il Portale Fornitori

<figure><img src="../../../.gitbook/assets/prior-t014-it.png" alt="Configurazione dell’esportazione del portale fornitori."><figcaption><p>Configurazione dell’esportazione del portale fornitori.</p></figcaption></figure>

## Panoramica

Quando un fornitore si registra o modifica i propri dati nel portale fornitori, DocBits può creare o aggiornare il fornitore nel tuo sistema ERP. La **configurazione di esportazione** definisce come: quale programma ERP viene chiamato, quale campo del portale confluisce in quale campo ERP e quali valori fissi o calcolati vengono aggiunti. La configurazione è un file JSON, perciò di solito viene preparata da un consulente di integrazione o da un amministratore DocBits che conosce sia i campi del portale sia i campi ERP. Gli esempi di questa pagina usano le interfacce di Infor ERP (programma `CRS620MI`).

Aprila da **Impostazioni → Impostazioni fornitori → Configurazione di esportazione**. La pagina è disponibile per gli amministratori.

## Caricare o modificare la configurazione

1. Apri **Configurazione di esportazione**.
2. Nel pannello a sinistra le sezioni **ION-Mapping File**, **IDM Mapping File** e **Supplier Details Mapping** hanno ciascuna un campo **URL**. Le prime due consentono anche di caricare un file di mappatura. Se in precedenza è stato caricato un file, il pulsante **Download** permette di scaricarlo.
3. La configurazione JSON stessa è mostrata nell'editor a destra. Modificala lì oppure sostituiscila con il modello predefinito.
4. Seleziona **Salva** per applicare la configurazione.

Altri pulsanti dell'editor:

* **Usa modello predefinito** sostituisce il contenuto attuale con il modello di configurazione predefinito fornito da DocBits. Usalo con cautela, perché le tue modifiche nell'editor vengono sostituite.
* **Formatta** riformatta il JSON in modo che sia più facile da leggere.

{% hint style="warning" %}
La configurazione controlla che cosa viene scritto nel tuo sistema ERP. Verifica prima le modifiche con un fornitore di prova in un ambiente non di produzione e conserva una copia della configurazione funzionante prima di modificarla.
{% endhint %}

## Struttura del file di configurazione

Il file è un elenco JSON. Ogni voce è una mappatura per un programma ERP e definisce le azioni da eseguire, i campi da mappare ed eventuali condizioni.

| Chiave | Significato | Esempio |
| --- | --- | --- |
| `program` | Il programma ERP a cui si applica la mappatura. | `"program": "CRS620MI"` |
| `actions` | Le azioni ERP usate per aggiungere e per aggiornare un record. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | L'elenco delle mappature dei campi. | Vedi sotto. |
| `loop_on` | Ripete la mappatura per ogni elemento di un elenco nei dati del portale, per esempio ogni indirizzo o riferimento di contatto. | `"loop_on": "address_details"` |

### Voci di mappatura dei campi

| Chiave | Significato |
| --- | --- |
| `erp_field_name` | Il nome del campo nel sistema ERP. |
| `value_field_name` | Il nome del campo corrispondente nel portale fornitori. |
| `main_value_field` | Un campo del record fornitore principale, usato all'interno di un ciclo. |
| `value` | Un valore fisso, usato quando non esiste un campo del portale. |
| `if_conditions` | Condizioni opzionali che modificano il valore in base a un campo del portale. |
| `value_field_calculated` | Un valore calcolato in fase di esecuzione, per esempio `now()` per la data corrente. |
| `mapping_field_name` e `mapping_list` | Traducono un valore del portale in un valore ERP tramite un elenco. |

Esempi:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Un valore fisso che cambia in base al gruppo fornitori (`SUTY` è `0`, ma `5` per il gruppo `FRT`):

```json
{
    "erp_field_name": "SUTY",
    "value": "0",
    "if_conditions": [{
        "field_name": "supplier_group",
        "field_value": "FRT",
        "then_value": "5"
    }]
}
```

Un valore calcolato:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Un valore tradotto tramite un elenco:

```json
{
    "erp_field_name": "RFID",
    "mapping_field_name": "reference_type",
    "mapping_list": {
        "10": "PURCHASING",
        "15": "DLVRY PHN#",
        "20": "COA",
        "25": "QA",
        "30": "FINANCE",
        "35": "SALES"
    }
}
```

## Che cosa fa l'esempio completo qui sotto

| Mappatura | Azioni ERP | Dati del portale usati |
| --- | --- | --- |
| Fornitore | `AddSupplier`, `UpdSupplier` | Numero fornitore (`SUNO`), nome (`SUNM`), paese (`CSCD`), codice fiscale (`TINO`), più valori fissi e condizionali. |
| Indirizzi (`loop_on: address_details`) | `AddAddress` per aggiunta e aggiornamento | Numero fornitore, indirizzo (`ADR1`), città (`TOWN`), CAP (`PONO`); la data di inizio viene calcolata con `now()`. |
| Riferimenti (`loop_on: reference_details`) | `AddSupplierRef` per aggiunta e aggiornamento | Numero fornitore, tipo di riferimento, nome, telefono ed email; il tipo di riferimento viene tradotto tramite un elenco. |

## Esempio completo

```json
[{
    "program": "CRS620MI",
    "actions": {
        "add": "AddSupplier",
        "update": "UpdSupplier"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "value_field_name": "supplier_number"
    }, {
        "erp_field_name": "SUNM",
        "value_field_name": "name"
    }, {
        "erp_field_name": "SUTY",
        "value": "0",
        "if_conditions": [{
            "field_name": "supplier_group",
            "field_value": "FRT",
            "then_value": "5"
        }]
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }, {
        "erp_field_name": "DTFM",
        "value_field_name": "date_format"
    }, {
        "erp_field_name": "ORTY",
        "value": "F20"
    }, {
        "erp_field_name": "DT4T",
        "value": "1"
    }, {
        "erp_field_name": "DTCD",
        "value": "2"
    }, {
        "erp_field_name": "CUCD",
        "value_field_name": "currency"
    }, {
        "erp_field_name": "TINO",
        "value_field_name": "tax_id"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "supplier_phone"
    }, {
        "erp_field_name": "CRTP",
        "value": "1"
    }, {
        "erp_field_name": "ATPR",
        "value": "1"
    }, {
        "erp_field_name": "SUCL",
        "value_field_name": "supplier_group"
    }, {
        "erp_field_name": "LNCD",
        "value_field_name": "language"
    }, {
        "erp_field_name": "CONO",
        "value": "100"
    }, {
        "erp_field_name": "TEDL",
        "value": "FOB"
    }, {
        "erp_field_name": "TEPY",
        "value_field_name": "payment_term"
    }, {
        "erp_field_name": "TEPA",
        "value": "001"
    }, {
        "erp_field_name": "PYME",
        "value": "CRP"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "address_details",
    "actions": {
        "add": "AddAddress",
        "update": "AddAddress"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "ADTE",
        "value_field_name": "address_type"
    }, {
        "erp_field_name": "ADID",
        "value_field_name": "address_type",
        "if_conditions": [{
            "field_name": "address_type",
            "field_value": "10",
            "then_value": ""
        }]
    }, {
        "erp_field_name": "STDT",
        "value_field_calculated": "now()"
    }, {
        "erp_field_name": "ADR1",
        "value_field_name": "address"
    }, {
        "erp_field_name": "TOWN",
        "value_field_name": "city"
    }, {
        "erp_field_name": "ECAR",
        "value_field_name": "state"
    }, {
        "erp_field_name": "PONO",
        "value_field_name": "postal_code"
    }, {
        "erp_field_name": "CSCD",
        "value_field_name": "supplier_country"
    }]
}, {
    "program": "CRS620MI",
    "loop_on": "reference_details",
    "actions": {
        "add": "AddSupplierRef",
        "update": "AddSupplierRef"
    },
    "mapping": [{
        "erp_field_name": "SUNO",
        "main_value_field": "supplier_number"
    }, {
        "erp_field_name": "RFTY",
        "value_field_name": "reference_type"
    }, {
        "erp_field_name": "RFID",
        "mapping_field_name": "reference_type",
        "mapping_list": {
            "10": "PURCHASING",
            "15": "DLVRY PHN#",
            "20": "COA",
            "25": "QA",
            "30": "FINANCE",
            "35": "SALES"
        }
    }, {
        "erp_field_name": "YRE1",
        "value_field_name": "reference_name"
    }, {
        "erp_field_name": "PHNO",
        "value_field_name": "telephone_no"
    }, {
        "erp_field_name": "EMAL",
        "value_field_name": "email_address"
    }]
}]
```

**Guide correlate** · [Impostazione del Fornitore](README.md)
