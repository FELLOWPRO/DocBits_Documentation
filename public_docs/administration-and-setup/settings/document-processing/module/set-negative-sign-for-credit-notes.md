# Establecer signo negativo para notas de crédito

### Descripción general

La opción **Establecer signo negativo para notas de crédito** (Set Negative Sign for Credit Notes) garantiza que las **notas de crédito** se almacenen con **importes negativos**. Una nota de crédito revierte o reembolsa parte de una factura, por lo que en contabilidad sus valores deben reducir los totales, es decir, ser negativos. Cuando esta opción está activada, DocBits aplica ese signo negativo automáticamente.

Si el ajuste nunca se guardó para su organización, el procesamiento de DocBits lo trata como **activado**. El interruptor de la página puede seguir mostrándose desactivado hasta que usted lo establezca. Si el tratamiento del signo es importante para su contabilidad, establezca el interruptor de forma explícita.

### ¿Qué hace?

Cuando un documento se reconoce como **nota de crédito**, DocBits convierte automáticamente sus importes en valores negativos durante el procesamiento. Esto afecta a los campos monetarios, incluidos los importes netos, los importes de impuestos y los totales (por ejemplo, importe neto, importe de impuestos, importe total de impuestos, importe neto total e importe total).

* **Activada** — Cuando el tipo de factura de un documento es **credit note**, sus importes se convierten en negativos (por ejemplo, `150,00` se convierte en `-150,00`). Cuando el tipo de factura vuelve a cambiarse a **invoice**, DocBits restablece los importes positivos, de modo que un documento mal clasificado no conserva signos negativos obsoletos.
* **Desactivada** — Los importes se mantienen exactamente como se leyeron del documento, sin cambio de signo.

{% hint style="info" %}
La regla se aplica a los documentos del tipo de documento Invoice y depende del valor del campo de tipo de factura (valor **credit note** o **invoice**). Los documentos sin un tipo de factura reconocido se dejan sin cambios.
{% endhint %}

### Beneficios

* **Contabilidad correcta**: Las notas de crédito reducen los saldos, por lo que los valores negativos son lo que esperan sus sistemas contables y ERP.
* **Sin edición manual**: Su equipo no tiene que cambiar el signo a mano en cada nota de crédito.
* **Coherencia**: Cada nota de crédito se trata de la misma manera en toda su organización.

### Cómo usarla

1. Vaya a **Settings**.
2. Seleccione **Document Processing**.
3. Seleccione **Module** y abra **Document Integration**.
4. Abra la sección **Document Type**.
5. Busque **Set Negative Sign For Credit Notes** y active o desactive el interruptor.

### Cuándo usar esta función

* **Manténgala activada** si su sistema contable o ERP espera que las notas de crédito lleguen con importes negativos . Riesgo: el ajuste modifica los importes contabilizados, así que compruebe el tipo de factura de sus documentos antes de cambiarlo.
* **Desactívela** solo si su sistema posterior ya gestiona el signo por sí mismo o espera que los importes de las notas de crédito sigan siendo positivos.

## ¿Tipo de documento incorrecto?

Esta opción depende de una clasificación correcta como nota de crédito. Si un eDoc se almacena como Invoice, compruebe primero la transformación, Extraction Paths y los scripts posteriores. Siga la [guía de resolución de problemas de clasificación](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md) antes de cambiar los signos o reiniciar documentos existentes.
