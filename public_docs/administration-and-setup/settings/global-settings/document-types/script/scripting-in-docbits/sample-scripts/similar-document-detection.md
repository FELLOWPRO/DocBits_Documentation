# Detección de Documentos Similares (Búsqueda Vectorial)

{% hint style="info" %}
**Requisito previo:** La búsqueda de texto completo debe estar habilitada para su organización (preferencia `OPENSEARCH_ENABLED`); consulte [Funciones de Búsqueda Fulltext y Vectorial](../fulltext-search-functions.md).
{% endhint %}

## ¿Qué hace este script?

Busca documentos cuyo contenido es casi idéntico al del documento actual y muestra un **aviso** en el número de factura. El aviso ayuda a una persona a decidir si el documento es una copia reenviada de una factura que ya se procesó.

{% hint style="warning" %}
**Por qué es solo un aviso:** Las facturas del mismo proveedor suelen usar el mismo diseño y una redacción parecida, así que incluso facturas distintas pueden ser muy similares. Una similitud alta por sí sola no es, por tanto, prueba de un duplicado ni de fraude. Use un umbral alto (por ejemplo, 98 % o más) y deje que una persona decida en el paso de revisión. Para una comprobación exacta de duplicados, use [Detección de Facturas Duplicadas](duplicate-invoice-detection.md).
{% endhint %}

## Disparador

`AFTER_FORMATTING` en tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## Explicación Paso a Paso

1. **Obtener el ID del documento actual** desde `document_json`.
2. **Buscar documentos similares** con `vector_search()`, que devuelve los 5 documentos más cercanos.
3. **Aplicar un umbral alto**: solo un documento con una similitud del 98 % o más activa el aviso.
4. **Mostrar el aviso** en el número de factura con el nombre del documento similar, para que el revisor pueda abrirlo y compararlo.

## Cómo Funciona la Búsqueda Vectorial

Cuando se indexa un documento, su texto se convierte en una huella numérica. `vector_search()` devuelve los documentos cuya huella es la más cercana, es decir, documentos con un contenido similar aunque las palabras exactas difieran. La similitud se muestra como porcentaje.

## Funciones Utilizadas

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Encontrar documentos semánticamente similares
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar un mensaje de validación
