# Eliminar Líneas Vacías y Comprobar el Importe Neto

## ¿Qué hace este script?

Dos pasos en un solo script para facturas con una tabla de líneas:

1. **Eliminar las líneas vacías.** Las líneas en las que la cantidad y el importe de la línea están vacíos o son cero se marcan como eliminadas. Estas líneas suelen ser pies de página o filas en blanco que se leyeron por error como líneas de tabla, y de lo contrario se exportarían.
2. **Comprobar los totales.** Se suman los importes de línea y se comparan con el importe neto del documento. Si difieren en más de 0,05, el importe neto se marca como no válido para que una persona lo compruebe.

## Antes de usarlo

* La tabla `INVOICE_TABLE`, las columnas `TOTAL_AMOUNT` y `QUANTITY` y el campo `net_amount` son ejemplos; use los nombres de su tipo de documento.
* El script marca las líneas con `is_deleted`; no usa `remove_rows_from_table()`. Pruébelo con documentos de muestra y compruebe las líneas en la pantalla de validación antes de confiar en él. Para eliminar filas por posición, consulte [Funciones de Tabla](../table-functions.md#remove_rows_from_table).
* La tolerancia 0,05 es un ejemplo. [Validación de Suma de Tabla](table-sum-validation.md) usa 0,01; elija un único valor para todos sus scripts.

## Disparador

`AFTER_FORMATTING` en tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Step 1: mark lines with empty quantity and amount as deleted
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # leave lines with non-numeric values untouched

    # Step 2: compare the sum of the remaining lines with the net amount
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Explicación Paso a Paso

1. **Leer la tabla** `INVOICE_TABLE`. No ocurre nada si el documento no tiene esa tabla.
2. **Marcar las líneas vacías**: una línea se marca como eliminada cuando la cantidad y el importe de la línea son ambos cero o están vacíos.
3. **Sumar las líneas restantes** (las líneas eliminadas se omiten).
4. **Comparar** la suma con el importe neto. Si la diferencia es superior a 0,05, el importe neto se marca como no válido con el código `AMOUNTS_MISMATCH` y el mensaje «Invoice total mismatches lines total».

Esto ayuda a mantener la coherencia de los datos para un sistema ERP que espera importes exactos.

## Funciones Utilizadas

- [get\_column\_value()](../table-functions.md#get_column_value) — Leer valores de columna de las filas
- [get\_field\_value()](../field-functions.md#get_field_value) — Leer el importe neto
- [set\_field\_as\_invalid()](../field-functions.md#set_field_as_invalid) — Mostrar un mensaje de validación
