# Asignar secuencialmente a grupos

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_assign_doc_to_group_sequential_v2-es-es.png" alt="Asignar secuencialmente a grupos, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

## **Propósito**

La tarjeta de flujo de trabajo "**Asignar el documento secuencialmente a los grupos**" posibilita la asignación secuencial de documentos a uno o varios grupos seleccionados. El valor de prioridad determina el orden de asignación, donde los números más bajos representan una mayor prioridad.

## **Componentes de la tarjeta**

1. **Grupo**
   * **Descripción**: Especifica los grupos que recibirán la asignación del documento.
   * **Detalle**: Un menú desplegable donde se pueden seleccionar uno o varios grupos para la asignación del documento.
2. **Prioridad (Valor)**
   * **Descripción**: Un campo de entrada numérico donde se puede establecer el nivel de prioridad de los grupos.
   * **Detalle**: Los números más bajos indican una mayor prioridad, garantizando que los documentos se asignen a los grupos en orden ascendente de prioridad.

## **Funcionalidad**

* **Asignación del documento**:\
  La tarjeta asigna los documentos de forma secuencial a los grupos seleccionados según sus valores de prioridad.\
  Si varios grupos comparten la misma prioridad, los documentos se asignan en el orden en que se seleccionaron los grupos.

## **Configuración**

1. Añada la tarjeta **Asignar el documento secuencialmente** a su flujo de trabajo.
2. Configure el campo **grupo**:
   * Seleccione uno o varios grupos del menú desplegable.
3. Configure el campo **Prioridad (Valor)**:
   * Introduzca un valor numérico para establecer la prioridad de asignación.
4. Guarde y active el flujo de trabajo para aplicar la configuración.

## **Conclusión**

La tarjeta de flujo de trabajo "Assign the Document Sequentially to Groups" garantiza una asignación eficiente de documentos a uno o varios grupos según la prioridad. Esta función facilita un procesamiento de documentos flexible y organizado entre varios equipos o departamentos.

<!-- workflow-card-practical-example-20261021 -->

## Ejemplo práctico

**Cuándo utilizar:** Priorizar la asignación de documentos a los equipos de revisión.

**Configuración:** Seleccione los grupos de demostración configurados y establezca la prioridad requerida, por ejemplo `10`.

**Resultado esperado y contraejemplo:** El documento recibe las asignaciones del grupo seleccionado con esa prioridad. Pruebe una segunda prioridad por separado cuando los grupos deban ocupar diferentes etapas.

Esta es una configuración ilustrativa y un resultado esperado. Utilice campos, usuarios y grupos configurados en su organización de prueba; no es una afirmación de que este ejemplo haya sido ejecutado.

**Guías relacionadas** · [P1: Diferenciar asignación, tarea y aprobación secuencial](../../../workflow-learning-path/assignment-task-sequential.md) · [Registros de flujos de trabajo](../../../workflow-logs.md)
