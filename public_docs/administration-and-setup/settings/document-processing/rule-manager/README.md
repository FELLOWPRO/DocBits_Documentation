# Gestión de reglas

Rule Management define lo que hace DocBits cuando una factura no coincide con su pedido de compra (PO): por ejemplo, cuando difieren la cantidad, el precio unitario, los cargos adicionales o los impuestos. Un conjunto de reglas describe, para cada tipo de diferencia, si se aceptan los valores de la factura, si se usan en su lugar los valores del PO y cómo se transmite en la exportación una diferencia restante (por ejemplo, como cargo de línea o como nota de débito/crédito).

Úselo cuando exporte a un ERP y su proceso necesite un tratamiento definido de las desviaciones del PO. Los conjuntos de reglas los editan los administradores, normalmente junto con la persona responsable del mapeo de exportación al ERP. Un conjunto de reglas es un archivo TOML: puede seleccionarse como archivo de mapeo de una exportación a M3 (véase [Exportar](../export/README.md), opción **Select TOML**), por lo que también determina lo que se envía al ERP.

## Dónde encontrarlo

**Ajustes** → **Procesamiento de documentos** → **Búsqueda de datos maestros** → **Gestión de Reglas** (junto a **Lista de valores**). Si la entrada no está visible, un administrador puede comprobar si el módulo Rule Management está activado en **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-es.png" alt="Lista de Rule Management con el botón New; los nombres de los conjuntos de reglas están ocultos"><figcaption><p>Lista de Rule Management. Los nombres configurados están ocultos en este ejemplo.</p></figcaption></figure>

## La lista de conjuntos de reglas

| Columna | Significado |
| --- | --- |
| **Nombre** | Nombre del conjunto de reglas. Las entradas con una insignia naranja **Defecto** son plantillas suministradas con DocBits. |
| **Descripción** | Resumen breve de lo que gestiona el conjunto de reglas. |
| **Última Modificación Por** | Usuario que modificó por última vez el conjunto de reglas. |
| **Fecha De Última Modificación** | Momento del último cambio. |
| **Acciones** | El menú de la fila (tres puntos) ofrece **Editar**, **Duplicar** y **Borrar**. **Borrar** no se ofrece para las filas **Defecto**. |

**Nombre** y **Descripción** se pueden ordenar y filtrar; la lista muestra 25 filas por página.

Haga clic en **Nuevo** para crear un conjunto de reglas. Un conjunto de reglas nuevo parte de la plantilla por defecto cuando hay una disponible; el **Nombre** es obligatorio antes de poder guardar. Haga clic en una fila (o elija **Editar**) para abrir el editor.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-es.png" alt="Lista de Gestión de Reglas con el menú de la fila abierto, que muestra Editar, Duplicar y Borrar"><figcaption><p>El menú de la fila de un conjunto de reglas: Editar, Duplicar y Borrar.</p></figcaption></figure>

{% hint style="info" %}
Las plantillas **Defecto** son de solo lectura: se abren como «Ver Plantilla», sus casillas de reglas y **Guardar** están desactivados y no se pueden eliminar. Para adaptar una, duplíquela. La copia se nombra con el sufijo «(Copy)» y se puede editar libremente.
{% endhint %}

## El editor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-es.png" alt="Editor de reglas con los campos Nombre y Descripción, una fila Añadir regla con una lista desplegable Sección, la tabla de reglas con las columnas Activo, Nombre, Sección y Acciones, y el archivo TOML a la derecha"><figcaption><p>Editor de reglas (plantilla por defecto, solo lectura): las reglas a la izquierda, el archivo TOML subyacente a la derecha.</p></figcaption></figure>

