# Editor de diseños

Utilice el Layout Builder para organizar los campos y los controles que las personas ven al validar o aprobar un documento. Un diseño pertenece a un tipo de documento y a un tipo de diseño (Field Validation, Approval, Reject o Review), así que compruebe esos datos en la parte superior de la página antes de guardar. Qué diseño recibe un documento lo deciden las [reglas de selección](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md); solo cuando **Manage Layouts** está desactivado para el tipo de documento decide el origen del documento, véase [Diseños por origen](origin-layouts.md).

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits Layout Builder Tutorial: Create Custom Document Layouts for Faster, Cleaner Validation
{% endembed %}

## Abrir el diseño

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documento**.
2. Busque el tipo de documento y seleccione **Layouts** en su tarjeta. Se abre **Layouts & Selection Rules**, la lista de diseños. Para un subtipo de documento, abra los diseños desde el subtipo.
3. Seleccione **Edit** en un diseño, o **New layout** para empezar uno nuevo. Un diseño **System default** se abre en solo lectura (**View**).
4. Compruebe la cabecera. Muestra el nombre del diseño con un lápiz para renombrarlo, seguido de **Document Type** (por ejemplo **Invoice**) y **Layout type** (por ejemplo **Field Validation**). Cada selector abre una lista; si elige otra entrada, se carga un diseño de ese tipo o se ofrece crear uno. Cuando **Manage Layouts** está desactivado, el selector de la izquierda es el **origin** en lugar del nombre del diseño, véase [Diseños por origen](origin-layouts.md). Si el Layout Builder no está disponible, puede que un administrador deba activar el módulo para su organización.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/layout-builder-overview.png" alt="El Layout Builder de una factura en DocBits, con los selectores de la cabecera, las pestañas Structure, Fields y Elements, el lienzo del diseño y el panel Properties a la derecha"><figcaption><p>El Layout Builder: la cabecera, las listas de elementos a la izquierda, el lienzo en el centro y el panel Properties a la derecha.</p></figcaption></figure>

## Trabajar con la cabecera

* **Document Type** y **Layout type** cambian de diseño. Si el tipo de destino tiene varios diseños suyos, elige uno; si no tiene ninguno, puede usar **Copy default** o **Create empty**.
* Junto a **Save**, DocBits muestra **Unsaved changes** o cuándo se guardó el diseño por última vez. **Save** aparece en gris mientras no haya cambios; **Ctrl+S** (**Cmd+S** en Mac) también guarda. Antes de guardar, DocBits comprueba el diseño y enumera los problemas, como un nombre que falta, un campo usado dos veces o un grupo vacío.
* Botones de icono junto a **Save**: **Undo** y **Redo**, **Edit JSON** (**View JSON** en un diseño de solo lectura), **Copy JSON** y **Layout settings**. **Auto generate template** aparece en los diseños Field Validation y sustituye la disposición, así que compruebe el resultado antes de guardar. **Edit JSON** es para la configuración avanzada y solo debe utilizarse cuando se conoce el formato de la plantilla.
* Cuando **Manage Layouts** está desactivado, también se muestran **Apply Default layout to Origins** y **Use default template**. Sustituyen diseños, así que compruebe primero el tipo de documento y el diseño seleccionados.
* Si sale de la página con cambios sin guardar, DocBits pregunta **Discard changes?**.

Todas las acciones de la cabecera se explican en [Guardar y aplicar cambios](../../settings/global-settings/document-types/layout-manager/save-and-apply-changes.md).

## Buscar elementos: Structure, Fields y Elements

El lado izquierdo tiene tres pestañas:

