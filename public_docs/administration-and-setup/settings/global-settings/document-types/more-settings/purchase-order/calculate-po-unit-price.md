# Calcular el precio unitario del pedido

## **Resumen**

Normalmente DocBits compara el precio de la factura con el precio unitario que viene con el pedido de compra. Con este ajuste, DocBits calcula en su lugar el precio unitario de cada línea del pedido a partir del importe neto y la cantidad de la línea. Es útil cuando el precio unitario del pedido de compra (en Infor ERP / SAP) difiere del precio de la factura, por ejemplo porque se aplica un descuento al precio unitario en el pedido mientras que la factura aplica el descuento al importe neto.

## **Pasos de activación**

1.  Vaya a **Settings → Document Processing → Document Types**.

2.  Seleccione el tipo de documento deseado y haga clic en **More Settings**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-es.png" alt="Acceso a los ajustes adicionales del tipo de documento Factura."><figcaption><p>Acceso a los ajustes adicionales del tipo de documento Factura.</p></figcaption></figure>
3.  En la sección **Purchase Order**, active la opción **Calculate PO Unit Price**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-es.png" alt="Sección Purchase Order de More Settings con la opción Calculate PO Unit Price"><figcaption><p>La opción <strong>Calculate PO Unit Price</strong> en la sección Purchase Order.</p></figcaption></figure>

## Cómo se calcula el precio

Una vez activada la configuración, el precio unitario de una línea de orden de compra se calcula como:

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

donde el **importe de línea** se elige así:

| La línea de orden de compra contiene                                                           | Importe de línea usado                 |
| ---------------------------------------------------------------------------------------------- | ------------------------------------ |
| un **importe neto** que es mayor que 0 y no supera el total de la línea    | el importe neto                       |
| no hay importe neto, o el importe neto supera el total de la línea                             | el **total** de la línea |
| no hay importe positivo, o no hay cantidad positiva                                            | no se calcula nada, el precio de OC se mantiene |

Por qué el importe neto viene primero: el ERP envía el importe neto de la línea y lleva los **impuestos y cargos adicionales** en el total de la línea. Dividir un total con impuestos por la cantidad da un precio unitario bruto, y cada factura valorada en neto aparecería entonces como _precio unitario subestimado_ aunque sea correcta. El ejemplo práctico siguiente muestra la diferencia.

Un importe neto **mayor** que el total de la línea no puede ser un importe neto, por lo que en ese caso se usa el total.

**Unit Price Per** es la cantidad a la que se refiere el precio, por ejemplo 100 cuando un precio se indica por cada 100 unidades. Un valor de 0 o vacío cuenta como 1.

{% hint style="info" %}
El precio calculado se almacena junto con los datos de la orden de compra en el documento, y se **recalcula cada vez que el documento se concilia** (Auto PO Match, conciliación manual, conciliación al guardar). Un documento que fue conciliado antes de cambiar la configuración, por lo tanto, toma el nuevo precio en su próxima conciliación — no es necesario recargar la orden de compra.
{% endhint %}

## Ejemplo práctico

Una línea de pedido de compra con cantidad 9, importe neto 879,84 y total de línea 954,63 (incluido el 8,5 % de impuesto), con Unit Price Per = 1:

| Base del importe | Cálculo | Precio unitario |
| --- | --- | --- |
| Importe neto de la línea | 879,84 ÷ 9 × 1 | 97,76 |
| Total con el 8,5 % de impuesto | 954,63 ÷ 9 × 1 | 106,07 |

La comparación con una factura con precios netos requiere en este ejemplo el precio unitario neto de 97,76.

## Configuraciones relacionadas

* [Reglas de conciliación de órdenes de compra](purchase-order-matching-rules.md) — las reglas comparan el precio unitario **efectivo**, que es este precio calculado cuando la configuración está activada.
* [Configuración de tolerancia de órdenes de compra](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — cuánto puede desviarse el precio de la factura del precio calculado.
