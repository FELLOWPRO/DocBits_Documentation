# Configuración de propiedades de campo

Abra **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Campos** en la tarjeta del tipo de documento. Las imágenes muestran campos de Factura en la interfaz española; los identificadores técnicos como `invoice_id` no se traducen. Un cambio se aplica solo a este tipo de documento.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-es.png" alt="Propiedades de los campos: requerido, solo lectura, oculto y validación en la página Configuración de campo"><figcaption><p>Propiedades de los campos: requerido, solo lectura, oculto y validación.</p></figcaption></figure>

## Buscar un campo y cambiar sus propiedades

1. En **Buscar por nombre**, introduzca el nombre o la etiqueta del campo. Esto filtra la lista; no modifica el campo.
2. Localice la fila del campo. Por ejemplo, **Número de factura** tiene el nombre técnico `invoice_id`.
3. Ajuste los controles de esa fila y, a continuación, seleccione **Guardar ajustes**. El mismo botón de guardado está disponible encima y debajo de la tabla.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-es.png" alt="Campos filtrados por invoice_id con las columnas OCR y Puntuación de coincidencia visibles"><figcaption><p>Campos filtrados por <code>invoice_id</code> con OCR y Puntuación de coincidencia visibles.</p></figcaption></figure>

| Control | Para qué se utiliza |
| --- | --- |
| **Requerido** | Marca la información que debe estar presente para la validación. Compruebe el resultado de validación del documento después de cambiar esta configuración. |
| **Solo lectura** | Muestra un campo sin permitir que los usuarios editen su valor. No bloquea las demás casillas de la fila. |
| **Oculto** | Mantiene el campo fuera de la vista normal del documento. Al activarlo también se desactivan **Requerido** y **Forzar la validación** y se bloquean ambas casillas. |
| **Forzar la validación** | Exige una comprobación explícita del campo. No crea reglas de comparación ni expresiones regulares; las reglas de validación personalizadas se configuran aparte. |
| **Cuenta como corrección** | Cuando está desactivado, un cambio del valor de este campo no se cuenta como corrección manual en la tasa de procesamiento sin intervención (touchless). |
| **Utilizar IA** | **Predeterminado** mantiene el comportamiento integrado del campo, **Sí** solicita la extracción por IA para este campo y **No** la desactiva, de modo que la IA no rellena el campo. La fila muestra si la extracción está solicitada. |
| **OCR** | Introduzca el umbral de confianza de OCR del campo. Es un número, no un interruptor de activación ni una configuración de idioma. Una fila nueva empieza en 50. |
| **Puntuación de coincidencia** | Introduzca el umbral de coincidencia del campo. Es un número, no un interruptor de activación. Una fila nueva empieza en 50. |

Los controles deslizantes **OCR** y **Puntuación de coincidencia** de **Configuración de reconocimiento** escriben su valor en todas las filas de la lista de campos y sustituyen cualquier valor por campo. Las casillas situadas justo debajo de los títulos de las columnas aplican **Requerido**, **Solo lectura**, **Oculto** o **Forzar la validación** a toda la lista. Revise las filas afectadas antes de seleccionar **Guardar ajustes**.

{% hint style="warning" %}
**Restaurar los valores predeterminados** restablece toda la configuración de campos del tipo de documento (Requerido, Solo lectura, Oculto, Forzar la validación, umbrales, nombres para mostrar, Utilizar IA y Cuenta como corrección) de inmediato, sin confirmación y sin **Guardar ajustes**. Los campos y grupos que haya creado se conservan. Utilícelo solo cuando quiera sustituir todos sus cambios.
{% endhint %}

## Combinar propiedades

**Oculto** y **Requerido** se excluyen mutuamente: al activar **Oculto** se desactivan **Requerido** y **Forzar la validación** en la fila. **Solo lectura** se puede combinar con **Requerido**; asegúrese de que la extracción o un script rellena ese campo, porque de lo contrario los usuarios no podrán completar el documento.

## Otros controles de esta vista

- **Crear un nuevo grupo** y **Crear campo** añaden un grupo o un campo. Consulte [Agregando y Editando Campos](adding-and-editing-fields.md).
- **Ajustes de datos maestros** abre la [configuración de datos maestros](master-data-settings.md).
- Las casillas situadas en el extremo izquierdo seleccionan campos. El menú contiguo ofrece **Reasignar el grupo de campo** para los campos seleccionados.
- El icono de **información** muestra información del campo. El icono de papelera elimina, tras una confirmación, un campo creado por usted y está bloqueado para los campos estándar. El icono de traducción abre **Actualizar clave de traducción** para la etiqueta del campo.
- En un subtipo, la página tiene una segunda pestaña con el nombre del tipo de documento principal y que termina en **Fields (ReadOnly)**, que muestra los campos del tipo de documento principal.

Para más información sobre validación y coincidencia, consulte [Validación y puntuación de coincidencia](setting-validation-and-match-score.md).
