# Lista de condiciones del estado del documento

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-es-es.png" alt="Lista de condiciones del estado del documento, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

**Propósito**

Esta tarjeta está diseñada para controlar las acciones del flujo de trabajo según el estado actual de un documento, usando lógica condicional para disparar o restringir ciertos procesos. Garantiza que los documentos solo avancen por los flujos de trabajo cuando cumplen criterios de estado predefinidos.

**Componentes de la tarjeta**

1. **Operador**
   * **Descripción**: Determina cómo se evaluará el estado del documento frente a una condición especificada.
   * **Opciones**:
     * **Es**: Dispara las acciones asociadas si el estado actual del documento coincide con uno de los estados especificados.
     * **No Es**: Dispara las acciones si el estado del documento no coincide con ninguno de los estados especificados.
2. **Estado (Lista)**
   * **Descripción**: Enumera los estados específicos con los que se comparará el estado actual del documento.
   * **Estados que puede elegir**: Error, Error de exportación, Finalizado, Rechazado, Listo para la revisión, Listo para la validación, Aprobación pendiente, Pendiente de la segunda aprobación, Exportado e IMPUESTO DE VÉRTICE RECHAZADO. Puede seleccionar varios.

**Funcionalidad**

* **Identificación del estado**: Identifica automáticamente el estado actual de un documento a medida que avanza por el flujo de trabajo del sistema ERP.
* **Evaluación de la condición**: Aplica el operador elegido (**Es** o **No Es**) al estado del documento en comparación con los estados enumerados:
  * Si es **Es**, comprueba si el estado del documento coincide con algún estado de la lista.
  * Si es **No Es**, comprueba si el estado del documento no aparece en la lista.
* **Ejecución de la acción**: Según el resultado de la evaluación de la condición:
  * **True**: Ejecuta acciones o flujos de trabajo predefinidos si se cumple la condición.
  * **False**: Omite o dispara flujos de trabajo alternativos si no se cumple la condición.
* **Integración con el flujo de trabajo**: Se integra sin problemas con otros componentes del flujo de trabajo, garantizando que el manejo de documentos esté coordinado en todo el sistema.

**Interacciones del usuario**

* **Configuración**: Los usuarios configuran la tarjeta seleccionando el operador y especificando los estados pertinentes. Esta configuración puede implicar sencillos menús desplegables o casillas de verificación para seleccionar estados y operadores.
* **Supervisión y gestión**: Los usuarios pueden hacer seguimiento de la actividad de la tarjeta a través de un panel, que proporciona información sobre las condiciones de estado que se supervisan y las acciones que se realizan según esas condiciones.
* **Gestión de errores y alertas**: Permite configurar alertas para fallos de procesos o desajustes en los estados de documento esperados, posibilitando respuestas rápidas a los problemas operativos.

#### Conclusión

La tarjeta de flujo de trabajo "Document Status Condition" es vital para garantizar que los documentos se procesen correctamente según su estado actual, mejorando el control y la eficiencia dentro del sistema ERP. Documentar claramente esta tarjeta en el manual del sistema ayudará a los usuarios a implementarla y gestionarla de forma eficaz, aprovechando su funcionalidad para mantener flujos de trabajo de documentos fluidos y conformes. Esta tarjeta es especialmente útil para gestionar los ciclos de vida de los documentos y garantizar que solo los documentos que cumplen criterios específicos avancen a las etapas posteriores de los procesos de negocio.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### Ejemplo de lista de estado

**Configuración:** Elija el operador que requiere que el estado actual esté dentro de la lista. Seleccione **Aprobación pendiente** y **Pendiente de la segunda aprobación** en la lista de estado.

**Resultado esperado y contraejemplo:** La condición es verdadera para un documento con cualquiera de los estados seleccionados. Es falsa para un documento con estado **Listo para la validación**. Con el operador que requiere que el estado esté fuera de la lista, estas condiciones resultan a la inversa. Inspeccione la lista real en lugar de comparar un valor de texto libre separado por comas.

Esta es una configuración de prueba ilustrativa y el resultado esperado; no fue ejecutado. Utilice datos y destinatarios configurados en su organización de prueba.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/es.mp4" %}

**Vídeo:** Tarjeta: Estado del documento: uno de una lista · 0:33 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Estado del documento: uno de una lista** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/es.mp4#t=0.25)

La tarjeta Estado del documento en una lista compara el estado del documento con varios estados. Elija Es o No es y luego los estados. Es se cumple cuando el documento tiene uno de ellos.

**Ejemplo: dos estados, un recordatorio** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/es.mp4#t=17.65)

Por ejemplo, el recordatorio sale mientras una factura está en Listo para la validación o Aprobación pendiente: la tarjeta Cuando para facturas, luego Estado del documento en esta lista, luego el recordatorio. En cualquier otro estado, el documento no llega al recordatorio.

</details>

**Guías relacionadas** · [Cambiar el estado sin volver a iniciar su Workflow](../../../workflow-learning-path/status-and-reentry.md) · [¿Cuándo se ejecuta mi workflow?](../../../workflow-learning-path/workflow-execution-model.md)
