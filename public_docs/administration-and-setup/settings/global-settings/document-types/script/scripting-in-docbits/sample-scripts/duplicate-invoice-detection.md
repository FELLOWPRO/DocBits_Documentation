# Detección de Facturas Duplicadas

{% hint style="info" %}
**Requisito previo:** La búsqueda de texto completo debe estar habilitada para su organización (preferencia `OPENSEARCH_ENABLED`); consulte [Funciones de Búsqueda Fulltext y Vectorial](../fulltext-search-functions.md).
{% endhint %}

## ¿Qué hace este script?

Busca en el archivo de documentos facturas existentes con el mismo número de factura del mismo proveedor. Si se encuentra un posible duplicado, el campo del número de factura se marca como inválido.

{% hint style="warning" %}
**Posibles falsos positivos:** La búsqueda examina el texto completo de todos los documentos. Un número de factura también puede aparecer en otro documento del mismo proveedor, por ejemplo como referencia en una nota de crédito, y contar entonces como duplicado. Por eso el script solo muestra un aviso para que una persona lo compruebe, e ignora el documento actual. Solo se comparan los documentos con los estados `ready_for_validation` y `exported`; los documentos rechazados o eliminados no se cuentan. Ajuste la lista de `status=` a su flujo de procesamiento.
{% endhint %}

## Disparador

`AFTER_FORMATTING` en tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

```python
inv_id = get_field_value(document_data, "invoice_id", "")
vendor = get_field_value(document_data, "supplier_name", "")

if inv_id and vendor:
    existing = fulltext_search(
        inv_id,
        vendor_name=vendor,
        status="ready_for_validation,exported",
        size=5
    )
    current_doc_id = document_json["doc_id"]
    duplicates = [
        d for d in existing
        if d["doc_id"] != current_doc_id
        and d.get("doc_type") == "INVOICE"   # ignore credit notes and other documents that mention the number
    ]

    if duplicates:
        dup = duplicates[0]
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Posible duplicado: {dup['name']} ({dup.get('status', 'unknown')})"
        )
```

## Funciones Utilizadas

- [get\_field\_value()](../field-functions.md#get\_field\_value)
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search)
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid)
