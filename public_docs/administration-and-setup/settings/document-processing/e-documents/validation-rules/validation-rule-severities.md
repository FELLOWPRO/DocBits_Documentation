# Gravedad de las reglas

Cada regla de validación tiene una gravedad. Puede cambiar la gravedad de cada regla para su organización, por ejemplo para tolerar un fallo de formato menor de un buen proveedor. Esta página pertenece a [Validación de facturas electrónicas](./). Solo los administradores de la organización pueden cambiar las gravedades.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-es.png" alt="La tabla de reglas completa con el ajuste de gravedad por regla"><figcaption><p>La tabla de reglas completa con el ajuste de gravedad por regla</p></figcaption></figure>

## La tabla de reglas

La tabla de reglas, al final de la pestaña **Normas y políticas**, enumera todas las reglas de validación (más de 1600). Redúzcala con los filtros:

| Filtro | Uso |
| --- | --- |
| **Check level** | El grupo de comprobaciones al que pertenece una regla, por ejemplo _PDF format L0_. |
| **Profile** | El perfil de factura electrónica al que se aplica la regla. |
| **Version** | La versión del estándar a la que se aplica la regla. |
| **Search code or field** | Encuentre una regla por su código o por el campo de la factura que comprueba. |

Cada fila muestra **Check Level**, **Code**, **Profile**, **Version**, **Field** y la **Severity**. Abra la flecha **Details** al inicio de la fila para leer qué comprueba la regla.

## Cambiar una gravedad

Seleccione un nuevo valor en el menú desplegable **Severity** de la regla. Las opciones son **Fatal error**, **Error**, **Warning** e **Information**. Debajo del menú desplegable la tabla muestra la gravedad **Default** de la regla, de modo que siempre ve a qué valor volvería.

* **Finalidad:** adaptar el rigor de reglas individuales a su proceso y a sus proveedores.
* **Efecto:** el cambio se aplica solo a su organización y a las nuevas comprobaciones. Por ejemplo, bajar una regla de **Error** a **Warning** significa que un hallazgo de esta regla ya no detiene el documento; solo aparece en el informe de validación. Los informes ya guardados no cambian.
* **Nivel mínimo:** algunas reglas no pueden bajar de **Fatal error** o **Error**. La tabla muestra entonces la indicación «Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid.». Estas reglas detienen la propia comprobación, por lo que un nivel inferior dejaría pasar un documento que no se ha comprobado.
* **Predeterminado:** las gravedades definidas por los estándares. Cada regla modificada queda registrada en el [registro de cambios](validation-change-log.md).

## Restablecer

El enlace rojo **Reset all rule adjustments (n)** situado encima de la tabla devuelve todas las reglas modificadas a su valor predeterminado. `n` es el número de reglas que ha cambiado. Úselo si los ajustes se han vuelto confusos. Los ajustes eliminados aparecen en el [registro de cambios](validation-change-log.md) con la acción **Override removed**.

{% hint style="warning" %}
Baje la gravedad de una regla solo si está seguro de que el hallazgo es inofensivo para su proceso. Las reglas proceden de los estándares oficiales. Si reduce la gravedad de una regla, se aceptan facturas que incumplen el estándar, lo que puede importar si la factura debe ser jurídicamente válida, por ejemplo a efectos fiscales.
{% endhint %}

## Significado de las gravedades

El significado de **Fatal error**, **Error**, **Warning** e **Information** se explica en [Configuración de validación y versiones aceptadas](validation-setup.md#gravedades) y en la tarjeta **What do these severities mean?** de la página. Una gravedad modificada también aparece en el [informe de validación](validation-report.md), en la columna **Your organisation**.

Nota: volver a ejecutar el asistente de configuración [sustituye todos los cambios manuales de gravedad](validation-setup.md#configuracion-de-validacion).
