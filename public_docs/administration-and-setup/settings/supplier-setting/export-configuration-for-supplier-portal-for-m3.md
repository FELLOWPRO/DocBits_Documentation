# Export Configuration for Supplier Portal for M3

This page describes **Infor M3 supplier creation and updates**. For the other systems, see [Supplier Portal and Infor LN](export-configuration-for-supplier-portal-for-ln.md) and [Supplier Portal and Infor CSD](export-configuration-for-supplier-portal-for-csd.md). Their invoice integrations and supplier master-data writeback are separate flows. The M3 MI example below is not a shared LN/CSD supplier template.

<figure><img src="../../../.gitbook/assets/prior-t014-en.png" alt="Supplier-portal export configuration."><figcaption><p>Supplier-portal export configuration.</p></figcaption></figure>

## Overview

When a supplier registers or changes their data in the supplier portal, DocBits can create or update the supplier in your ERP system. The **export configuration** defines how: which ERP program is called, which portal field goes into which ERP field, and which fixed or calculated values are added. The configuration is a JSON file, so it is usually prepared by an integration consultant or a DocBits administrator who knows both the portal fields and the ERP fields. The examples on this page use the interfaces of Infor M3 (program `CRS620MI`).

Open it in **Settings → Supplier Settings → Export Configuration**. The page is available to administrators.

## Upload or change the configuration

1. Open **Export Configuration**.
2. In the left panel, the sections **ION-Mapping File**, **IDM Mapping File** and **Supplier Details Mapping** each have a **URL** field. The first two also let you upload a mapping file. If a file was uploaded before, a **Download** button lets you retrieve it.
3. The JSON configuration itself is shown in the editor on the right. Edit it there, or replace it with the default template.
4. Select **Save** to apply the configuration.

Further buttons in the editor:

* **Use Default Template** replaces the current content with the default configuration template provided by DocBits. Use it deliberately, because your own changes in the editor are replaced.
* **Format** reformats the JSON so that it is easier to read.

{% hint style="warning" %}
The configuration controls what is written to your ERP system. Test changes with a test supplier in a non-production environment first, and keep a copy of the working configuration before you change it.
{% endhint %}

## Structure of the configuration file

The file is a JSON list. Each entry is a mapping for one ERP program and defines the actions to run, the fields to map and any conditions.

| Key | Meaning | Example |
| --- | --- | --- |
| `program` | The ERP program the mapping applies to. | `"program": "CRS620MI"` |
| `actions` | The ERP actions used to add and to update a record. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | The list of field mappings. | See below. |
| `loop_on` | Repeats the mapping for every item of a list in the portal data, for example every address or contact reference. | `"loop_on": "address_details"` |

### Field mapping entries

| Key | Meaning |
| --- | --- |
| `erp_field_name` | The field name in the ERP system. |
| `value_field_name` | The matching field name in the supplier portal. |
| `main_value_field` | A field of the main supplier record, used inside a loop. |
| `value` | A fixed value, used when there is no portal field. |
| `if_conditions` | Optional conditions that change the value depending on a portal field. |
| `value_field_calculated` | A value calculated at run time, for example `now()` for the current date. |
| `mapping_field_name` and `mapping_list` | Translate a portal value into an ERP value using a list. |

Examples:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

A fixed value that changes depending on the supplier group (`SUTY` is `0`, but `5` for the group `FRT`):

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

A calculated value:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

A value translated through a list:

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

## What the full example below does

| Mapping | ERP actions | Portal data used |
| --- | --- | --- |
| Supplier | `AddSupplier`, `UpdSupplier` | Supplier number (`SUNO`), name (`SUNM`), country (`CSCD`), tax ID (`TINO`), plus fixed and conditional values. |
| Addresses (`loop_on: address_details`) | `AddAddress` for add and update | Supplier number, address (`ADR1`), city (`TOWN`), postal code (`PONO`); the start date is calculated with `now()`. |
| References (`loop_on: reference_details`) | `AddSupplierRef` for add and update | Supplier number, reference type, name, telephone and e-mail; the reference type is translated through a list. |

## Full example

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
