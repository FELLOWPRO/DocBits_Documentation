# Herramientas de conciliación de pedidos de compra

La pantalla PO Matching coloca la búsqueda de pedidos de compra y las herramientas por encima de las líneas del pedido. La vista previa de la factura permanece a la derecha. Las acciones disponibles pueden variar según tus permisos, los datos del documento y la configuración de tu organización.

<figure><img src="../../../.gitbook/assets/dbdc-190-po-tools-overview-en.png" alt="English PO Matching screen in the DocBits Documentation Test A sandbox: PO search, action toolbar, PO lines, invoice section and document preview"><figcaption><p>Busca el campo de búsqueda y la barra de acciones por encima de las líneas del pedido de compra.</p></figcaption></figure>

## Encontrar el pedido de compra correcto

Introduce un número de pedido de compra en **Search purchase order number** y selecciona un resultado. El icono de filtro junto al campo abre las opciones de búsqueda en toda el área de líneas del pedido: palabra clave, proveedor, estado, estado del pedido, rango de fechas, importe del pedido, orden de clasificación y número de registros. Elige **Apply** para usar los filtros o **Clear** para restablecerlos. Filtrar la lista no concilia ni exporta la factura.

<figure><img src="../../../.gitbook/assets/po-matching-tools-filter-en-20261106.png" alt="Purchase order search filter spanning the PO lines area, with keyword, supplier, status, dates, amount and sorting fields"><figcaption><p>Abre el icono de filtro junto al campo de búsqueda de pedidos para ver más opciones de búsqueda.</p></figcaption></figure>

## Acciones de la barra de herramientas

Lee la información sobre herramientas de un icono antes de seleccionarlo. La barra de herramientas puede mostrar:

| Acción | Qué hace |
| --- | --- |
| **Matching history** (reloj) | Abre la actividad de conciliación anterior de este documento. No inicia una nueva conciliación. |
| **Help** (?) | Abre la página de ayuda de PO Matching en una nueva pestaña del navegador. |
| **Keyboard shortcuts** (teclado) | Muestra los atajos disponibles en esta pantalla. Véase [Atajos de teclado](keyboard-shortcuts.md). |
| **Training mode** (tabla) | Activa o desactiva el arrastre de filas de pedido a la tabla de la factura. Solo es útil cuando el documento tiene líneas de factura; la pantalla de ejemplo siguiente no tiene ninguna. |
| **Tasks / Create task** | Abre las tareas del documento o crea una tarea cuando estas acciones están disponibles para tu documento y tu rol. Véase [Tareas](../tasks.md). |
| **Auto Accounting** | Abre la contabilidad de este documento cuando hay datos contables presentes. |
| **Auto PO match** (varita) | Ejecuta la conciliación automática. Si la organización ha activado la exportación automática y la conciliación resultante cumple sus condiciones, esta acción también puede exportar. Revisa el documento antes de usarla. Véase [Conciliación automática de datos de pedidos de compra](automatic-purchase-order-data-matching.md). |
| **Save** (disco) | Guarda los cambios de conciliación del pedido en el documento. |
| **Sync Data** | Disponible solo para la configuración correspondiente de cantidad del pedido; actualiza los datos del pedido seleccionado desde el sistema conectado. Usa el número de pedido mostrado y las opciones de sincronización disponibles. |
| **Export** | Exporta el documento después de la conciliación. Si tu organización ofrece varios destinos de exportación, usa la flecha junto a **Export** para seleccionar uno. |

La pestaña PO también tiene un icono de actualización para recargar ese pedido de compra. El icono de configuración de columnas a la derecha del encabezado de la tabla controla qué columnas del pedido son visibles. Estos cambian la vista de la tabla del pedido, no los valores extraídos de la factura.

## Atajos de teclado

Selecciona el icono del teclado para ver la lista actual de atajos. Los ejemplos comunes incluyen **Ctrl+F** para enfocar la búsqueda de pedidos, **Ctrl+K** para reabrir el diálogo de atajos, **Ctrl+S** para guardar y **Ctrl+E** para exportar. El diálogo es la fuente de la lista completa en tu pantalla actual.

<figure><img src="../../../.gitbook/assets/dbdc-190-po-tools-shortcuts-en.png" alt="Keyboard shortcuts dialog on the English PO Matching screen"><figcaption><p>Abre el icono del teclado para ver los atajos que admite esta pantalla.</p></figcaption></figure>

{% hint style="info" %}
Esta captura de pantalla usa una factura y un pedido de compra sintéticos en el sandbox DocBits Documentation Test A. Su factura no tiene líneas extraídas, por lo que no puede demostrar una conciliación correcta. Las acciones de conciliar, guardar, sincronizar y exportar no se ejecutaron para estas capturas de pantalla.
{% endhint %}
