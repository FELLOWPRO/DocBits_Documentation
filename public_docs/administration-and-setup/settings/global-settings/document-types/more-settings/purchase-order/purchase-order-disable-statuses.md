# Estados de pedidos excluidos de la conciliación

## **Resumen**

El ajuste **PO disable statuses** (PO desactivar estados) especifica qué estados de línea de pedido de compra (PO) se excluyen de la conciliación. En la pantalla de conciliación, una línea con un estado desactivado se muestra tachada y no se puede arrastrar para emparejarla. Úselo para evitar que las facturas se emparejen con líneas que su proceso considera cerradas, por ejemplo líneas canceladas o eliminadas.

La selección se realiza por tipo de documento. De forma predeterminada no hay ningún estado seleccionado, de modo que todas las líneas se pueden emparejar.

## **Pasos de activación**

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. Busque el tipo de documento que desea configurar. El ejemplo siguiente usa **Factura**. Abra su botón de engranaje (**Más ajustes**).

<figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-es.png" alt="Tipos de documentos predeterminados con enlaces a Campos y engranajes de configuración"><figcaption><p>Las tarjetas de tipo de documento y su engranaje de Más ajustes.</p></figcaption></figure>

3. Abra el acordeón **Orden de compra** y localice **PO disable statuses**.

<figure><img src="../../../../../../.gitbook/assets/site-complete-invoice-disabled-po-statuses-es.png" alt="Campo PO desactivar estados con su selector desplegable"><figcaption><p>El campo PO desactivar estados y su selector. De forma predeterminada no hay ningún estado seleccionado. Los estados Open, Partially Invoiced y Partially Received se muestran en inglés.</p></figcaption></figure>

### **Cómo identificar un pedido de compra desactivado**

En la [pantalla de conciliación de órdenes de compra](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), una línea cuyo estado está desactivado se marca con tachado y no se puede arrastrar para emparejarla. Si una línea no se puede emparejar, compare su estado con la lista de estados desactivados del tipo de documento.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Línea de pedido de compra cancelada mostrada con tachado"><figcaption><p>Una línea de pedido de compra con el estado Canceled se muestra tachada y no se puede emparejar. Los identificadores y los números están ocultos.</p></figcaption></figure>

### **Cómo configurarlo**

1. Haga clic en el campo **PO disable statuses** para abrir los estados disponibles.
2. Marque las casillas de los estados que su proceso excluye de la conciliación. Desmarque una casilla para quitar ese estado de la selección.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-options-native-en-20261102.png" alt="Selector PO disable statuses con las once casillas de estado y el botón Apply"><figcaption><p><em>Imagen · inglés</em> — Los estados disponibles con una casilla cada uno, y el botón Apply.</p></figcaption></figure>

3. Haga clic en **Aplicar** para guardar la selección para este tipo de documento. Abrir el selector por sí solo no guarda ningún cambio.

**Estados disponibles**

Son los estados de la línea del pedido de compra tal como los entrega su ERP. Normalmente se desactivan los estados que significan que el pedido ya no se puede facturar, como Canceled, Deleted o Closed. Estados como Open o Partially Received normalmente se dejan activados, porque las facturas se emparejan con ellos.

* Canceled
* Deleted
* Invoiced
* Open
* Partially Invoiced
* Partially Received
* Received
* Rejected
* Unapproved
* Hold
* Closed
