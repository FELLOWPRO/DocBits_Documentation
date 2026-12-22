# Establecer en

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_set_field_to_text_v2-es-es.png" alt="Establecer en, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/es.mp4" %}

**Vídeo:** Tarjeta: Establecer campo en texto · 0:36 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Establecer campo en texto** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/es.mp4#t=0.25)

La tarjeta Establecer campo en texto escribe un texto en un campo del documento. Elija el campo, por ejemplo Notas, y escriba el texto.

**El texto reemplaza el valor anterior** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/es.mp4#t=16.283)

El texto reemplaza lo que tenía el campo, y el documento se guarda con él. Si el documento no se puede guardar, la tarjeta toma su camino de error.

**Ejemplo: el motivo en Notas** · [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/es.mp4#t=25.516)

Por ejemplo, cuando falla la comprobación del precio unitario, la tarjeta escribe Revisar el precio unitario en Notas. El validador ve enseguida por qué se detuvo el documento.

</details>

## **Propósito:**

Esta tarjeta de flujo de trabajo está diseñada para establecer automáticamente un campo especificado del documento a un valor de texto predefinido según las condiciones definidas en las secciones **"Cuando"** y **"Y"**. Permite a los usuarios agilizar la entrada de datos garantizando que los campos se completen con valores coherentes cuando se cumplen ciertos criterios.

## **Componentes de la tarjeta:**

1. **Nombre de campo**
   * **Descripción**: Especifica el campo que se actualizará con el valor de texto.
   * **Detalle**: El campo seleccionado se actualizará con el valor de texto especificado si se cumplen las condiciones de las secciones **"Cuando"** y **"Y"**.
2. **Texto**
   * **Descripción**: Define el valor de texto que se establecerá en el campo de destino cuando las condiciones se evalúen como verdaderas.
   * **Detalle**: Puede ser un mensaje personalizado, un estado o un valor predefinido que el usuario desee escribir en el campo. El texto debe ajustarse al formato de entrada esperado del campo (p. ej., alfanumérico, fecha u otros tipos de información textual).

## **Funcionalidad:**

* **Evaluación de la condición**: El sistema evalúa las condiciones de las secciones **"Cuando"** y **"Y"**:
  * Si **ambas condiciones son verdaderas**, se ejecutarán las acciones definidas en la **sección "Then"**. En concreto, el campo de destino (Field Name) se completará con el texto especificado.
  * Si **la sección "Where" o la "And" es falsa**, no se realiza ninguna acción y el campo permanece sin cambios. Las acciones de la **sección "Then"** se omiten por completo si cualquiera de las condiciones es falsa.
* **Ejecución de la acción**: Si se cumplen ambas condiciones de las secciones **"Cuando"** y **"Y"**, el sistema completa automáticamente el campo especificado con el valor de texto elegido. Si no se cumplen las condiciones, no se realiza ningún cambio en el campo.

## **Configuración:**

Para configurar esta tarjeta:

1. **Seleccione el campo** (Field Name) que se actualizará con el valor de texto. Los campos disponibles en el documento se enumeran para su selección.
2. **Especifique el valor de texto** que se escribirá en el campo de destino cuando las condiciones sean verdaderas.
3. La acción solo se ejecutará si las condiciones de las secciones **"Cuando"** y **"Y"** se evalúan como verdaderas.

## **Conclusión:**

La tarjeta de flujo de trabajo **"Establecer campo en texto"** ofrece una forma sencilla de automatizar la introducción de valores de texto en campos de documento específicos según condiciones predefinidas. Esto reduce la entrada manual de datos y garantiza la coherencia en el procesamiento de documentos, lo que la convierte en una herramienta útil para automatizar flujos de trabajo y mejorar la eficiencia.

<!-- workflow-card-practical-example-20261021 -->

## Ejemplo práctico

**Cuándo usarlo:** Escriba el resultado de una ruta en un campo del documento.

**Configuración:** Seleccione el campo de texto `routing_result` y establezca el texto en `manual review`.

**Resultado esperado y contraejemplo:** El campo contiene exactamente `manual review`. Una condición igual posterior puede utilizar ese valor; es un campo de documento en lugar de una variable de organización.

Esta es una configuración ilustrativa y un resultado esperado. Utilice campos, usuarios y grupos configurados en su organización de prueba; no es una afirmación de que este ejemplo haya sido ejecutado.

**Guías relacionadas** · [Elegir Field is, Docfield is o Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Comprender y configurar tarjetas de workflow](../../../workflow-learning-path/card-reference-standard.md)
