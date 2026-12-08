# Más ajustes

## Descripción general

**Más ajustes** contiene las opciones que pertenecen a un tipo de documento, por ejemplo la factura. Un ajuste que activas aquí se aplica solo a ese tipo de documento. La página se compone de tarjetas plegables, una por tema. Abre una tarjeta para ver sus ajustes.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-es.png" alt="La página Más ajustes del tipo de documento factura con once tarjetas plegadas: Orden de compra, Gestionar diseños, Reglas de validación personalizadas, Reglas de transformación, Aprobación y rechazo, Verificación de impuestos de Vertex, Validación de facturas electrónicas, Extracción de tabla, Validación del importe total, Configuración de exportación y Detección de duplicados"><figcaption><p>Las tarjetas de la página Más ajustes, todas plegadas.</p></figcaption></figure>

## Cómo acceder

1. Navega a **Ajustes** → **Procesamiento de Documentos** → **Tipos de Documento**.
2. En la tarjeta del tipo de documento, selecciona el **icono del engranaje** (**Más ajustes**).

La ruta de navegación en la parte superior de la página muestra el camino hasta **Más ajustes**. Las tarjetas que ves dependen del tipo de documento: **Verificación de impuestos de Vertex** y **Validación de facturas electrónicas** aparecen solo para la factura, **Total Amount Validation** para factura, confirmación de pedido, nota de crédito y pedidos de clientes, y los interruptores adicionales de **Detección de duplicados** solo para la factura. Los enlaces **Gestionar reglas de validación** y **Gestionar reglas de transformación** aparecen solo mientras el interruptor correspondiente está activado. El Asistente de configuración, a la derecha de la página, explica los ajustes de la tarjeta abierta.

| Tarjeta | Qué configuras ahí |
| ------- | ------------------ |
| Orden de compra | Coincidencia de OC, tolerancias, exportación de líneas de OC, números de artículo del proveedor |
| Gestionar diseños | Interruptor para la vista general de Gestionar diseños |
| Reglas de validación personalizadas | Tus propias reglas de validación para este tipo de documento |
| Reglas de transformación | Reglas que leen un valor, lo cambian en pasos y lo escriben de nuevo |
| Aprobación y rechazo | Flujo de aprobación y formularios en revisión y de rechazo |
| [Verificación de impuestos de Vertex](vertex-tax-verification.md) | Diseño del formulario para la verificación de impuestos de Vertex |
| Validación de facturas electrónicas | Validación de facturas XRechnung, ZUGFeRD y Factur-X |
| Extracción de tabla | Omitir la validación de las tablas extraídas |
| [Total Amount Validation](total-amount-validation.md) | Tolerancia para la comprobación del importe total |
| Configuración de exportación | Varias configuraciones de exportación, formato PDF, exportación alternativa |
| Detección de duplicados | Detectar y bloquear documentos duplicados |

## Orden de compra

La tarjeta **Orden de compra** (**Coincidencia y validación de órdenes de compra**) controla cómo se emparejan los documentos de este tipo con las órdenes de compra.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-es.png" alt="La tarjeta Orden de compra abierta con sus interruptores, la tolerancia de PO y el número de artículo del proveedor"><figcaption><p>La tarjeta Orden de compra con sus opciones.</p></figcaption></figure>

