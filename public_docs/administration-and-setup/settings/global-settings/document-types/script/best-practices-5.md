# Buenas prácticas

Recomendaciones para los scripts que se ejecutan en el procesamiento de documentos de DocBits. Para conocer el funcionamiento, consulte [Activación y administración de scripts](script-activation-and-management.md) y [Programación en DocBits](scripting-in-docbits/README.md).

## Mantenga cada script pequeño y con una sola finalidad

* Un script por tarea, por ejemplo «calcular la fecha de vencimiento» o «comprobar el proveedor». Los scripts pequeños son más fáciles de probar, desactivar y explicar.
* Varios scripts de un tipo de documento se ejecutan uno tras otro. Defina el **Orden de ejecución** cuando un script dependa del resultado de otro script con el mismo disparador (primero se ejecutan los números más bajos). Los scripts con disparadores distintos se ejecutan en el orden de los pasos de procesamiento.
* Dé a cada script un nombre que indique lo que hace.

## Elija el disparador con criterio

* Use `AFTER_FORMATTING` para comprobaciones y cálculos en documentos recién procesados; se ejecuta una vez por ejecución de procesamiento.
* Use `ON_FIELD_CHANGE` solo para reglas que deban reaccionar mientras una persona edita un documento, como «obligatorio si». Se ejecuta cada vez que cambia un campo, así que mantenga estos scripts breves.
* La lista de disparadores está en [Scripts de ejemplo](scripting-in-docbits/sample-scripts/README.md#disparadores).

## Use las funciones que ofrece DocBits

* Lea y escriba valores con `get_field_value()` y `set_field_value()` y marque el resultado con `set_field_as_invalid()` y `set_field_as_valid()`, para que los usuarios vean un mensaje claro en el campo.
* Proteja los cálculos: un campo puede estar vacío y `float("abc")` provoca un error. Envuelva las conversiones en `try` / `except ValueError` y use valores predeterminados.
* No confíe en `print()`; su salida va al registro del servidor y no es visible en el editor.

## Pruebe antes de activar

* Pruebe cada script nuevo o modificado en una organización de prueba con documentos representativos, incluidos documentos con campos vacíos y con valores inusuales.
* Una versión publicada es de solo lectura. Para cambiarla, cree un borrador desde **Version History**, pruebe el borrador y conviértalo después en la versión activa. Mantenga disponible la versión anterior para poder volver atrás.
* Los scripts que cambian estados, crean tareas o exportan documentos tienen efectos posteriores. Pruébelos con especial cuidado.

## Mantenga los scripts seguros y trazables

* No incluya contraseñas, tokens ni otros secretos en un script.
* Desactive un script que ya no se necesite (**Inactivo**) en lugar de dejarlo activo con una finalidad poco clara.
* Añada comentarios breves que expliquen el motivo de negocio («El proveedor X siempre envía el importe neto sin flete»), no solo lo que hace el código.
