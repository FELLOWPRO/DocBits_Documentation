# Búsqueda de Texto de Cumplimiento (Reverse Charge)

{% hint style="info" %}
**Requisito previo:** La búsqueda de texto completo debe estar habilitada para su organización (preferencia `OPENSEARCH_ENABLED`); consulte [Funciones de Búsqueda Fulltext y Vectorial](../fulltext-search-functions.md).
{% endhint %}

## ¿Qué hace este script?

Muestra cómo usar el archivo de documentos para ver si un proveedor ha usado una frase de cumplimiento como «REVERSE CHARGE» en facturas anteriores, y para remitir al revisor a ellas. Como la búsqueda en el archivo abarca **todos** los documentos de la organización, nunca debe decidir por sí sola qué contiene la factura actual.

{% hint style="warning" %}
**No establezca el código fiscal a partir del archivo.** `fulltext_search()` busca en todos los documentos. Si alguna factura del archivo contiene la frase, la búsqueda devuelve un resultado para cada factura nueva. Para comprobar si el documento **actual** contiene la frase, lea su propio texto con `get_document_content()`, como se muestra en [Detección de Código Fiscal](tax-code-detection.md).
{% endhint %}

## Disparador

`AFTER_FORMATTING` en tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

El script busca facturas anteriores del **mismo proveedor** que contengan la frase y solo muestra un aviso.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## Variante: Búsqueda Fuzzy (Tolerante a Errores OCR)

Use `search_type="fuzzy"` para encontrar también textos con errores de lectura OCR como «REVERS CHARG» (hasta 2 caracteres de diferencia). Encuentra más, pero también produce más falsos positivos.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Explicación Paso a Paso

1. **Leer el nombre del proveedor** del documento actual.
2. **Buscar la frase en el archivo**, limitada a las facturas de ese proveedor.
3. **Excluir el documento actual** de los resultados.
4. **Mostrar un aviso** en el código fiscal, para que el revisor compruebe el tratamiento fiscal. El script no cambia el código fiscal.

## Funciones Utilizadas

- [fulltext\_search()](../fulltext-search-functions.md#fulltext_search) — Buscar en el texto OCR de todos los documentos
- [set\_field\_as\_invalid()](../field-functions.md#set_field_as_invalid) — Mostrar un mensaje de validación