* [**Orden de compra**](purchase-order/purchase-order.md): Alterna si el documento se procesa en la pantalla de coincidencia de órdenes de compra. También puedes especificar sobre qué cantidad se basa la coincidencia.
* [**lado del servidor de coincidencia de PO**](purchase-order/purchase-order-matching-rules.md): Realiza la coincidencia con el conjunto de reglas configurable. **Configurar reglas de coincidencia de órdenes de compra** abre la [página de reglas](purchase-order/purchase-order-matching-rules.md).
* [**Tabla de órdenes de compra en el generador de diseños**](purchase-order/po-table-in-layout-builder.md): Permite la inclusión de tablas de órdenes de compra en el generador de diseños para diseños de documentos personalizados.
* [**Comprobación automática de actualizaciones de pedidos**](purchase-order/auto-check-for-po-updates.md): Muestra un indicador visual en la pantalla de coincidencia de órdenes de compra cuando se ha actualizado una orden de compra, e invita a los usuarios a actualizar.
* **Actualización automática de los datos del pedido**: Actualiza automáticamente los datos del pedido cuando hay nuevos datos disponibles. Este interruptor pertenece a **Comprobación automática de actualizaciones de pedidos**.
* [**Estado de la línea de pedido consumida**](purchase-order/consumed-po-line-status.md): Aplica codificación de colores a las líneas de la orden de compra en la pantalla de coincidencia.
* [**Calcular el precio unitario del pedido**](purchase-order/calculate-po-unit-price.md): Calcula el precio unitario del pedido utilizando el importe neto y la cantidad, en lugar de extraerlo.
* [**Exportar líneas de PO no coincidentes**](purchase-order/export-not-matched-po-lines.md): Cuando está desactivada, solo se exportan las líneas coincidentes. Cuando está activada, se exportan todas las líneas de la orden de compra, incluso si no coinciden.
* **Ignorar líneas ya coincidentes**: Omite las líneas que ya han coincidido durante un nuevo proceso de coincidencia.
* [**Actualizar el estado de la orden de compra del documento**](purchase-order/update-document-purchase-order-status.md): Actualiza la columna Estado de OC en el panel cada vez que cambia el estado de la orden de compra.
* [**Permitir exportación automática para líneas de orden de compra no coincidentes**, **Coincidencia automática y exportación visibles para** y **Utilice el importe neto de las líneas para el total coincidente visible en**](purchase-order/auto-match-and-export-options.md): Deciden quién ve los accesos directos de Auto Match & Export y qué documentos pueden exportarse automáticamente.

