# Completar Campos Faltantes desde el Historial de Documentos

{% hint style="info" %}
**Requisito previo:** La búsqueda de texto completo debe estar habilitada para su organización (preferencia `OPENSEARCH_ENABLED`); consulte [Funciones de Búsqueda Fulltext y Vectorial](../fulltext-search-functions.md).
{% endhint %}

## ¿Qué hace este script?

Cuando un documento tiene número de orden de compra pero no nombre de proveedor, el script busca en el archivo facturas anteriores que mencionen el mismo número de OC y rellena el nombre del proveedor que encuentra allí. Ahorra escritura, pero el valor procede de otro documento, así que debe comprobarse.

{% hint style="warning" %}
**Rellene solo campos poco críticos y nunca importes.** La búsqueda en el archivo encuentra cualquier documento que contenga el número de OC, no necesariamente uno del mismo proveedor o de la misma entrega. Copie solo valores descriptivos, como un nombre de proveedor o una condición de pago, y haga que una persona los confirme. No copie importes (por ejemplo `total_amount`) de otro documento: un importe erróneo pasaría a la exportación.
{% endhint %}

## Disparador

`AFTER_FORMATTING` en el tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Search archive for documents with this PO number
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## Explicación Paso a Paso

1. **Leer el número de OC y el proveedor** del documento actual.
2. **Comprobar la condición**: continuar solo si existe un número de OC pero falta el proveedor.
3. **Buscar en el archivo** otras facturas que contengan el número de OC, excluyendo el documento actual.
4. **Copiar el nombre del proveedor** de la primera coincidencia que tenga uno y marcar el campo, para que el revisor confirme la sugerencia.

## Funciones Utilizadas

- [get\_field\_value()](../field-functions.md#get_field_value) — Leer el valor de un campo
- [fulltext\_search()](../fulltext-search-functions.md#fulltext_search) — Buscar en el texto OCR de todos los documentos
- [set\_field\_value()](../field-functions.md#set_field_value) — Escribir el valor de un campo
- [set\_field\_as\_invalid()](../field-functions.md#set_field_as_invalid) — Mostrar un mensaje de validación
