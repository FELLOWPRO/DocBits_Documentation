---
description: Un script que establece USD como moneda predeterminada y comprueba que la moneda es uno de los códigos aceptados
---

# USD como Moneda Predeterminada

## ¿Qué hace este script?

Rellena un campo de moneda vacío con `USD`, convierte dos grafías largas habituales del dólar estadounidense al código `USD` y marca el campo como no válido si el valor final no es uno de los códigos de moneda aceptados. Solo cambia el campo `currency` del documento; no convierte ningún importe.

## Antes de usarlo

Los códigos aceptados de la lista (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) son ejemplos. Sustitúyalos por las monedas que procesa realmente.

## Disparador

`AFTER_FORMATTING` en tipo de documento **INVOICE**. El disparador se selecciona al crear el script; consulte [Scripts de Ejemplo](README.md#disparadores).

## Script Completo

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalize
if not currency:
    currency = "USD"                       # default for an empty field
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Check against the accepted codes
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Explicación Paso a Paso

1. **Leer la moneda** del documento.
2. **Normalizarla**: un valor vacío pasa a ser `USD`, y las grafías «USD US Dollar» y «U.S. Dollars» pasan a ser `USD`.
3. **Escribir el valor de nuevo** y conservarlo en la variable `currency`, de modo que la comprobación siguiente vea el valor final.
4. **Comprobar el código** frente a la lista de monedas aceptadas y mostrar un mensaje de validación si no está en la lista.

## Funciones Utilizadas

- [get\_field\_value()](../field-functions.md#get_field_value) — Leer el valor de un campo
- [set\_field\_value()](../field-functions.md#set_field_value) — Escribir el valor de un campo
- [set\_field\_as\_invalid()](../field-functions.md#set_field_as_invalid) — Mostrar un mensaje de validación
- [set\_field\_as\_valid()](../field-functions.md#set_field_as_valid) — Borrar el mensaje de validación