* [**Matchable PO lines only**](purchase-order/purchase-order.md): Carga solo las líneas de la orden de compra que todavía se pueden hacer coincidir. Los usuarios pueden mostrar todas las líneas en la pantalla de coincidencia de OC. El interruptor aparece cuando **Orden de compra** y **lado del servidor de coincidencia de PO** están activados, y no tiene efecto mientras **Exportar líneas de PO no coincidentes** o **Allow pre-payment before goods receipt** esté activado, porque estos necesitan todas las líneas de la orden de compra.
* [**Allow pre-payment before goods receipt**](purchase-order/purchase-order.md#pre-payment-before-goods-receipt): Hace coincidir una factura con la cantidad pedida en lugar de la cantidad recibida. Aparece solo para la factura, con **Orden de compra** activado y la cantidad coincidente **Received Quantity**.
* [**Export quantity in base unit of measure**](purchase-order/export-quantity-in-base-unit-of-measure.md): Convierte la cantidad exportada y el precio unitario de las líneas coincidentes a la unidad de medida base de la línea de la orden de compra.

### Ver las reglas de coincidencia como diagrama

DocBits puede dibujar el conjunto de reglas de coincidencia de OC activo como un diagrama de flujo, para que veas en qué orden se intentan las reglas y dónde se detiene la coincidencia. Activa **lado del servidor de coincidencia de PO**, haz clic en **Configurar reglas de coincidencia de órdenes de compra** y después en **Conjunto de reglas como un diagrama**. El diagrama, sus etapas y un ejemplo práctico se describen en la página [Reglas de Coincidencia de Órdenes de Compra](purchase-order/purchase-order-matching-rules.md#conjunto-de-reglas-como-diagrama). Para ver el camino que siguió un solo documento, consulta [Touchless Intelligence: Diagnóstico de la coincidencia con la OC](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Configuración de tolerancia de PO

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-es.png" alt="El bloque Configuración de tolerancia de PO con tolerancia de cantidad y de precio unitario"><figcaption><p>Tolerancia para cantidad y precio unitario.</p></figcaption></figure>

La [**Configuración de tolerancia de PO**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) es un interruptor. Cuando está activado, puedes establecer niveles de tolerancia para cantidad y precio unitario, de modo que las discrepancias menores no se marquen como desajustes. Para cada valor eliges el importe y la unidad: un **Valor** absoluto o un porcentaje (**%**). Un porcentaje debe estar entre 1 y 100. El bloque también contiene la [**Configuración de tolerancia de PO adicional**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#ajuste-para-configurar-la-ajuste-adicional-de-tolerancia-de-ordenes-de-compra) para fletes, cargos e impuestos, y [**PO desactivar estados**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Cuando el interruptor **Configuración de tolerancia de PO** está activado, las tolerancias de precio unitario y de cantidad proceden de estos ajustes del tipo de documento y no del conjunto de reglas. El diagrama de reglas de la [página de reglas de coincidencia de OC](purchase-order/purchase-order-matching-rules.md) muestra una nota cuando es el caso.
{% endhint %}

### Número de artículo del proveedor

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-es.png" alt="La tabla Número de artículo del proveedor"><figcaption><p>El mapa de números de artículo del proveedor.</p></figcaption></figure>

El [**Número de artículo del proveedor**](purchase-order/supplier-item-number-map-admin-documentation.md) mapea los números de artículo del proveedor a tus números de artículo internos, de modo que las líneas coincidan incluso cuando el proveedor usa sus propios números. Busca por columna para encontrar una entrada.

## Gestionar diseños, Reglas de validación personalizadas y Reglas de transformación

Tres tarjetas se encuentran directamente debajo de la tarjeta Orden de compra:

* **Gestionar diseños** activa la vista general de Gestionar diseños para este tipo de documento. Consulta el [Gestor de Diseño](../layout-manager/README.md).
* **Reglas de validación personalizadas** activa tus propias reglas de validación. **Gestionar reglas de validación** las abre. Consulta [Reglas de validación personalizadas](../custom-validation-rules.md).
* **Reglas de transformación** activa las reglas de transformación. **Gestionar las reglas de transformación** las abre. Consulta [Reglas de transformación](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-es.png" alt="Las tarjetas Gestionar diseños, Reglas de validación personalizadas y Reglas de transformación"><figcaption><p>Las tres tarjetas con sus interruptores.</p></figcaption></figure>

## Aprobación y rechazo

La tarjeta **Aprobación y rechazo** contiene el flujo de aprobación y los formularios que ven los usuarios cuando revisan o rechazan un documento.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-es.png" alt="La tarjeta Aprobación y rechazo abierta con el interruptor Aprobar antes de la exportación activado"><figcaption><p>La tarjeta Aprobación &#x26; rechazo.</p></figcaption></figure>

* **Aprobar antes de la exportación**: Los documentos deben aprobarse antes de poder exportarse; hasta entonces esperan a un revisor. **Formulario de aprobación de diseño** abre el **Creador de diseño** para la pantalla de aprobación. Asegúrate de que existan revisores y permisos antes de activarlo.
* **Aprobar antes de la exportación V2**: Activa la Aprobación V2, que admite campos dinámicos en lugar de estáticos. Aparece solo mientras **Aprobar antes de la exportación** está activado.
* **Segunda aprobación**: Agrega una capa adicional de aprobación.
* [**Sello de aprobación**](approval/approval-stamp.md): Agrega un sello al documento cuando se aprueba.
* [**Historial de aprobaciones**](approval/approval-history.md): Muestra el historial de aprobaciones en la pantalla de aprobación y en la validación de campos.
* **Formulario de diseño en revisión**: Configura el diseño del formulario de revisión con el **Creador de diseño**.
* **Diseñar el formulario de rechazo**: Configura el diseño del formulario de rechazo con el **Creador de diseño**.

Para el **Creador de diseño**, consulta el [Gestor de Diseño](../layout-manager/README.md).

## Verificación de impuestos de Vertex

Para el tipo de documento factura, despliega la tarjeta **Verificación de impuestos de Vertex** y utiliza **Design Vertex Tax Verification** para abrir el Creador de diseño del formulario de verificación. El formulario define los campos que se muestran junto a la comparación entre el impuesto del proveedor y el impuesto de Vertex.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-es.png" alt="Tarjeta Verificación de impuestos de Vertex del tipo de documento factura con su enlace Design"><figcaption><p>Tarjeta Más ajustes de la factura con Design Vertex Tax Verification.</p></figcaption></figure>

El interruptor **Vertex Tax Integration** está en **Settings → Third-party integrations → Vertex Tax** (la tarjeta **Vertex Tax Integration** de **Settings → Module → Order & Finance** solo enlaza con él). Consulta [Verificación de impuestos de Vertex](vertex-tax-verification.md) para la configuración de la integración, el desencadenante **Before Export** o **Before Approval**, los ajustes de tolerancia y la pantalla de resultado de la verificación.

## Validación de facturas electrónicas

La tarjeta **Validación de facturas electrónicas** activa la validación de las facturas electrónicas entrantes y te permite decidir si se notifica al proveedor cuando se rechaza una factura. Úsala cuando recibas facturas electrónicas y quieras detectar las no válidas al llegar; notificar al proveedor es opcional, así que comprueba que tus proveedores deban recibir esos mensajes antes de activarla. Consulta [Validación de facturas electrónicas](../../../document-processing/e-documents/validation-rules/).

## Extracción de tabla

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-es.png" alt="La tarjeta Extracción de tabla"><figcaption><p>La tarjeta Extracción de tabla.</p></figcaption></figure>

* **Saltar validación de tabla**: Omite la validación estándar de los datos de la tabla. Con el interruptor activado, la tabla se sigue comprobando, pero el resultado se trata siempre como válido, de modo que las líneas de tabla extraídas nunca se notifican como no válidas. DocBits no se vuelve más rápido por ello. Omitir la validación reduce la protección frente a líneas extraídas incorrectamente, así que úsalo solo para tipos de documento cuyo contenido de tabla se compruebe en otro lugar.

## Validación del importe total

La tarjeta **Validación del importe total** define con qué rigor se compara el importe total calculado de un documento con el extraído: una coincidencia exacta o una tolerancia como importe o como porcentaje. La tarjeta se muestra para factura, confirmación de pedido, nota de crédito y pedidos de clientes. Consulta [Total Amount Validation](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-es.png" alt="La tarjeta Validación del importe total abierta con el interruptor Permita una tolerancia para la cantidad total activado y los campos Diferencia máxima y Unidad"><figcaption><p>La tarjeta Validación del importe total con la tolerancia activada.</p></figcaption></figure>

## Configuración de exportación

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-es.png" alt="La tarjeta Configuración de exportación abierta con Exportación múltiple, Exportar formato PDF con el desplegable Formato del archivo de exportación y Exportación alternativa"><figcaption><p>La tarjeta Configuración de exportación.</p></figcaption></figure>

* **Exportación múltiple**: Permite más de una configuración de exportación para el tipo de documento. Está desactivado por defecto; sin él, se rechaza una segunda configuración de exportación para el mismo tipo de documento. Úsalo con intención: varias configuraciones que exportan al mismo ERP pueden crear contabilizaciones dobles.
* **Exportar formato PDF**: **Formato del archivo de exportación** define el formato PDF que se usa al exportar documentos, por ejemplo **Documento original**.
* [**Exportación alternativa**](purchase-order/alternate-export.md): Configura una exportación alternativa para un estado de documento elegido. Elige el **Estado** y la **Configuración de exportación** que se ejecuta para él, y luego activa el ajuste.

## Detección de duplicados

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-es.png" alt="La tarjeta Detección de duplicados"><figcaption><p>La tarjeta Detección de duplicados.</p></figcaption></figure>

La tarjeta contiene **Detección de documentos duplicados** con los campos que deciden qué se considera un duplicado y el intervalo en el que se comparan los documentos, además de las opciones **Detección de facturas duplicadas**, **Exportación de documentos duplicados en bloque** e **Ignorar la línea libre de impuestos**. Las tres llevan una etiqueta **Recomendado**. **Ignorar la línea libre de impuestos** está activado por defecto. Consulta [Detección de duplicados](duplicate-document-handling.md) para saber cómo se trata un documento marcado.
