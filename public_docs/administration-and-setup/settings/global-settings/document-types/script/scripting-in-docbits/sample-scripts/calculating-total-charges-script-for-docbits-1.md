# Cálculo de Cargos Totales

## ¿Qué hace este script?

Suma cargos adicionales, aquí flete y embalaje, y escribe la suma en el campo `total_charges`. Úselo cuando sus documentos lleven los cargos en campos separados y la exportación necesite un total.

## Antes de usarlo

Los nombres de campo `additional_amount_2` (flete) y `additional_amount` (embalaje) y el campo de destino `total_charges` son ejemplos. Sustitúyalos por los campos de su tipo de documento.

## Disparador

`AFTER_FORMATTING` en tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignore values that are not plain numbers

# set_field_value creates the field if it does not exist
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Explicación Paso a Paso

1. **Leer los importes de flete y embalaje** con `get_field_value()`.
2. **Sumar los valores que son números**. Los campos vacíos cuentan como 0, y un valor que no es un número simple se omite en lugar de detener el script.
3. **Escribir la suma** con dos decimales en `total_charges`. El campo se crea automáticamente si no existe.

## Funciones Utilizadas

- [get\_field\_value()](../field-functions.md#get_field_value) — Leer el valor de un campo
- [set\_field\_value()](../field-functions.md#set_field_value) — Escribir el valor de un campo; crea el campo si es necesario
