# Validación y puntuación de coincidencia

**Forzar la validación**, **OCR** y **Puntuación de coincidencia** deciden cuándo el valor de un campo necesita la atención de una persona. Son ajustes independientes y se pueden establecer para cada campo de un tipo de documento.

Abra **Configuración → Procesamiento de Documentos → Tipos de Documento**, seleccione **Campos** en la tarjeta del tipo de documento y utilice **Buscar por nombre** para encontrar un campo, por ejemplo `invoice_id` (que se muestra como **Número de factura**). Haga clic en **Guardar ajustes** después de cada cambio.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-es.png" alt="Configuración de campos filtrada por invoice_id con las columnas independientes Forzar la validación, OCR y Puntuación de coincidencia"><figcaption><p>Forzar la validación, OCR y Puntuación de coincidencia son columnas independientes en la fila del campo.</p></figcaption></figure>

## Forzar la validación

Cuando **Forzar la validación** está activada, un usuario debe confirmar el valor del campo en la pantalla de validación. Hasta entonces, el campo se notifica como «requiere validación» y el documento no está listo. Utilícela para valores en los que un error es costoso, como los importes o los datos bancarios.

* Es independiente de **Requerido**. **Requerido** solo comprueba que el campo tenga un valor; marcar un campo como requerido no activa Forzar la validación.
* La casilla está bloqueada para los campos **Ocultos**; al activar **Oculto** también se desactiva Forzar la validación.
* No crea una regla de comparación ni una expresión regular. Las comprobaciones personalizadas se configuran aparte; consulte [Reglas de validación personalizadas](../custom-validation-rules.md).

## Umbral de OCR

El valor de **OCR** es la confianza de reconocimiento mínima (de 0 a 100) que necesita un valor. Si la confianza de un valor extraído es inferior y nadie ha confirmado todavía el campo, DocBits marca el campo con un mensaje de «baja confianza» para que un usuario lo compruebe.

## Umbral de Puntuación de coincidencia

El valor de **Puntuación de coincidencia** es la puntuación de coincidencia mínima (de 0 a 100) que necesita un valor. Si la puntuación de un valor extraído es inferior y nadie ha confirmado todavía el campo, DocBits marca el campo con un mensaje de «baja puntuación de coincidencia».

## Valores predeterminados y valores por campo

* Cada fila de campo lleva su propio valor de **OCR** y **Puntuación de coincidencia**, fijado en 50 salvo que se cambie. Los controles deslizantes de la parte superior escriben su valor en todas las filas a la vez y sustituyen los valores por campo.
* Un valor en una fila de campo se aplica solo a ese campo; no hay herencia desde los controles deslizantes.
* Un umbral más alto genera más advertencias y más comprobaciones manuales; uno más bajo, menos. Empiece con los valores predeterminados y cambie un umbral solo para los campos que causen con regularidad valores erróneos o advertencias innecesarias.
* **Restaurar los valores predeterminados** restablece toda la configuración de campos del tipo de documento (no solo los umbrales), de inmediato y sin confirmación. Utilícelo solo si quiere descartar toda su configuración propia.

Un campo se comprueba en este orden: **Requerido** (falta el valor), después **Forzar la validación** y, por último, los umbrales de OCR y Puntuación de coincidencia.

Para las demás columnas, consulte [Campos](README.md) y [Configuración de Propiedades de Campo](configuring-field-properties-1.md).

**¿Cuándo es fiable una coincidencia?** · [Diagnóstico](../../../../../practice/50-cases.md#set-6)