| Pestaña | Uso |
| --- | --- |
| **Structure** | Ver el diseño como un árbol. Los grupos y sus campos aparecen en el orden en que se muestran en el lienzo, con el número de campos colocados y disponibles. |
| **Fields** | Todos los campos configurados para el tipo de documento, agrupados por grupo de campos y contraídos de forma predeterminada. El filtro alterna entre los campos **All**, **Unused** y **Hidden**, y el nombre técnico del campo se muestra en gris junto a la etiqueta del campo. |
| **Elements** | Controles de presentación e interacción como Text, Label, Check Box, separadores, tablas, botones y subgrupos. Los diseños Approval, Reject y Review tienen su propio conjunto, por ejemplo Document Approver, Second Approver y Notes. |

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/layout-builder-structure.png" alt="La pestaña Structure del Layout Builder con los grupos Invoice details, Payment details, Purchase Order y Delivery Details desplegados en sus campos"><figcaption><p>La pestaña Structure muestra el diseño construido como un árbol de grupos y campos.</p></figcaption></figure>

Seleccione un elemento para añadirlo o arrástrelo al lienzo. El título de un grupo indica a la persona que valida el documento qué corresponde a esa sección. Cree o renombre los campos de documento reutilizables en [Document Types](README.md) primero.

## Trabajar en el lienzo

* **Main layout** muestra el diseño del propio documento. **Table** muestra el diseño de tabla que se utiliza para las líneas.
* **Document** abre o cierra el documento de ejemplo junto al lienzo, para que pueda comparar el diseño con un documento real.
* Los grupos se dibujan como tarjetas; los campos de un grupo pueden organizarse en filas y tener anchos distintos.

## Cambiar las propiedades de un elemento

Seleccione un elemento o un grupo en el lienzo. **Properties** a la derecha está siempre visible y se organiza en secciones:

* **Display** – etiqueta, nombre del campo, posición de la etiqueta y ancho del elemento.
* **Behaviour** – solo lectura, oculto e índice de tabulación.
* **Values & lists** – los valores que se ofrecen para el elemento.
* **Automation** – reglas que rellenan o cambian el elemento.
* **Borders & spacing** – los bordes de un grupo y el espacio alrededor de un separador horizontal.
* **Table** – ajustes de los elementos de tabla.

Para el ancho, elija uno de los valores preestablecidos (25, 33, 50, 66, 75 o 100 por ciento) en lugar de escribir un valor; compruebe el resultado en el lienzo. Las secciones y opciones que aparecen dependen del elemento seleccionado. Para más detalles, consulte [Configuring Field Properties](../../settings/global-settings/document-types/layout-manager/configuring-field-properties.md).

## Traducir las etiquetas de los botones

Los botones como **Save Rules**, **Auto Accounting**, **PO Match**, **Export**, **Export Without Validation** y **Reject** obtienen su etiqueta de una clave de traducción. El visor muestra la etiqueta en el idioma de la persona que abre el diseño. Si la clave no tiene texto para ese idioma, DocBits muestra la etiqueta guardada en el diseño.

* Un botón independiente tiene un campo **Translation Key** en **Properties**.
* **Invoice Buttons** agrupa varios botones. Defina la clave de un botón hijo concreto o defina una clave por hijo en la lista del panel del grupo.

Los diseños creados antes de este cambio conservan sus etiquetas: DocBits les asigna la clave predeterminada de cada tipo de botón. Los diseños guardados con una clave conservan esa clave, también después de recargar.

## Save and go back to Dashboard

Un botón del tipo **Save and go back to Dashboard** almacena los valores del documento como **Save** y después abre el Dashboard. El tipo es adecuado para diseños en los que un revisor trabaja una cola de documentos uno tras otro.

* Añada un elemento de botón en el lienzo y elija el tipo en sus **Properties**.
* Si el guardado falla, el botón permanece en la pantalla de validación y no abre el Dashboard, de modo que el problema puede corregirse primero.
* La etiqueta se resuelve como la etiqueta de cualquier otro botón; véase *Traducir las etiquetas de los botones* arriba.

## Revisar y guardar

Organice los grupos y los campos, compruebe el diseño en el lienzo y utilice **Save** en la cabecera cuando el resultado sea correcto. Un diseño guardado se aplica a todos los documentos que las reglas de selección le asignan, incluidos los documentos procesados antes, en cuanto se vuelven a abrir. Para diseños específicos de un origen, consulte [Origin Layouts](origin-layouts.md).
