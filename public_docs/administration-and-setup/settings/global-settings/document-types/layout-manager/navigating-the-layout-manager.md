# Navegando el Layout Builder

Utilice el **Layout Builder** para organizar los grupos y campos que las personas ven en un documento. Los ejemplos utilizan el tipo de documento **Invoice**.

## Abrir el diseño de factura

1. Vaya a **Settings → Document Processing → Document Types**.
2. Localice **Invoice** y seleccione **Layouts** en la fila de enlaces situada debajo de su nombre.
3. En la lista de diseños, seleccione **Edit** en el diseño con el que quiere trabajar. Se abre el Creador de diseño para ese tipo de documento. Un diseño de **System default** muestra **View** en lugar de **Edit** y se abre en modo de solo lectura.

El enlace **Layouts** abre siempre **Layouts & Selection Rules**. Si **Manage Layouts** está desactivado para el tipo de documento, los diseños se abren en cambio en el creador basado en el origen; consulte [Origin Layouts](../../../../setup/document-types/origin-layouts.md). Si abre una dirección del creador sin un diseño, DocBits le devuelve a la lista: un diseño solo se crea cuando selecciona **New layout**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-es.png" alt="Lista de tipos de documento con la tarjeta Factura y el enlace Diseños"><figcaption><p>Abra <strong>Layouts</strong> desde la tarjeta Invoice.</p></figcaption></figure>

La barra superior del creador muestra el nombre del diseño con un icono de lápiz para cambiarlo (un diseño necesita un nombre para poder guardarse), el **Document Type** y el **Layout type** del diseño.

Elija otro **Document Type** o **Layout type** para pasar a un diseño de ese tipo. Si su organización tiene exactamente un diseño del tipo de destino, se abre. Si tiene varios, DocBits le pide que elija uno (**Choose a layout**). Si todavía no tiene ninguno, se le pregunta si desea crearlo: **Copy default** copia el diseño predeterminado del sistema y **Create empty** empieza con un diseño vacío. El nuevo diseño recibe el nombre del tipo de documento y del tipo de diseño. Antes se comprueban los cambios sin guardar; consulte [Guardar y aplicar cambios](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-es.png" alt="Cuadro de diálogo Elegir un diseño con la lista de diseños de Factura – Aprobación"><figcaption><p>El cuadro de diálogo <strong>Choose a layout</strong> aparece cuando hay varios diseños del tipo elegido.</p></figcaption></figure>

## Trabajar con las tres pestañas del panel

El panel de la izquierda tiene tres pestañas: **Structure**, **Fields** y **Elements**. El administrador se abre en **Fields**.

**Structure** muestra el diseño como un árbol, en el mismo orden en el que los grupos y los campos aparecen en el documento. Despliegue un grupo con su flecha para ver los campos que contiene. El cuadro Buscar filtra el árbol y, al seleccionar una fila, se selecciona el mismo elemento en el lienzo.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-es.png" alt="Administrador de Diseño con la pestaña Estructura abierta: el árbol de grupos desplegado hasta Delivery Details con el campo Supplier ID seleccionado, el diseño de la factura en el lienzo y el panel Propiedades a la derecha"><figcaption><p>El árbol de Structure, el lienzo y el panel Properties.</p></figcaption></figure>

**Fields** enumera todos los campos que ofrece el tipo de documento, organizados por sus grupos. El contador situado junto al nombre de un grupo indica cuántos de sus campos ya están colocados, por ejemplo **4/14**. Los tres botones situados debajo del cuadro de búsqueda son solo iconos y cambian la lista entre todos los campos, únicamente los que todavía no se utilizan y únicamente los que están ocultos. Cada campo que ya forma parte del diseño lleva una marca de verificación verde; aparece atenuado.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-es.png" alt="Pestaña Campos del Administrador de Diseño con los tres botones de filtro, el grupo INVOICE DETAIL desplegado con el contador 4/14 y los campos ya colocados, atenuados y con marca de verificación"><figcaption><p>Filtre los campos y reconozca los ya colocados por su marca de verificación.</p></figcaption></figure>

Junto a cada etiqueta, la lista muestra en gris el nombre técnico del campo (abreviado si es largo; sitúe el cursor sobre el campo para verlo completo). El panel **Properties** también lo muestra y puede configurar el propio campo en la [configuración de Campos](../fields/configuring-field-properties-1.md).

**Elements** contiene los bloques que se arrastran al lienzo: **Groups**, con los grupos de este diseño, y **Form Elements**. Los elementos de formulario dependen de la pantalla:

- Diseños de **Field Validation**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields y Sub Group.
- Diseños de **Approval**, **Reject** y **Review**: una paleta distinta con PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes y Button.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-es.png" alt="Pestaña Elementos del Administrador de Diseño con la sección Grupos, que enumera los grupos de la factura, y la sección Elementos de formulario, que enumera los doce elementos de formulario"><figcaption><p>Las paletas Groups y Form Elements.</p></figcaption></figure>

## Colocar y organizar elementos

- Arrastre un campo desde **Fields**, o un elemento desde **Elements**, hasta el grupo en el que debe aparecer. Los campos ya colocados llevan una marca de verificación en la pestaña **Fields**.
- Arrastre un campo dentro de un grupo o entre grupos para reordenarlo.
- El **+** situado encima del lienzo añade un grupo vacío; el icono de JSON contiguo crea un grupo a partir de una definición en JSON.
- En la cabecera de un grupo puede cambiar su nombre en **Group Title**, copiar su JSON, bajar o subir el grupo, o eliminarlo. Utilice el control de arrastre situado a la derecha de la cabecera para mover el grupo.
- Seleccione un campo en el lienzo para abrirlo en el panel **Properties** de la derecha. La pequeña barra de herramientas que aparece debajo del campo seleccionado lo quita del diseño.

## El panel Propiedades

El panel de la derecha permanece siempre abierto y sigue al elemento que haya seleccionado. Sus ajustes se agrupan en **Display**, **Behaviour**, **Values & lists** y **Automation**, más **Borders & spacing** para los grupos y los separadores horizontales y **Table** para los elementos de tabla; solo se muestran las secciones que se aplican al elemento seleccionado. **Display** contiene la etiqueta, el nombre del campo y el **Element Width in Percentage**, que se elige entre los valores predefinidos 25, 33, 50, 66, 75 y 100. Consulte [Configurar las propiedades de un campo en el Creador de diseño](configuring-field-properties.md) para conocer cada una de las opciones.

Los ajustes de validación, OCR y coincidencia pertenecen al campo en sí, no al diseño: configúrelos en la [configuración de Campos](../fields/configuring-field-properties-1.md) independiente.

## Vista previa y guardado

El lienzo muestra el diseño tal como se verá en el documento. Utilice las pestañas **Main layout** y **Table** para alternar entre la página y una tabla de posiciones, y **Document** para abrir el documento de ejemplo junto al lienzo. Consulte [Uso de la vista previa de la plantilla](using-the-template-preview.md).

Seleccione **Save** en la barra superior cuando haya terminado (o pulse **Ctrl+S**). Consulte [Guardar y aplicar cambios](save-and-apply-changes.md) para conocer la comprobación previa al guardado, deshacer y rehacer, los botones JSON, la configuración del diseño y, para el creador basado en el origen, las plantillas predeterminadas y la aplicación de un diseño a los orígenes.