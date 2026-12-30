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

Utilice esta tarjeta para comprobar si un campo del documento está vacío o falta, por ejemplo cuando una factura no tiene número de factura y necesita una comprobación adicional. Es una condición; configure la acción posterior por separado.

**Dónde:** Flujo de trabajo estándar → condiciones adicionales (Y) → Campo del documento.

## Configuración: versión 2

| Ajuste | Valor de ejemplo |
| --- | --- |
| Campo | `invoice_id`: número de factura |
| Estado del campo | Vacío o ausente (`field_empty`) |

Seleccione un campo real configurado en su organización. La opción `field_not_empty` comprueba si el campo contiene un valor.

<!-- workflow-card-practical-example-20261021 -->

## Ejemplo práctico

| Valor de ejemplo | Resultado esperado para `field_empty` |
| --- | --- |
| Campo vacío o ausente | Condición cumplida |
| `DEMO-001` | Condición no cumplida |
| Número presente pero incorrecto | Condición no cumplida: el campo sigue conteniendo un valor |

Son ejemplos de resultados esperados. Añada una condición de contenido adecuada para validar el propio número; esta tarjeta comprueba el estado del campo. En la versión 2, los espacios iniciales y finales del texto se eliminan antes de comprobar si el campo está vacío.

## Vídeo de ejemplo del administrador

El vídeo muestra dónde encontrar la tarjeta en el Workflow Builder y cómo identifica los documentos a los que les falta el número de factura. Los ejemplos muestran resultados esperados.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/en.mp4" %}

[Ver vídeo con subtítulos en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/en-theme-v4.html)

[Leer la transcripción](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/en.txt)

**Guías relacionadas** · [Elegir Field is, Docfield is o Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Comprender y configurar tarjetas de workflow](../../../workflow-learning-path/card-reference-standard.md)
