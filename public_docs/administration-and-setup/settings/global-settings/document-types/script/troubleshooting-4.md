# Solución de problemas

Motivos habituales por los que un script no hace lo que espera, y qué comprobar. El editor muestra el script; la lista de scripts muestra su disparador, orden de ejecución, versión y estado (consulte [Activación y administración de scripts](script-activation-and-management.md)).

## El script no se ejecuta en absoluto

| Comprobación | Explicación |
| --- | --- |
| ¿Está el script **Activo**? | Un script inactivo no se ejecuta durante el procesamiento de documentos. Compruebe el interruptor de la tarjeta del script. |
| ¿Está activa la versión correcta? | Guardar un borrador no lo activa. En **Version History**, la versión marcada como **ACTIVE** es la que se ejecuta. |
| ¿Está asignado al tipo de documento correcto? | Un script solo se ejecuta para los documentos del tipo de documento seleccionado en el script. |
| ¿Es correcto el disparador? | Un script con `AFTER_FORMATTING` se ejecuta una vez por ejecución de procesamiento y no reacciona a ediciones posteriores de un usuario; para eso, el disparador es `ON_FIELD_CHANGE`. Consulte [Scripts de ejemplo](scripting-in-docbits/sample-scripts/README.md#disparadores). |
| ¿Otro script sobrescribe el resultado? | Los scripts con el mismo disparador se ejecutan según el orden de ejecución, y un script con un número mayor puede volver a cambiar un valor. Los scripts con disparadores distintos se ejecutan en el orden de los pasos de procesamiento (por ejemplo, **After Extraction** antes de **Before Validation**), con independencia de sus números; **All** se ejecuta al final. Compruebe las etiquetas de disparador y de **Execution order** en las tarjetas. |

## El script se ejecuta, pero el resultado es incorrecto o falta

| Síntoma | Causa probable | Qué hacer |
| --- | --- | --- |
| Un campo queda vacío o sin cambios | El nombre del campo en el script difiere del nombre del campo de su tipo de documento | Compare el nombre con la lista de campos del tipo de documento. |
| `ValueError` al calcular | El valor está vacío o no es un número simple, por ejemplo `1.234,56` o una cadena vacía | Convierta con `try` / `except ValueError` y use un valor predeterminado, como en los [ejemplos](scripting-in-docbits/sample-scripts/README.md). |
| No se encuentra una tabla | El nombre de la tabla en `tables_dict.get("...")` no es el nombre de su tabla | Compruebe el nombre de la tabla del tipo de documento. Un script que trabaja con `INVOICE_TABLE` no encuentra nada en otra tabla. |
| Una fecha o un importe se ve distinto de lo esperado | Los valores se formatean con el formato de fecha e importe del documento | Use `set_date_value()` y `set_amount_value()`, que aplican el formato; consulte [Funciones de Campo](scripting-in-docbits/field-functions.md). |
| Una función de búsqueda genera `Fulltext search license is missing` | La búsqueda de texto completo no está habilitada para la organización | Consulte [Funciones de Búsqueda Fulltext y Vectorial](scripting-in-docbits/fulltext-search-functions.md) o consulte con su contacto de DocBits. |

## Cómo encontrar la causa

1. Reproduzca el problema con un único documento de prueba en una organización de prueba.
2. Haga visibles los valores intermedios: use `set_field_as_invalid()` o `set_field_as_valid()` con un mensaje que contenga el valor, por ejemplo `f"net={net}"`. La salida de `print()` va al registro del servidor, no al editor. Elimine después esos mensajes de prueba.
3. Desactive temporalmente otros scripts del tipo de documento, o compare su orden de ejecución, para averiguar qué script cambia el valor.
4. Cambie una sola cosa cada vez en un borrador, pruébela y solo entonces convierta el borrador en la versión activa.
5. Si usa el [asistente de IA en el editor de scripts](script-ai-assistant.md), indíquele el síntoma y un valor de ejemplo; compruebe su sugerencia con esta página antes de activarla.

Si la causa sigue sin estar clara, contacte con el soporte indicando el nombre del script, la versión, el tipo de documento, el disparador y un documento de ejemplo.
