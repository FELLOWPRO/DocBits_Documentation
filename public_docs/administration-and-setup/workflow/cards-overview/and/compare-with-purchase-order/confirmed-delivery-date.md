# Fecha de entrega confirmada

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Versión 3</p></figcaption></figure>

## **Propósito**

Esta tarjeta compara las fechas de entrega confirmadas de facturas o documentos de envío con las fechas de entrega aceptadas de una tabla de consulta de datos maestros.

## **Componentes de la tarjeta**

1. **Operator**
   * **Description:** Define la condición para comparar la fecha de entrega confirmada con la fecha de entrega aceptada.
   * **Options:**
     * **Is:** Confirma que la fecha de entrega coincide con la fecha de entrega aceptada en los datos maestros.
     * **Is Not:** Garantiza que la fecha de entrega no coincide con la fecha de entrega aceptada en los datos maestros.
2. **Master Data Table Lookup**
   * **Description:** Especifica la tabla de referencia que contiene las fechas de entrega aceptadas para la comparación.
   * **Detail:** La tabla se define con el parámetro **Master Data Table** y puede incluir metadatos adicionales, como números de pedido o regiones de entrega.

## **Funcionamiento**

* **Date Comparison:** El sistema compara la fecha de entrega confirmada de la factura o del documento de envío con la fecha de entrega aceptada en la tabla de consulta de datos maestros indicada.
* **Action Execution:** Según el resultado de la comparación, la tarjeta puede desencadenar acciones posteriores, como notificaciones.

## **Configuración**

* Para configurar esta tarjeta, los usuarios seleccionan el campo que representa la fecha de entrega confirmada en el documento e indican la tabla de consulta de datos maestros que contiene las fechas de entrega aceptadas. A continuación se elige un operador que define cómo deben compararse las dos fechas (por ejemplo, **Is** o **Is Not**).

## **Escenario de ejemplo**

* Una factura indica una fecha de entrega confirmada del 10 de junio, mientras que la tabla de consulta de datos maestros especifica una fecha de entrega aceptada del 15 de junio. Con el operador **Is Not**, la tarjeta marca la discrepancia para su revisión, lo que permite al equipo de logística investigar la causa y ajustar los planes en consecuencia.

**Guías relacionadas** · [Hacer explícitos la tolerancia y la dirección de referencia del PO](../../../workflow-learning-path/tolerances-and-po.md) · [Tarjetas de PO Matching: guía completa](../../po-matching-complete-guide.md)
