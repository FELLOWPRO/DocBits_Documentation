# Condición de estado de documento único

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_v2-es-es.png" alt="Condición de estado de documento único, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

**Propósito**

Esta tarjeta de flujo de trabajo está adaptada para gestionar operaciones sobre los documentos según un único estado de documento especificado. Al simplificar la condición a un solo estado, la tarjeta se centra en disparadores de flujo de trabajo muy específicos, lo que la hace ideal para actividades de procesamiento de documentos dirigidas dentro de un sistema ERP.

**Componentes de la tarjeta**

1. **Operador**
   * **Descripción**: Especifica el método para evaluar el estado del documento frente a la condición seleccionada.
   * **Opciones**:
     * **Es**: Dispara la operación si el estado actual del documento coincide con el estado seleccionado.
     * **No Es**: Dispara la operación si el estado actual del documento no coincide con el estado seleccionado.
2. **Estado**
   * **Descripción**: Permite seleccionar un único estado de documento para establecer la condición.
   * **Estados que puede elegir**: Error, Error de exportación, Finalizado, Rechazado, Listo para la revisión, Listo para la validación, Aprobación pendiente, Pendiente de la segunda aprobación, Exportado e IMPUESTO DE VÉRTICE RECHAZADO.
   * **Detalle**: Los usuarios eligen un estado de un desplegable o de un conjunto de botones de opción. Este estado sirve entonces como criterio para la operación de la tarjeta.

**Funcionalidad**

* **Identificación del estado del documento**: Identifica el estado actual de un documento a medida que se procesa a través del sistema ERP.
* **Evaluación de la condición**:
  * Según el operador seleccionado (**Es** o **No Es**), la tarjeta comprueba si el estado actual del documento se ajusta al criterio de estado elegido.
* **Ejecución de la acción**:
  * **Condición verdadera**: Si el estado coincide (o no coincide, según el operador), se inicia la acción correspondiente. Esto podría ser el enrutamiento para un procesamiento adicional, la generación de notificaciones u otros flujos de trabajo predefinidos.
  * **Condición falsa**: Si la condición no se cumple, no se realiza ninguna acción o se dispara una ruta alternativa.
* **Integración con otros flujos de trabajo**: Aunque está diseñada para la evaluación de un solo estado, esta tarjeta se puede integrar de forma eficaz en secuencias de flujo de trabajo más amplias para garantizar un manejo preciso de los documentos.

**Interacciones del usuario**

* **Configuración**: Los usuarios configuran la tarjeta seleccionando un operador y eligiendo después un estado de las opciones disponibles. Este proceso de selección es sencillo y está diseñado para evitar confusiones.
* **Supervisión e informes**: Posibilita la supervisión mediante informes o paneles generados por el sistema que hacen seguimiento del procesamiento de los documentos según su estado, ayudando a controlar la eficacia de los flujos de trabajo implementados.
* **Gestión de errores y notificaciones**: Se puede configurar para alertar a los usuarios de cualquier anomalía de procesamiento o para señalar los documentos que no cumplen las condiciones establecidas, garantizando una atención y resolución rápidas.

#### Conclusión

La tarjeta de flujo de trabajo "Single Document Status Condition" simplifica la gestión de documentos centrándose en condiciones de estado individuales. Esta especificación ayuda en los casos en los que es necesario un control preciso de los flujos de documentos, especialmente en entornos con criterios de procesamiento estrictos. Documentar claramente esta versión de la tarjeta garantizará que los usuarios comprendan plenamente su aplicación y puedan integrarla de forma eficaz en sus operaciones diarias, mejorando tanto el cumplimiento como la eficiencia en el procesamiento de documentos.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot -->

### Ejemplo de estado único

**Configuración:** Elija el operador **Es** y el estado **Aprobación pendiente**. Agregue una siguiente acción de revisión apropiada para ese estado.

**Resultado esperado y contraejemplo:** La condición es verdadera para un documento que está actualmente en **Aprobación pendiente**; es falsa para un documento con estado **Listo para la validación**. Utilice el estado seleccionado real de su lanzamiento. Cambiar un estado no exporta el documento.

Esta es una configuración de prueba ilustrativa y el resultado esperado; no fue ejecutado. Utilice datos y destinatarios configurados en su organización de prueba.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/es.mp4" %}

**Vídeo:** Tarjeta: Estado del documento es / no es · 0:33 · [Subtítulos (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/es.vtt)

<details>

<summary>Transcripción</summary>

**Estado del documento es / no es** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/es.mp4#t=0.25)

La tarjeta Estado del documento comprueba el estado del documento cuando se ejecuta el Workflow. Elija Es o No es y luego un estado, por ejemplo Listo para la validación. No es coincide con cualquier otro estado.

**Ejemplo: asignar solo si está listo para la validación** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/es.mp4#t=17.083)

Por ejemplo, las facturas solo se asignan mientras están listas para la validación: la tarjeta Cuando para facturas, luego Estado del documento es Listo para la validación y luego la tarjeta de asignación. En otro estado, no llega a la asignación.

</details>

**Guías relacionadas** · [Cambiar el estado sin volver a iniciar su Workflow](../../../workflow-learning-path/status-and-reentry.md) · [¿Cuándo se ejecuta mi workflow?](../../../workflow-learning-path/workflow-execution-model.md)
