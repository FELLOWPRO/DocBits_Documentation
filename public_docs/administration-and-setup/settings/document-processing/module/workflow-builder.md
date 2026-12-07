# Editor de flujos de trabajo

### Descripción general

La opción **Workflow Builder** activa **DocFlow** para su organización. DocFlow es el motor de flujos de trabajo que automatiza lo que sucede con sus documentos: enrutamiento, pasos de aprobación, condiciones y acciones de seguimiento. Cuando esta opción está activada, el diseñador de flujos de trabajo de DocFlow queda disponible y los documentos pasan por los flujos que usted crea.

Es una función **basada en suscripción** y está **desactivada de forma predeterminada**.

### ¿Qué hace?

Activar el interruptor no solo cambia un ajuste, sino que inicia una **suscripción a DocFlow**. Aparece un cuadro de diálogo donde elige su plan de DocFlow (DocFlow Standard y, opcionalmente, DocFlow Advanced). La opción solo se activa después de confirmar la suscripción.

* **Activada** — DocFlow queda activado para la organización. Los documentos se enrutan a través de sus flujos de trabajo y el diseñador de Workflow Builder está disponible para crearlos y editarlos.
* **Desactivada** — DocFlow se apaga y la suscripción correspondiente se cancela. Los documentos ya no pasan por los flujos de trabajo.

{% hint style="info" %}
**Workflow Builder es el interruptor principal que activa o desactiva DocFlow para toda la organización.** Como gestiona una suscripción, activarlo abre un cuadro de selección de plan y desactivarlo cancela la suscripción activa de DocFlow.
{% endhint %}

### Standard y Advanced

DocFlow ofrece dos tipos de flujo de trabajo, que se licencian por separado (el cuadro de diálogo de planes muestra las suscripciones disponibles):

| Plan | Tipo de flujo de trabajo | Adecuado para |
| --- | --- | --- |
| **DocFlow Standard** | Standard Workflow: una regla lineal de **When** (desencadenante), **And** (condiciones) y **Then** (acciones). | Automatizaciones sencillas, como el enrutamiento o el aviso. |
| **DocFlow Advanced** | Advanced Workflow: conexiones explícitas, de modo que el éxito, una condición falsa y un error pueden seguir rutas distintas. | Procesos con caminos alternativos. |

Consulte [Workflow](../../../workflow/README.md) para ver los diseñadores. Para el precio y las condiciones contractuales de un plan, consulte el cuadro de diálogo de planes y las condiciones de su suscripción.

### Cómo usarla

1. Vaya a **Configuración**.
2. Seleccione **Procesamiento de documentos**.
3. Seleccione **Módulo** y abra **Document Integration**.
4. Abra la sección **Tipo de documento**.
5. Busque **Workflow Builder** y active el interruptor.
6. En el cuadro de diálogo, elija su plan de DocFlow (Standard, opcionalmente Advanced) y confirme. DocFlow se activa una vez creada la suscripción.
7. Después, diseñe sus flujos de trabajo de documentos en DocFlow; consulte la sección [Workflow](../../../workflow/README.md) para saber cómo crearlos.

### Antes de desactivarlo

Desactivar el interruptor cancela la suscripción a DocFlow y detiene los flujos de trabajo de toda la organización. Los documentos que estén esperando un paso del flujo (por ejemplo, una aprobación) dejan de ser gestionados por ese flujo, así que despéjelos o reasígnelos primero. Compruebe qué flujos de trabajo están activos antes de desactivarlo y acuerde el cambio con las personas que dependen de ellos.

### Cuándo usar esta función

* **Procesos de documentos automatizados**: Cuando los documentos deben pasar por pasos definidos como revisión, aprobación o enrutamiento.
* **Flujos de trabajo en equipo**: Cuando varias personas o roles participan en el tratamiento de un documento.
* **Déjela desactivada** si su organización no usa DocFlow / flujos de trabajo de documentos (desactivarla también cancela la suscripción a DocFlow).
