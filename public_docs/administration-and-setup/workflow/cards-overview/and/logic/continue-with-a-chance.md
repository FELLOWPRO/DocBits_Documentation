# Continuar con una probabilidad

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_continue_chance_v2-es-es.png" alt="Continuar con una probabilidad, Versión 2" width="634"><figcaption><p>Versión 2</p></figcaption></figure>

## **Propósito:**

Esta tarjeta de DocBits introduce una condición probabilística, permitiendo que los flujos de trabajo continúen con una probabilidad determinada. La tarjeta es útil para escenarios de prueba, selecciones aleatorias o variabilidad controlada dentro de los procesos.

## **Funcionalidad:**

* **Continuación condicional:** Esta tarjeta continúa el flujo de trabajo según una probabilidad especificada, establecida por el usuario como un valor porcentual. La tarjeta genera un resultado aleatorio y lo compara con el porcentaje dado, creando una probabilidad controlada de continuación del flujo de trabajo.
* **Porcentaje de probabilidad:** Los usuarios especifican un valor porcentual (0-100 %) que representa la probabilidad de que el flujo de trabajo continúe. Por ejemplo:
  * **0 %:** El flujo de trabajo nunca continuará.
  * **50 %:** El flujo de trabajo tiene una probabilidad del 50/50 de continuar.
  * **100 %:** El flujo de trabajo siempre continuará.

## **Uso:**

Esta tarjeta es útil en escenarios donde se necesitan rutas de flujo de trabajo aleatorias, como las pruebas A/B, el muestreo controlado o la simulación de procesos. También se puede aplicar para añadir variabilidad en los flujos de trabajo automatizados.

## **Ejemplo de escenario:**

* Un usuario configura la tarjeta con una **probabilidad del 30 %**. Cuando el flujo de trabajo llega a esta tarjeta, hay un 30 % de probabilidad de que el flujo de trabajo continúe con el siguiente paso. Esta configuración es ideal para escenarios donde se desea un muestreo aleatorio o un procesamiento parcial.

Al usar la tarjeta "Conditional Continuation", las organizaciones pueden introducir aleatoriedad controlada en los flujos de trabajo, facilitar experimentos de procesos y mejorar la toma de decisiones con condiciones probabilísticas.

**Guías relacionadas** · [¿Cuándo se ejecuta mi workflow?](../../../workflow-learning-path/workflow-execution-model.md) · [Elegir Field is, Docfield is o Compare two Fields](../../../workflow-learning-path/field-conditions.md)
