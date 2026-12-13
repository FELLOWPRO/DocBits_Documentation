# Exportconfiguratie voor het leveranciersportaal

<figure><img src="../../../.gitbook/assets/prior-t014-nl.png" alt="Exportconfiguratie van het leveranciersportaal."><figcaption><p>Exportconfiguratie van het leveranciersportaal.</p></figcaption></figure>

## Overzicht

Wanneer een leverancier zich in het leveranciersportaal registreert of zijn gegevens wijzigt, kan DocBits de leverancier in uw ERP-systeem aanmaken of bijwerken. De **exportconfiguratie** definieert hoe: welk ERP-programma wordt aangeroepen, welk portaalveld in welk ERP-veld terechtkomt en welke vaste of berekende waarden worden toegevoegd. De configuratie is een JSON-bestand en wordt daarom meestal voorbereid door een integratieconsultant of een DocBits-beheerder die zowel de portaalvelden als de ERP-velden kent. De voorbeelden op deze pagina gebruiken de interfaces van Infor ERP (programma `CRS620MI`).

Open haar via **Settings → Supplier Settings → Export Configuration**. De pagina is beschikbaar voor beheerders.

## De configuratie uploaden of wijzigen

1. Open **Export Configuration**.
2. In het linkerpaneel hebben de secties **ION-Mapping File**, **IDM Mapping File** en **Supplier Details Mapping** elk een veld **URL**. Met de eerste twee kunt u ook een mappingbestand uploaden. Is er eerder een bestand geüpload, dan kunt u het met een knop **Download** ophalen.
3. De JSON-configuratie zelf wordt rechts in de editor getoond. Bewerk haar daar, of vervang haar door het standaardsjabloon.
4. Selecteer **Save** om de configuratie toe te passen.

Verdere knoppen in de editor:

* **Use Default Template** vervangt de huidige inhoud door het standaardconfiguratiesjabloon van DocBits. Gebruik dit weloverwogen, want uw eigen wijzigingen in de editor worden vervangen.
* **Format** formatteert de JSON opnieuw, zodat die gemakkelijker te lezen is.

{% hint style="warning" %}
De configuratie bepaalt wat naar uw ERP-systeem wordt geschreven. Test wijzigingen eerst met een testleverancier in een niet-productieomgeving en bewaar een kopie van de werkende configuratie voordat u haar wijzigt.
{% endhint %}

## Structuur van het configuratiebestand

Het bestand is een JSON-lijst. Elk item is een mapping voor één ERP-programma en definieert de uit te voeren acties, de te mappen velden en eventuele voorwaarden.

| Sleutel | Betekenis | Voorbeeld |
| --- | --- | --- |
| `program` | Het ERP-programma waarop de mapping van toepassing is. | `"program": "CRS620MI"` |
| `actions` | De ERP-acties waarmee een record wordt toegevoegd en bijgewerkt. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | De lijst met veldmappings. | Zie hieronder. |
| `loop_on` | Herhaalt de mapping voor elk item van een lijst in de portaalgegevens, bijvoorbeeld elk adres of elke contactreferentie. | `"loop_on": "address_details"` |

### Items van de veldmapping

| Sleutel | Betekenis |
| --- | --- |
| `erp_field_name` | De veldnaam in het ERP-systeem. |
| `value_field_name` | De bijbehorende veldnaam in het leveranciersportaal. |
| `main_value_field` | Een veld van het hoofdrecord van de leverancier, gebruikt binnen een lus. |
| `value` | Een vaste waarde, gebruikt wanneer er geen portaalveld is. |
| `if_conditions` | Optionele voorwaarden die de waarde wijzigen afhankelijk van een portaalveld. |
| `value_field_calculated` | Een tijdens runtime berekende waarde, bijvoorbeeld `now()` voor de huidige datum. |
| `mapping_field_name` en `mapping_list` | Vertalen een portaalwaarde met behulp van een lijst naar een ERP-waarde. |

Voorbeelden:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Een vaste waarde die verandert afhankelijk van de leveranciersgroep (`SUTY` is `0`, maar `5` voor de groep `FRT`):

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

Een berekende waarde:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Een waarde die via een lijst wordt vertaald:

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

## Wat het volledige voorbeeld hieronder doet

| Mapping | ERP-acties | Gebruikte portaalgegevens |
| --- | --- | --- |
| Leverancier | `AddSupplier`, `UpdSupplier` | Leveranciersnummer (`SUNO`), naam (`SUNM`), land (`CSCD`), btw-nummer (`TINO`), plus vaste en voorwaardelijke waarden. |
| Adressen (`loop_on: address_details`) | `AddAddress` voor toevoegen en bijwerken | Leveranciersnummer, adres (`ADR1`), plaats (`TOWN`), postcode (`PONO`); de begindatum wordt berekend met `now()`. |
| Referenties (`loop_on: reference_details`) | `AddSupplierRef` voor toevoegen en bijwerken | Leveranciersnummer, referentietype, naam, telefoon en e-mail; het referentietype wordt via een lijst vertaald. |

## Volledig voorbeeld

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

**Gerelateerde handleidingen** · [Leverancier Instelling](README.md)
