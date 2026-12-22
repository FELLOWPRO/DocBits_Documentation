# Mapa de números de artículo de proveedores

## Resumen

El **Supplier Item Number Map** (mapa de números de artículo de proveedores) es una tabla con las asignaciones entre sus números de artículo internos y los números de artículo que un proveedor usa para el mismo producto. DocBits utiliza estas asignaciones durante la conciliación de órdenes de compra, de modo que una línea de factura que lleva el número de artículo del proveedor pueda emparejarse con la línea del pedido de compra que lleva su número de artículo. Como administrador, puede revisar la tabla y eliminar las asignaciones incorrectas.

## Dónde encontrarlo

Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el icono de engranaje (**Más ajustes**) en la tarjeta del tipo de documento y desplácese hasta la tarjeta **Supplier Item Number Map** al final de la página, debajo de los ajustes de Purchase Order.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-es.png" alt="La tabla Supplier Item Number Map"><figcaption><p>El Supplier Item Number Map en los ajustes del tipo de documento.</p></figcaption></figure>

## La tabla

| Columna | Significado |
| --- | --- |
| **Supplier ID** | Identificador del proveedor. |
| **Item Number** | Su número de artículo interno. |
| **Supplier Item Number** | El número de artículo que el proveedor usa para el mismo producto. |
| **Action** | Eliminar la asignación (icono de papelera). |

Use el campo de búsqueda situado sobre la tabla (**Search by column**) para encontrar una entrada por ID de proveedor, número de artículo o número de artículo del proveedor.

## Eliminar una asignación incorrecta

1. Busque la entrada con el campo de búsqueda.
2. Haga clic en el icono de papelera de la columna **Action**.
3. Confirme el aviso.

La tabla no se puede editar directamente. Elimine una asignación cuando sea incorrecta, porque una asignación errónea puede hacer que se emparejen líneas con el artículo equivocado. Revise la tabla después de que un proveedor cambie su numeración de artículos.

{% hint style="warning" %}
La eliminación de una entrada no se puede deshacer desde esta tabla. Compruebe el ID del proveedor y ambos números de artículo antes de confirmar.
{% endhint %}

**Guías relacionadas** · [Reglas de Coincidencia de Órdenes de Compra](purchase-order-matching-rules.md) · [Definir la referencia de tolerancias y comparación PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
