# Y

Utilice una tarjeta **And** para decidir si un Workflow debe continuar después de su desencadenante **When**. Añada las comprobaciones que necesite antes de la acción **Then**. Cada tarjeta muestra campos que debe completar, como **Operator**, **Field Name** o **Value**; las capturas de pantalla muestran las plantillas de tarjetas disponibles, no reglas completadas.

En el **Workflow Builder**, seleccione **Add Card** en **And...**. Elija una categoría a la izquierda o escriba el nombre de una tarjeta en **Search Card**. Seleccione una vista previa de tarjeta para añadirla al Workflow. Puede desplazarse por la lista de vistas previas para ver más tarjetas. Utilice **×** para cerrar el selector sin elegir otra tarjeta. Después de configurar las tarjetas, guarde el Workflow. Consulte [Workflow](../../) para conocer los pasos circundantes **When**, **And** y **Then**.

## Comparar con la orden de compra

Utilice estas tarjetas para comparar datos de pedidos o facturas con una orden de compra, como el precio unitario, la fecha de entrega prometida, los cargos o la cantidad. Elija los campos, el operador y cualquier tolerancia que solicite la tarjeta seleccionada. Consulte [Comparar con la orden de compra](../../and/compare-with-purchase-order/README.md) para las tarjetas individuales.

<figure><img src="../../../../.gitbook/assets/prior-u035-es.png" alt="Categoría de condiciones para comparar con pedidos."><figcaption><p>Categoría de condiciones para comparar con pedidos.</p></figcaption></figure>

## Campo de documento

Elija esta categoría para comprobar si una casilla de verificación está marcada o consultar el estado de un campo, comparar un campo con un valor o comparar dos campos. Complete los marcadores de posición **Field Name** y **Operator** en la tarjeta elegida. Algunas comparaciones también piden una tolerancia. Consulte [Campo de documento](../../and/document-field/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u036-es.png" alt="Categoría de condiciones sobre campos del documento."><figcaption><p>Categoría de condiciones sobre campos del documento.</p></figcaption></figure>

## Fecha y hora

Utilice **Date & Time** para comparar una fecha u hora con un rango, o compare **Today** con una fecha elegida. Seleccione el **Operator** y los valores de fecha en la tarjeta. Consulte [Fecha y hora](../../and/date-and-time/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u037-es.png" alt="Categoría de condiciones de fecha y hora."><figcaption><p>Categoría de condiciones de fecha y hora.</p></figcaption></figure>

## Documento

Utilice estas tarjetas cuando un Workflow deba depender del **document type** o **sub-organization**. Elija el tipo u organización mencionados en la tarjeta. Consulte [Documento](../../and/document/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u038-es.png" alt="Categoría de condiciones sobre documentos."><figcaption><p>Categoría de condiciones sobre documentos.</p></figcaption></figure>

## Lógica

Esta categoría incluye comprobaciones mediante una tabla de decisiones, una respuesta HTTPS, la disponibilidad de un módulo, el precio cotizado de un artículo, un valor de probabilidad o dos valores. Abra la tarjeta específica y complete sus marcadores de posición con nombre; por ejemplo, la tarjeta HTTPS solicita una URL, un método y un código de estado aceptado. Consulte [Lógica](../../and/logic/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u039-es.png" alt="Categoría de condiciones lógicas."><figcaption><p>Categoría de condiciones lógicas.</p></figcaption></figure>

## Estado

Utilice **Status** para comprobar si un documento tiene un estado elegido o si su estado está en un conjunto seleccionado. Elija el **Operator** y **Status** en la tarjeta. Consulte [Estado](../../and/status/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u040-es.png" alt="Categoría de condiciones de estado."><figcaption><p>Categoría de condiciones de estado.</p></figcaption></figure>

## Tabla

Estas tarjetas examinan las filas de las tablas de datos del documento. Las opciones visibles incluyen comprobaciones de fechas, patrones de texto, vida útil y comparaciones entre columnas. Seleccione el nombre de la tabla y el nombre de la columna antes de elegir un operador o un patrón. Consulte [Tabla](../../and/table/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u041-es.png" alt="Categoría de condiciones sobre tablas de datos."><figcaption><p>Categoría de condiciones sobre tablas de datos.</p></figcaption></figure>

## Comparar con el precio de cotización

Utilice estas tarjetas para comparar un artículo con los datos de precios cotizados. Las opciones visibles cubren el ID del artículo, el tipo de proveedor, el ID del artículo del proveedor, el precio unitario y la unidad de medida. El **Operator** y los marcadores de posición de datos dependen de la tarjeta que seleccione.

<figure><img src="../../../../.gitbook/assets/prior-u042-es.png" alt="Categoría de condiciones sobre precios de ofertas."><figcaption><p>Categoría de condiciones sobre precios de ofertas.</p></figcaption></figure>

## Responsable

Utilice **Assignee** cuando la condición dependa del usuario o grupo asignado. Elija si comparar con un usuario o grupo o con un conjunto seleccionado. Consulte [Responsable](../../and/assignee/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u043-es.png" alt="Categoría de condiciones sobre asignaciones."><figcaption><p>Categoría de condiciones sobre asignaciones.</p></figcaption></figure>

[Tarjetas detalladas de comparación de cotizaciones y comportamiento de Any/All](../quote-comparison-guide.md).
