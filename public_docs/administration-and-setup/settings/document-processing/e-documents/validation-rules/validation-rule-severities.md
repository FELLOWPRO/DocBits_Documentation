# Gravedad de las reglas

Cada regla de validación tiene una gravedad. Puede cambiar la gravedad de cada regla para su organización, por ejemplo para tolerar un fallo de formato menor de un buen proveedor. Esta página pertenece a [Validación de facturas electrónicas](./). Solo los administradores de la organización pueden cambiar las gravedades.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-es.png" alt="La tarjeta ¿Qué significan estos niveles de gravedad? seguida de la tabla de reglas con filtros, el enlace de restablecer y el menú desplegable Gravedad por regla"><figcaption><p>La explicación de los niveles de gravedad y la tabla de reglas con un menú desplegable Gravedad por regla.</p></figcaption></figure>

## La tabla de reglas

La tabla de reglas, al final de la pestaña **Normas y políticas**, enumera todas las reglas de validación (más de 1600). Redúzcala con los filtros:

| Filtro | Uso |
| --- | --- |
| **Capa** | El grupo de comprobaciones al que pertenece una regla, por ejemplo _formato PDF L0_. |
| **Perfil** | El perfil de factura electrónica al que se aplica la regla. |
| **Version** | La versión del estándar a la que se aplica la regla. |
| **Código o campo de búsqueda** | Encuentre una regla por su código o por el campo de la factura que comprueba. |

Cada fila muestra **Capa**, **Código**, **Perfil**, **Version**, **Campo** y la **Gravedad**. Abra la flecha **Detalles** al inicio de la fila para leer qué comprueba la regla.

## Cambiar una gravedad

Seleccione un nuevo valor en el menú desplegable **Gravedad** de la regla. Las opciones son **Error fatal**, **Error**, **Advertencia** e **Información**. Debajo del menú desplegable la tabla muestra la gravedad **Default** de la regla, de modo que siempre ve a qué valor volvería.

* **Finalidad:** adaptar el rigor de reglas individuales a su proceso y a sus proveedores.
* **Efecto:** el cambio se aplica solo a su organización y a las nuevas comprobaciones. Por ejemplo, bajar una regla de **Error** a **Advertencia** significa que un hallazgo de esta regla ya no detiene el documento; solo aparece en el informe de validación. Los informes ya guardados no cambian.
* **Nivel mínimo:** algunas reglas no pueden bajar de **Error fatal** o **Error**. La tabla muestra entonces una indicación como «Nivel mínimo Error fatal: un nivel inferior permitiría que un documento sin revisar se considerara válido.». Estas reglas detienen la propia comprobación, por lo que un nivel inferior dejaría pasar un documento que no se ha comprobado.
* **Predeterminado:** las gravedades definidas por los estándares. Cada regla modificada queda registrada en el [registro de cambios](validation-change-log.md).

## Restablecer

El enlace rojo **Restablecer todos los ajustes de reglas (n)** situado encima de la tabla devuelve todas las reglas modificadas a su valor predeterminado. `n` es el número de reglas que ha cambiado. Úselo si los ajustes se han vuelto confusos. Los ajustes eliminados aparecen en el [registro de cambios](validation-change-log.md) con la acción **Anulación eliminada**.

{% hint style="warning" %}
Baje la gravedad de una regla solo si está seguro de que el hallazgo es inofensivo para su proceso. Las reglas proceden de los estándares oficiales. Si reduce la gravedad de una regla, se aceptan facturas que incumplen el estándar, lo que puede importar si la factura debe ser jurídicamente válida, por ejemplo a efectos fiscales.
{% endhint %}

## Significado de las gravedades

El significado de **Error fatal**, **Error**, **Advertencia** e **Información** se explica en [Configuración de validación y versiones aceptadas](validation-setup.md#gravedades) y en la tarjeta **¿Qué significan estos niveles de gravedad?** de la página. Una gravedad modificada también aparece en el [informe de validación](validation-report.md), en la columna **Your organisation**.

El asistente conserva los niveles de gravedad ajustados manualmente. Antes de guardar, revise las versiones, los perfiles, el bloqueo y las notificaciones. Los informes anteriores no cambian. [Configuración de validación y versiones aceptadas](validation-setup.md)
