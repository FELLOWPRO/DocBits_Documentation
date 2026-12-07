# Gestión de reglas

Rule Management define lo que hace DocBits cuando una factura no coincide con su pedido de compra (PO): por ejemplo, cuando difieren la cantidad, el precio unitario, los cargos adicionales o los impuestos. Un conjunto de reglas describe, para cada tipo de diferencia, si se aceptan los valores de la factura, si se usan en su lugar los valores del PO y cómo se transmite en la exportación una diferencia restante (por ejemplo, como cargo de línea o como nota de débito/crédito).

Úselo cuando exporte a un ERP y su proceso necesite un tratamiento definido de las desviaciones del PO. Los conjuntos de reglas los editan los administradores, normalmente junto con la persona responsable del mapeo de exportación al ERP.

## Dónde encontrarlo

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management**. Si la entrada no está visible, un administrador puede comprobar si el módulo Rule Management está activado en **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-es.png" alt="Lista de Rule Management con el botón New; los nombres de los conjuntos de reglas están ocultos"><figcaption><p>Lista de Rule Management. Los nombres configurados están ocultos en este ejemplo.</p></figcaption></figure>

## La lista de conjuntos de reglas

| Columna | Significado |
| --- | --- |
| **Nombre** | Nombre del conjunto de reglas. Las entradas etiquetadas como **por defecto** son plantillas suministradas con DocBits. |
| **Descripción** | Resumen breve de lo que gestiona el conjunto de reglas. |
| **Última modificación por** | Usuario que modificó por última vez el conjunto de reglas. |
| **Última modificación** | Momento del último cambio. |
| **Acciones** | Editar, duplicar o eliminar un conjunto de reglas. |

Haga clic en **New** para crear un conjunto de reglas. Un conjunto de reglas nuevo parte de la plantilla por defecto cuando hay una disponible. Haga clic en un nombre (o elija editar) para abrir el editor.

{% hint style="info" %}
Las plantillas **por defecto** son de solo lectura: no se pueden guardar cambios en ellas ni eliminarlas. Para adaptar una, duplíquela. La copia se nombra con el sufijo «(Copy)» y se puede editar libremente.
{% endhint %}

## El editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-es.png" alt="Editor de reglas con los campos Name y Description, una fila Add Rule con una lista desplegable Section, la tabla de reglas con las columnas Active, Name y Section, y el archivo TOML a la derecha"><figcaption><p>Editor de reglas: las reglas a la izquierda, el archivo TOML subyacente a la derecha.</p></figcaption></figure>

* **Name** y **Description** identifican el conjunto de reglas en la lista.
* **Add Rule**: introduzca un nombre de regla, elija la **Section** a la que se aplica (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** o **Header Charges**) y haga clic en **Add Rule**.
* La tabla de reglas lista cada regla con su interruptor **Active**, su **Name** y su **Section**. Las reglas que no están activas no se aplican.
* El panel **TOML-File** muestra como texto la configuración completa del conjunto de reglas. Las reglas que añada se escriben en él; los usuarios avanzados pueden editarlo directamente.
* **Save** guarda el conjunto de reglas.
* **Test Export Json** abre un panel de prueba: introduzca un **Document id** y haga clic en **Test** para ver el resultado de exportación de ese documento con el conjunto de reglas actual.

Pruebe con un documento que represente la desviación que está configurando antes de confiar en un conjunto de reglas modificado en producción.

## Cómo se construyen las reglas

Cada regla consta de condiciones y acciones.

* Las **condiciones** comparan el valor de la factura con el valor esperado del PO mediante un operador (igual, mayor que, mayor o igual que, menor que, menor o igual que, dentro de la tolerancia, fuera de la tolerancia) y un estado de aprobación (**approved**, **rejected** o **any**).
* Las **acciones** indican qué hacer cuando se cumplen las condiciones: usar la línea de recepción, la línea de costes, el cargo de cabecera, el cargo de línea o la línea de impuestos, o crear la entrada correspondiente de nota de débito o de crédito (línea de recepción, línea de costes, cargo de cabecera, cargo de línea; en la nota de crédito, también la línea de impuestos).

El archivo TOML contiene además un bloque de metadatos (versión, revisión, autor, descripción, hora de creación y de actualización) y una configuración de exportación que asigna los campos de DocBits a los campos de la exportación (cabecera, líneas de impuestos, cargos de cabecera del pedido, líneas de recepción, cargos de línea del pedido, líneas de costes, nota de débito y nota de crédito). Cambie la configuración de exportación solo junto con las personas responsables de la exportación al ERP.

## Ejemplos

La [plantilla TransactionConfig Pro](transactionconfig-pro-template/README.md) recorre 18 casos ilustrativos (cantidad, precio unitario, cargos e impuestos, cada uno dentro o fuera de la tolerancia, aprobado o rechazado) con cifras de ejemplo.

## Riesgos

* Los conjuntos de reglas influyen en los resultados del PO matching y en lo que se exporta al ERP. Una regla incorrecta puede provocar importes o documentos erróneos en el sistema de destino.
* Que una diferencia se convierta en nota de débito, nota de crédito, cargo de línea o en nada depende del conjunto de reglas y del mapeo de exportación. Confirme con su equipo de finanzas el tratamiento contable previsto.
* Eliminar un conjunto de reglas borra su configuración. Duplíquelo antes si puede necesitarlo de nuevo.
