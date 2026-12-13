# Configuración de Orden de Envío de PO

## **Resumen**

La sección de **Orden de Envío de PO** proporciona un desglose del estado de entrega y facturación de los elementos de la Orden de Compra coincidentes. Es útil cuando un pedido de compra se entrega y se factura en varias partes: por cada posición se ve cuánto se ha enviado, cuánto se ha facturado y cuánto queda pendiente de facturar. Esta sección aparece dentro de la pantalla de **Coincidencia de Orden de Compra** cuando la función está habilitada.

## **Cómo Habilitar**

Para activar esta función:

1. Ve a **Ajustes** → **Módulo** → **Pedido y Finanzas** (grupo **Procesamiento de documentos** de la barra lateral). Solo los administradores pueden abrir esta página.
2. Abre la tarjeta **Orden de compra** (*Coincidencia y validación de órdenes de compra*); está abierta al entrar.
3.  Activa el interruptor **PO Orden de envío**. Se guarda al instante y se aplica a toda la organización.

    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-es.png" alt="La página Pedido y Finanzas con la tarjeta Orden de compra abierta; PO Orden de envío es el tercer interruptor, debajo de Cuadro de mandos PO." width="563"><figcaption><p>Ajustes → Módulo → Pedido y Finanzas → Orden de compra</p></figcaption></figure></div>

El interruptor solo añade el panel **PO Orden de envío** a la pantalla de Coincidencia de Orden de Compra; no modifica ningún dato y no tiene efecto en la exportación. El panel necesita datos de entrega de su ERP, por lo que permanece vacío sin ellos. La misma tarjeta contiene dos interruptores relacionados que funcionan con independencia de este: **Cuadro de mandos PO** añade un panel Purchase Order al menú izquierdo y **Panel de órdenes de envío** añade un panel Shipment Order al menú izquierdo.

## **Dónde Aparece**

Una vez habilitada, la sección de PO Orden de envío se hace visible en la interfaz de Coincidencia de Orden de Compra.

<figure><img src="../../../../.gitbook/assets/PO-Shipment-Order-1.jpg" alt="Tabla PO Orden de envío con cantidad enviada, facturada y pendiente, una barra de progreso del 76 por ciento y la fecha de entrega"><figcaption><p>La tabla PO Orden de envío en la pantalla de Coincidencia de Orden de Compra.</p></figcaption></figure>

### **PO Orden de envío – Descripción de Campos**

* **ID de Artículo** Identifica el artículo específico en la orden de compra.
* **Número de Entrega** Número de referencia para el envío o entrega.
* **Cantidad Enviada** Cantidad que ha sido entregada o recibida.
* **Cantidad Facturada** Cantidad que ya ha sido facturada.
* **Cantidad Abierta en Factura** Cantidad aún pendiente de facturación (calculada como _Cantidad Enviada - Cantidad Facturada_).
* **Barra de Progreso y Porcentaje**
  * Muestra cuánto de la cantidad enviada ha sido coincidente con facturas.
  * Comienza en 0% para nuevas POs.
  * Se actualiza acumulativamente a través de múltiples facturas.
  * Refleja el progreso total de artículos facturados vs. enviados.
* **Fecha de Entrega Prometida** La fecha de entrega esperada para el artículo de la PO.
*   **Indicador de Retraso**

    Muestra el número de días que la entrega se retrasa según la **Fecha de Entrega Prometida**.

**Guías relacionadas** · [Módulo](README.md)
