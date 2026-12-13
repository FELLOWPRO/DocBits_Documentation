# Configuración de exportación del portal de proveedores

<figure><img src="../../../.gitbook/assets/prior-t014-es.png" alt="Configuración de exportación del portal de proveedores."><figcaption><p>Configuración de exportación del portal de proveedores.</p></figcaption></figure>

## Descripción general

Cuando un proveedor se registra o cambia sus datos en el portal de proveedores, DocBits puede crear o actualizar al proveedor en su sistema ERP. La **configuración de exportación** define cómo: a qué programa del ERP se llama, qué campo del portal va a qué campo del ERP y qué valores fijos o calculados se añaden. La configuración es un archivo JSON, por lo que suele prepararla un consultor de integración o un administrador de DocBits que conozca tanto los campos del portal como los del ERP. Los ejemplos de esta página usan las interfaces de Infor ERP (programa `CRS620MI`).

Ábrala en **Ajustes → Configuración del proveedor → Configuración de exportación**. La página está disponible para los administradores.

## Cargar o cambiar la configuración

1. Abra **Configuración de exportación**.
2. En el panel izquierdo, las secciones **ION-Mapping File**, **IDM Mapping File** y **Supplier Details Mapping** tienen cada una un campo **URL**. Las dos primeras permiten además cargar un archivo de mapeo. Si antes se cargó un archivo, un botón **Download** permite recuperarlo.
3. La propia configuración JSON se muestra en el editor de la derecha. Edítela allí o sustitúyala por la plantilla predeterminada.
4. Seleccione **Save** para aplicar la configuración.

Otros botones del editor:

* **Use Default Template** sustituye el contenido actual por la plantilla de configuración predeterminada que proporciona DocBits. Úselo con cuidado, porque se reemplazan sus propios cambios en el editor.
* **Format** vuelve a formatear el JSON para que sea más fácil de leer.

{% hint style="warning" %}
La configuración controla lo que se escribe en su sistema ERP. Pruebe los cambios con un proveedor de prueba en un entorno que no sea de producción y conserve una copia de la configuración que funciona antes de cambiarla.
{% endhint %}

## Estructura del archivo de configuración

El archivo es una lista JSON. Cada entrada es un mapeo para un programa del ERP y define las acciones que se ejecutan, los campos que se mapean y las condiciones que se aplican.

| Clave | Significado | Ejemplo |
| --- | --- | --- |
| `program` | El programa del ERP al que se aplica el mapeo. | `"program": "CRS620MI"` |
| `actions` | Las acciones del ERP que se usan para añadir y para actualizar un registro. | `"add": "AddSupplier"`, `"update": "UpdSupplier"` |
| `mapping` | La lista de mapeos de campos. | Véase abajo. |
| `loop_on` | Repite el mapeo para cada elemento de una lista de los datos del portal, por ejemplo cada dirección o referencia de contacto. | `"loop_on": "address_details"` |

### Entradas de mapeo de campos

| Clave | Significado |
| --- | --- |
| `erp_field_name` | El nombre del campo en el sistema ERP. |
| `value_field_name` | El nombre del campo correspondiente en el portal de proveedores. |
| `main_value_field` | Un campo del registro principal del proveedor, usado dentro de un bucle. |
| `value` | Un valor fijo, usado cuando no hay un campo del portal. |
| `if_conditions` | Condiciones opcionales que cambian el valor según un campo del portal. |
| `value_field_calculated` | Un valor calculado en tiempo de ejecución, por ejemplo `now()` para la fecha actual. |
| `mapping_field_name` y `mapping_list` | Traducen un valor del portal a un valor del ERP mediante una lista. |

Ejemplos:

```json
{
    "erp_field_name": "SUNO",
    "value_field_name": "supplier_number"
}
```

Un valor fijo que cambia según el grupo de proveedores (`SUTY` es `0`, pero `5` para el grupo `FRT`):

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

Un valor calculado:

```json
{
    "erp_field_name": "STDT",
    "value_field_calculated": "now()"
}
```

Un valor traducido mediante una lista:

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

## Qué hace el ejemplo completo de abajo

| Mapeo | Acciones del ERP | Datos del portal usados |
| --- | --- | --- |
| Proveedor | `AddSupplier`, `UpdSupplier` | Número de proveedor (`SUNO`), nombre (`SUNM`), país (`CSCD`), identificación fiscal (`TINO`), además de valores fijos y condicionales. |
| Direcciones (`loop_on: address_details`) | `AddAddress` para añadir y actualizar | Número de proveedor, dirección (`ADR1`), ciudad (`TOWN`), código postal (`PONO`); la fecha de inicio se calcula con `now()`. |
| Referencias (`loop_on: reference_details`) | `AddSupplierRef` para añadir y actualizar | Número de proveedor, tipo de referencia, nombre, teléfono y correo electrónico; el tipo de referencia se traduce mediante una lista. |

## Ejemplo completo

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

**Guías relacionadas** · [Configuración del Proveedor](README.md)
