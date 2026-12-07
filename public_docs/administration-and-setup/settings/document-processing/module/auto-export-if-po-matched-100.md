# Exportación automática con coincidencia del PO del 100%

## Descripción general

La opción **Auto Export if PO matched 100%**, en el módulo de pedidos de compra (PO), permite que una coincidencia completa con el PO habilite el avance de la factura o documento actual hacia la exportación automática. El pedido de compra es la referencia de comparación; esta opción no exporta el propio pedido.

## Qué hace

Al activarla, se comprueba el resultado de la conciliación del documento actual con el PO. Una coincidencia del 100% cumple esta condición de conciliación, pero no garantiza una exportación inmediata. La validación del documento, el flujo de exportación configurado, las aprobaciones necesarias y las tareas pendientes aún pueden bloquear o retrasar la exportación. Si la coincidencia es incompleta, esta condición normalmente bloquea la exportación automática. Un atributo independiente del tipo de documento, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, puede permitir el estado `NO_MATCHABLE_PO_LINES`; no forma parte de la página Módulo y no autoriza de forma general otros estados de conciliación incompleta.

{% hint style="warning" %}
Con esta opción activada, las facturas que cumplen las condiciones se exportan sin una comprobación manual adicional de la coincidencia con el PO. Asegúrese de que sus criterios de conciliación con pedidos sean fiables antes de activarla. El ajuste está desactivado mientras no lo active.
{% endhint %}

## Ventajas

Menos pasos manuales para las facturas que coinciden completamente con su PO y cumplen los demás requisitos de procesamiento. El momento de exportación depende del resto de condiciones del flujo.

## Uso

1. **Activar la función:**
   * Vaya a **Configuración** → **Procesamiento de documentos** → **Módulo** → **Pedido de compra** (grupo **Procesamiento de documentos** de la barra lateral).
   * Active el control **Auto Export if PO matched 100%**.

<figure><img src="../../../../.gitbook/assets/po-match-100.png" alt=""><figcaption></figcaption></figure>

2. **Supervisar el procesamiento:**
   * Revise los estados de conciliación, validación y exportación de la factura actual.
   * Si no se exporta pese a una coincidencia del 100%, revise la configuración de exportación, las aprobaciones y las tareas pendientes.
3. **Revisar la configuración:**
   * Compruebe que los criterios de conciliación y exportación reflejen el flujo previsto.
   * Revise periódicamente las facturas exportadas y las excepciones.

## Cuándo utilizarla

Úsela para grandes volúmenes de compras habituales con cantidades y precios estables, por ejemplo entregas recurrentes de los mismos proveedores, y cuando las facturas aptas deban avanzar automáticamente una vez cumplidas todas las condiciones necesarias.
