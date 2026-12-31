# Comprobar la presencia y el contenido de un campo

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_docfield_status_v1-es-es.png" alt="Comprobar la presencia y el contenido de un campo, Versión 1" width="634"><figcaption><p>Versión 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_docfield_status_v2-es-es.png" alt="Comprobar la presencia y el contenido de un campo, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/es.mp4" %}

**Vídeo:** Tarjeta: Campo vacío o no · 0:44 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Campo vacío o no** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/es.mp4#t=0.25)

La tarjeta El campo es comprueba si un campo del documento está vacío. Elija el campo, por ejemplo Orden de compra, y el estado: vacío o no está en el documento, o está en el documento y no vacío.

**Si falta, cuenta como vacío** · [0:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/es.mp4#t=18.716)

Un campo cuenta como vacío si no tiene valor, solo espacios, una casilla sin marcar o una lista vacía. Un campo que no está en el documento también cuenta como vacío. Si el estado coincide, la tarjeta es verdadera. Si no, es falsa.

**Ejemplo: sin orden de compra** · [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/es.mp4#t=33.15)

Por ejemplo, una factura sin orden de compra va al aprobador de facturas sin orden. Las facturas con orden de compra toman el otro camino, por ejemplo la conciliación con la orden.

</details>

## Cuándo utilizarla

Una factura contiene el número equivocado. ¿La detectará esta tarjeta? No. Comprueba si hay un valor. Para detectar un número incorrecto, añada otra condición que compruebe su contenido.

En el diseñador de workflows estándar, pulse **Añadir tarjeta** en la sección **Y**. Elija **Campo del documento** y busque la tarjeta que tiene dos opciones, **Nombre del campo** y **Estado del campo**.

<figure><img src="../../../../../.gitbook/assets/field-status-selection-es-20261231.png" alt="Selector de condiciones en Y con la tarjeta Campo del documento en la primera posición"><figcaption><p>La primera tarjeta comprueba el estado de un campo. Las tarjetas de comparación sirven para contrastar valores.</p></figcaption></figure>

## Configuración: versión 2

**Paso 1.** Pulse **Nombre del campo**. Escriba `invoice_id` y seleccione la entrada exacta. La tarjeta mostrará **Número de factura**. Si su organización utiliza otro identificador, seleccione el campo correspondiente.

<figure><img src="../../../../../.gitbook/assets/field-status-id-es-20261231.png" alt="Resultados de la búsqueda de invoice_id en Nombre del campo"><figcaption><p>Seleccione invoice_id para comprobar el número de la factura actual.</p></figcaption></figure>

**Paso 2.** Pulse **Estado del campo** y abra **Seleccione**. Para encontrar facturas sin número, elija **Vacío/No en el documento**.

<figure><img src="../../../../../.gitbook/assets/field-status-status-es-20261231.png" alt="Lista con las opciones Vacío/No en el documento y En documento/No vacío"><figcaption><p>Elija la primera opción para buscar los números que faltan.</p></figcaption></figure>

| Estado del campo | La condición se cumple cuando… |
| --- | --- |
| **Vacío/No en el documento** (`field_empty`) | El campo falta o no tiene valor. |
| **En documento/No vacío** (`field_not_empty`) | El campo existe y contiene un valor. |

<figure><img src="../../../../../.gitbook/assets/field-status-finished-es-20261231.png" alt="Condición Y configurada con Número de factura y Vacío/No en el documento"><figcaption><p>Esta condición identifica facturas sin número. Configure por separado la acción que debe aplicarse en Entonces.</p></figcaption></figure>

<!-- workflow-card-practical-example-20261021 -->

## Ejemplo práctico

| Valor de ejemplo | Resultado esperado para `field_empty` |
| --- | --- |
| Campo vacío o ausente | Condición cumplida |
| `DEMO-001` | Condición no cumplida |
| Número presente pero incorrecto | Condición no cumplida: el campo sigue conteniendo un valor |

Son ejemplos de resultados esperados. Añada una condición de contenido adecuada para validar el propio número; esta tarjeta comprueba el estado del campo. En la versión 2, los espacios iniciales y finales del texto se eliminan antes de comprobar si el campo está vacío.

## Vídeo de ejemplo del administrador

**Material complementario en inglés**

El vídeo para administradores muestra cómo elegir el campo y qué resultado cabe esperar en cada uno de los tres casos anteriores. El vídeo en español al principio de esta página explica la misma condición con un ejemplo de orden de compra.

[Ver el ejemplo del administrador en inglés (MP4)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/en.mp4)

[Ver vídeo con subtítulos en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/en-theme-v4.html)

[Leer la transcripción en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/en.txt)

**Guías relacionadas** · [Elegir Field is, Docfield is o Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Comprender y configurar tarjetas de workflow](../../../workflow-learning-path/card-reference-standard.md)
