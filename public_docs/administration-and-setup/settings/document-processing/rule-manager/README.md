# Gestión de reglas

Rule Management define lo que hace DocBits cuando una factura no coincide con su pedido de compra (PO): por ejemplo, cuando difieren la cantidad, el precio unitario, los cargos adicionales o los impuestos. Un conjunto de reglas describe, para cada tipo de diferencia, si se aceptan los valores de la factura, si se usan en su lugar los valores del PO y cómo se transmite en la exportación una diferencia restante (por ejemplo, como cargo de línea o como nota de débito/crédito).

Úselo cuando exporte a un ERP y su proceso necesite un tratamiento definido de las desviaciones del PO. Los conjuntos de reglas los editan los administradores, normalmente junto con la persona responsable del mapeo de exportación al ERP. Un conjunto de reglas es un archivo TOML: puede seleccionarse como archivo de mapeo de una exportación a M3 (véase [Exportar](../export.md), opción **Select TOML**), por lo que también determina lo que se envía al ERP.

## Dónde encontrarlo

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management** (junto a **List of Values**). Si la entrada no está visible, un administrador puede comprobar si el módulo Rule Management está activado en **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-es.png" alt="Lista de Rule Management con el botón New; los nombres de los conjuntos de reglas están ocultos"><figcaption><p>Lista de Rule Management. Los nombres configurados están ocultos en este ejemplo.</p></figcaption></figure>

## La lista de conjuntos de reglas

| Columna | Significado |
| --- | --- |
| **Name** | Nombre del conjunto de reglas. Las entradas con una insignia naranja **Default** son plantillas suministradas con DocBits. |
| **Description** | Resumen breve de lo que gestiona el conjunto de reglas. |
| **Last Modified By** | Usuario que modificó por última vez el conjunto de reglas. |
| **Last Modified At** | Momento del último cambio. |
| **Actions** | El menú de la fila (tres puntos) ofrece **Edit**, **Duplicate** y **Delete**. **Delete** no se ofrece para las filas **Default**. |

**Name** y **Description** se pueden ordenar y filtrar; la lista muestra 25 filas por página.

Haga clic en **New** para crear un conjunto de reglas. Un conjunto de reglas nuevo parte de la plantilla por defecto cuando hay una disponible; el **Name** es obligatorio antes de poder guardar. Haga clic en una fila (o elija **Edit**) para abrir el editor.

{% hint style="info" %}
Las plantillas **Default** son de solo lectura: se abren como «View Template», sus casillas de reglas, **Save** y **Test Export Json** están desactivados y no se pueden eliminar. Para adaptar una, duplíquela. La copia se nombra con el sufijo «(Copy)» y se puede editar libremente.
{% endhint %}

## El editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-es.png" alt="Editor de reglas con los campos Name y Description, una fila Add Rule con una lista desplegable Section, la tabla de reglas con las columnas Active, Name y Section, y el archivo TOML a la derecha"><figcaption><p>Editor de reglas: las reglas a la izquierda, el archivo TOML subyacente a la derecha.</p></figcaption></figure>

* **Name** y **Description** identifican el conjunto de reglas en la lista.
* **Add Rule**: introduzca un nombre de regla, elija la **Section** a la que se aplica (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** o **Header Charges**) y haga clic en **Add Rule**. La sección **Position Lines** se muestra como **Receipt Lines** en la tabla de reglas.
* La tabla de reglas lista cada regla con su casilla **Active**, su **Name** y su **Section**, además de un menú **Actions** (tres puntos) con **Delete** para la regla. Las reglas que no están activas no se aplican.
* Haga clic en una regla para seleccionarla. El botón **Add Rule** cambia entonces a **Update Rule** (con **Cancel**) y se abren los paneles **Criteria** y **Actions** de esa regla (véase más abajo).
* El panel **TOML-File** muestra como texto la configuración completa del conjunto de reglas. Las reglas que añada se escriben en él; los usuarios avanzados pueden editarlo directamente.
* **Save** guarda el conjunto de reglas.
* **Test Export Json** abre un panel de prueba: introduzca un **Document id** y haga clic en **Test**. Muestra el JSON de exportación que el documento genera actualmente con la configuración de exportación guardada para su tipo de documento. Los cambios de reglas solo aparecen allí después de guardar el TOML y asignarlo en los ajustes de exportación (**Select TOML**); las ediciones sin guardar del editor no se usan. El botón está desactivado para las plantillas **Default**.

Pruebe con un documento que represente la desviación que está configurando antes de confiar en un conjunto de reglas modificado en producción.

## Cómo se construyen las reglas

Cada regla consta de criterios y acciones, que se editan en los paneles **Criteria** y **Actions** después de seleccionar una regla.

* Los **Criteria** deciden cuándo se aplica la regla. Elija el valor que se compara (por ejemplo, cantidad, precio unitario o cargo por unidad), el **Comparison Type** (**Difference** o **Value**) y el **Comparison Operator** (**Equal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**) e introduzca después el **Value**. La selección **Approved** / **Rejected** solo se ofrece para **Outside tolerance**. Los criterios individuales se pueden eliminar de la tabla de criterios.
* Las **Actions** indican qué hacer cuando se cumplen los criterios: elija el **Action Type** (usar la línea de recepción, la línea de costes, el cargo de cabecera, el cargo de línea o la línea de impuestos, o crear la entrada correspondiente de nota de débito o de crédito; en la nota de crédito, también la línea de impuestos). Según la acción puede definir valores como cantidad, precio unitario, importe, elemento de coste, secuencia, cuenta contable, texto de justificante y **Dimension 1** a **Dimension 7**, y opcionalmente activar **Add condition expression** para restringir aún más la acción.

El archivo TOML contiene además un bloque de metadatos (versión, revisión, autor, descripción, hora de creación y de actualización) y una configuración de exportación que asigna los campos de DocBits a los campos de la exportación (cabecera, líneas de impuestos, cargos de cabecera del pedido, líneas de recepción, cargos de línea del pedido, líneas de costes, nota de débito y nota de crédito). Cambie la configuración de exportación solo junto con las personas responsables de la exportación al ERP.

## Ejemplos

La [plantilla TransactionConfig Pro](transactionconfig-pro-template/README.md) recorre 18 casos ilustrativos (cantidad, precio unitario, cargos e impuestos, cada uno dentro o fuera de la tolerancia, aprobado o rechazado) con cifras de ejemplo.

## Riesgos

* Los conjuntos de reglas influyen en los resultados del PO matching y en lo que se exporta al ERP. Una regla incorrecta puede provocar importes o documentos erróneos en el sistema de destino.
* Que una diferencia se convierta en nota de débito, nota de crédito, cargo de línea o en nada depende del conjunto de reglas y del mapeo de exportación. Confirme con su equipo de finanzas el tratamiento contable previsto.
* Eliminar un conjunto de reglas (o una sola regla) surte efecto de inmediato; no hay solicitud de confirmación. Duplique antes el conjunto de reglas si puede necesitarlo de nuevo.