* **Nombre** y **Descripción** identifican el conjunto de reglas en la lista.
* **Añadir regla**: introduzca un nombre de regla, elija la **Sección** a la que se aplica (**Líneas de coste**, **Líneas fiscales**, **Position Lines**, **Gastos de línea** o **Cargos de cabecera**) y haga clic en **Añadir regla**. La sección **Position Lines** se muestra como **Líneas de recibo** en la tabla de reglas.
* La tabla de reglas lista cada regla con su casilla **Activo**, su **Nombre** y su **Sección**, además de un menú **Acciones** (tres puntos) con **Delete** para la regla. Las reglas que no están activas no se aplican.
* Haga clic en una regla para seleccionarla. El botón **Añadir regla** cambia entonces a **Norma de actualización** (con **Cancelar**) y se abren los paneles **Criterios** y **Acciones** de esa regla (véase más abajo).
* El panel **Archivo TOML** muestra como texto la configuración completa del conjunto de reglas. Las reglas que añada se escriben en él; los usuarios avanzados pueden editarlo directamente.
* **Guardar** guarda el conjunto de reglas.
* **Prueba de exportación Json** abre un panel de prueba: introduzca un **Document id** y haga clic en **Prueba**. Muestra el JSON de exportación que el documento genera actualmente con la configuración de exportación guardada para su tipo de documento. Los cambios de reglas solo aparecen allí después de guardar el TOML y asignarlo en los ajustes de exportación (**Select TOML**); las ediciones sin guardar del editor no se usan. El botón también funciona con las plantillas **Defecto**, de modo que puede consultar su JSON de exportación antes de duplicar una.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-es.png" alt="El panel de prueba junto al archivo TOML con el campo Document id y el botón Prueba"><figcaption><p>El panel de prueba se abre junto al archivo TOML: introduzca un id de documento y haga clic en Prueba.</p></figcaption></figure>

Pruebe con un documento que represente la desviación que está configurando antes de confiar en un conjunto de reglas modificado en producción.

## Cómo se construyen las reglas

Cada regla consta de criterios y acciones, que se editan en los paneles **Criterios** y **Acciones** después de seleccionar una regla.

* Los **Criterios** deciden cuándo se aplica la regla. Elija el valor que se compara (por ejemplo, cantidad, precio unitario o cargo por unidad), el **Tipo de comparación** (**Diferencia** o **Value**) y el **Operador de comparación** (**Igual**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Dentro de la tolerancia**, **Outside tolerance**) e introduzca después el **Valor**. La selección **Approved** / **Rejected** solo se ofrece para **Outside tolerance**. Los criterios individuales se pueden eliminar de la tabla de criterios.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-es.png" alt="Paneles Criterios y Acciones de una regla seleccionada debajo de la tabla de reglas"><figcaption><p>Paneles Criterios y Acciones de la regla seleccionada.</p></figcaption></figure>

* Las **Acciones** indican qué hacer cuando se cumplen los criterios: elija el **Tipo de acción** (usar la línea de recepción, la línea de costes, el cargo de cabecera, el cargo de línea o la línea de impuestos, o crear la entrada correspondiente de nota de débito o de crédito; en la nota de crédito, también la línea de impuestos). Según la acción puede definir valores como cantidad, precio unitario, importe, elemento de coste, secuencia, cuenta contable, texto de justificante y **Dimensión 1** a **Dimensión 7**, y opcionalmente activar **Añadir expresión de condición** para restringir aún más la acción.

El archivo TOML contiene además un bloque de metadatos (versión, revisión, autor, descripción, hora de creación y de actualización) y una configuración de exportación que asigna los campos de DocBits a los campos de la exportación (cabecera, líneas de impuestos, cargos de cabecera del pedido, líneas de recepción, cargos de línea del pedido, líneas de costes, nota de débito y nota de crédito). Cambie la configuración de exportación solo junto con las personas responsables de la exportación al ERP.

## Ejemplos

La [plantilla TransactionConfig Pro](transactionconfig-pro-template/README.md) recorre 18 casos ilustrativos (cantidad, precio unitario, cargos e impuestos, cada uno dentro o fuera de la tolerancia, aprobado o rechazado) con cifras de ejemplo.

## Riesgos

* Los conjuntos de reglas influyen en los resultados del PO matching y en lo que se exporta al ERP. Una regla incorrecta puede provocar importes o documentos erróneos en el sistema de destino.
* Que una diferencia se convierta en nota de débito, nota de crédito, cargo de línea o en nada depende del conjunto de reglas y del mapeo de exportación. Confirme con su equipo de finanzas el tratamiento contable previsto.
* Eliminar un conjunto de reglas (o una sola regla) surte efecto de inmediato; no hay solicitud de confirmación. Duplique antes el conjunto de reglas si puede necesitarlo de nuevo.
