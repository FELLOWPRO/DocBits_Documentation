# Konfiguracja eksportu dla portalu dostawców

<figure><img src="../../../.gitbook/assets/prior-t014-pl.png" alt="Konfiguracja eksportu portalu dostawców."><figcaption><p>Konfiguracja eksportu portalu dostawców.</p></figcaption></figure>

## Przegląd

Gdy dostawca rejestruje się lub zmienia swoje dane w portalu dostawców, DocBits może utworzyć lub zaktualizować dostawcę w Twoim systemie ERP. **Konfiguracja eksportu** określa, jak to się dzieje: który program ERP jest wywoływany, które pole portalu trafia do którego pola ERP oraz jakie stałe lub obliczane wartości są dodawane. Konfiguracja jest plikiem JSON, więc zwykle przygotowuje ją konsultant integracji lub administrator DocBits, który zna zarówno pola portalu, jak i pola ERP. Przykłady na tej stronie używają interfejsów Infor ERP (program `CRS620MI`).

Otwórz ją w **Settings → Supplier Settings → Export Configuration**. Strona jest dostępna dla administratorów.

## Przesyłanie lub zmiana konfiguracji

1. Otwórz **Export Configuration**.
2. W lewym panelu sekcje **ION-Mapping File**, **IDM Mapping File** i **Supplier Details Mapping** mają każda pole **URL**. Dwie pierwsze pozwalają także przesłać plik mapowania. Jeśli plik został przesłany wcześniej, przycisk **Download** umożliwia jego pobranie.
3. Sama konfiguracja JSON jest pokazana w edytorze po prawej. Edytuj ją tam albo zastąp szablonem domyślnym.
4. Wybierz **Save**, aby zastosować konfigurację.

Dalsze przyciski w edytorze:

* **Use Default Template** zastępuje bieżącą treść domyślnym szablonem konfiguracji dostarczonym przez DocBits. Używaj go świadomie, ponieważ Twoje zmiany w edytorze zostaną zastąpione.
* **Format** formatuje JSON tak, aby był łatwiejszy do czytania.

{% hint style="warning" %}
Konfiguracja kontroluje, co jest zapisywane w Twoim systemie ERP. Najpierw przetestuj zmiany na testowym dostawcy w środowisku nieprodukcyjnym i zachowaj kopię działającej konfiguracji, zanim ją zmienisz.
{% endhint %}

## Struktura pliku konfiguracyjnego

Plik jest listą JSON. Każdy wpis to mapowanie dla jednego programu ERP i definiuje akcje do wykonania, pola do zmapowania oraz ewentualne warunki.

| Klucz | Znaczenie | Przykład |
| --- | --- | --- |
| `program` | Program ERP, którego dotyczy mapowanie. | `"program": "CRS620MI"` |
| `actions` | Akcje ERP używane do dodawania i aktualizacji rekordu. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | Lista mapowań pól. | Zobacz poniżej. |
| `loop_on` | Powtarza mapowanie dla każdego elementu listy w danych portalu, na przykład dla każdego adresu lub osoby kontaktowej. | `"loop_on": "address_details"` |

### Wpisy mapowania pól

| Klucz | Znaczenie |
| --- | --- |
| `erp_field_name` | Nazwa pola w systemie ERP. |
| `value_field_name` | Odpowiadająca nazwa pola w portalu dostawców. |
| `main_value_field` | Pole głównego rekordu dostawcy, używane wewnątrz pętli. |
| `value` | Stała wartość, używana, gdy nie ma pola portalu. |
| `if_conditions` | Opcjonalne warunki zmieniające wartość w zależności od pola portalu. |
| `value_field_calculated` | Wartość obliczana w czasie działania, na przykład `now()` dla bieżącej daty. |
| `mapping_field_name` i `mapping_list` | Tłumaczą wartość z portalu na wartość ERP za pomocą listy. |

Przykłady:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Stała wartość, która zmienia się w zależności od grupy dostawców (`SUTY` wynosi `0`, ale `5` dla grupy `FRT`):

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

Wartość obliczana:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Wartość tłumaczona przez listę:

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

## Co robi pełny przykład poniżej

| Mapowanie | Akcje ERP | Wykorzystane dane portalu |
| --- | --- | --- |
| Dostawca | `AddSupplier`, `UpdSupplier` | Numer dostawcy (`SUNO`), nazwa (`SUNM`), kraj (`CSCD`), numer podatkowy (`TINO`) oraz wartości stałe i warunkowe. |
| Adresy (`loop_on: address_details`) | `AddAddress` dla dodawania i aktualizacji | Numer dostawcy, adres (`ADR1`), miasto (`TOWN`), kod pocztowy (`PONO`); data początkowa jest obliczana za pomocą `now()`. |
| Referencje (`loop_on: reference_details`) | `AddSupplierRef` dla dodawania i aktualizacji | Numer dostawcy, typ referencji, nazwa, telefon i e-mail; typ referencji jest tłumaczony przez listę. |

## Pełny przykład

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

**Powiązane instrukcje** · [Ustawienia Dostawcy](README.md)
