# Crea una nueva tarea y asígnala al grupo

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_task_for_group_v2-es-es.png" alt="Crea una nueva tarea y asígnala al grupo, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_task_for_group_v3-es-es.png" alt="Crea una nueva tarea y asígnala al grupo, Versión 3" width="634"><figcaption><p>Versión 3</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_task_for_group_v4-es-es.png" alt="Crea una nueva tarea y asígnala al grupo, Versión 4" width="634"><figcaption><p>Versión 4</p></figcaption></figure>

## **Propósito:**

La tarjeta de flujo de trabajo **"Crear tarea de grupo o notificación"** facilita la creación de tareas o notificaciones para grupos especificados, garantizando una comunicación y una gestión de tareas eficientes. Mejorada con la funcionalidad de árbol de decisión en versiones posteriores, determina dinámicamente el grupo asignado o el método, agilizando las operaciones.

## **Componentes de la tarjeta:**

1. **Título**
   * **Descripción**: Especifica el título de la tarea o notificación.
   * **Detalle**: Actúa como identificador de la tarea o notificación creada.
2. **Descripción**
   * **Descripción**: Describe el contexto o los detalles de la tarea o notificación.
   * **Detalle**: Proporciona claridad sobre su propósito.
3. **Prioridad**
   * **Descripción**: Establece el nivel de importancia de la tarea.
   * **Opciones**:
     * **High**: Requiere acción inmediata.
     * **Medio**: Importante pero menos urgente.
     * **Low**: Puede abordarse más adelante.
4. **Grupo asignado**
   * **Descripción**: Especifica el grupo responsable de la tarea o notificación.
   * **Detalle**: Se selecciona de una lista desplegable de grupos disponibles.
5. **Notificación por correo electrónico**
   * **Descripción**: Posibilita el envío de un correo electrónico para notificar al grupo asignado.
   * **Opciones**:
     * **True**: Envía una notificación por correo electrónico.
     * **False**: No se envía ninguna notificación por correo electrónico.

## **Componentes adicionales en la versión 3 y la versión 4**

1. **Decision Tree (solo en la versión 3)**
   * **Descripción**: Posibilita el uso de un árbol de decisión para la creación dinámica de tareas.
   * **Opciones**:
     * **True**: Activa el procesamiento del árbol de decisión.
     * **False**: Deshabilita el procesamiento del árbol de decisión.
2. **Task/Notification Option (solo en la versión 4)**
   * **Descripción**: Permite crear una tarea o una notificación.
   * **Opciones**:
     * **Tarea**: Crea una tarea para el grupo seleccionado.
     * **Notification**: Envía una notificación en lugar de crear una tarea.

## **Funcionalidad:**

* **Evaluación de la condición**:\
  Ejecuta la acción de la tarjeta solo cuando las secciones **"Cuando"** y **"Y"** son verdaderas.
* **Creación de tarea o notificación**:
  * Se crea una tarea para el grupo seleccionado con el título, la descripción y la prioridad especificados.
  * En la versión 4, la tarjeta puede crear una notificación en lugar de una tarea.
* **Asignación dinámica (solo en la versión 3)**:\
  Si está habilitado, el árbol de decisión determina el grupo de destino dinámicamente.
* **Notificación por correo electrónico**:\
  Envía una notificación por correo electrónico al grupo si la opción de correo electrónico se establece en true.

## **Configuración:**

1. **Definir los detalles de la tarea o notificación**: Introduzca el título, la descripción y la prioridad.
2. **Asignar a un grupo**: Seleccione un grupo de la lista desplegable para la asignación de la tarea o notificación.
3. **Habilitar la notificación por correo electrónico**: Indique si el grupo debe ser notificado por correo electrónico.
4. **Use Decision Tree (solo en la versión 3)**: Habilite el árbol de decisión para asignar el grupo dinámicamente.
5. **Seleccionar el tipo de salida (solo en la versión 4)**: Elija si la tarjeta crea una tarea o una notificación.

## **Conclusión:**

La tarjeta de flujo de trabajo **"Crear tarea de grupo o notificación"** simplifica la gestión de tareas y notificaciones dirigiéndose directamente a los grupos. Su función de asignación dinámica, posibilitada por el árbol de decisión, mejora la flexibilidad, mientras que las notificaciones por correo electrónico garantizan una comunicación oportuna. Las versiones 3 y 4 añaden funcionalidad avanzada, lo que la convierte en una herramienta versátil para una ejecución eficiente del flujo de trabajo.

<!-- workflow-card-practical-example-20261021 -->

## Ejemplo práctico

**Cuándo utilizar:** Asigne a un equipo compartido una tarea de revisión concreta.

**Configuración:** Seleccione el grupo `Demo Finance`, título `Review invoice`, una descripción útil y prioridad. Desactive el correo electrónico para la primera prueba.

**Resultado esperado y contraejemplo:** El grupo recibe la tarea. Confirme el título y el responsable en la lista de tareas; la entrega de correo electrónico es una verificación separada cuando está habilitada.

Esta es una configuración ilustrativa y un resultado esperado. Utilice campos, usuarios y grupos configurados en su organización de prueba; no es una afirmación de que este ejemplo haya sido ejecutado.

**Guías relacionadas** · [P1: Diferenciar asignación, tarea y aprobación secuencial](../../../workflow-learning-path/assignment-task-sequential.md) · [Registros de flujos de trabajo](../../../workflow-logs.md)
