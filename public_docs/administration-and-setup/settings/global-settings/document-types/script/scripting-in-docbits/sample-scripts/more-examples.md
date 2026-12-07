# Formatear y Combinar Campos

Dos ejemplos breves para valores de campo que deben seguir un formato fijo. Ambos usan el disparador `AFTER_FORMATTING`; consulte [Scripts de Ejemplo](README.md#disparadores) para saber dónde se selecciona. Los nombres de campo son ejemplos; sustitúyalos por los campos de su tipo de documento.

## Rellenar números de referencia con ceros a la izquierda

**Finalidad:** Algunos sistemas externos o autoridades esperan números de referencia de una longitud fija, por ejemplo 10 caracteres. El script rellena a la izquierda con ceros los números más cortos, por ejemplo `12345` pasa a ser `0000012345`. Se aplica a un tipo de documento con un campo `reference_number`, como un certificado de exportación.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Pad to a minimum length of 10 characters
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Un campo vacío se deja sin cambios. Compruebe la longitud necesaria con el sistema receptor antes de usar el script.

## Construir un número de factura extendido

**Finalidad:** Combina el número de factura y el número de pedido en un único identificador, por ejemplo `INV-1001-PO-77`, para facilitar el seguimiento de los documentos. El resultado se escribe en el campo `invoice_extended_number`, que se crea si no existe.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Join the parts that are present, separated by a hyphen
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Si falta una parte, solo se usa la parte disponible. Si faltan ambas, el campo no se modifica.

## Funciones utilizadas

- [get\_field\_value()](../field-functions.md#get_field_value) — Leer el valor de un campo
- [set\_field\_value()](../field-functions.md#set_field_value) — Escribir el valor de un campo; crea el campo si es necesario
